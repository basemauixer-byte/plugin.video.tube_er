"""Bounded periodic position reports for this addon's TubeHaus videos only."""
import json
import re
import threading
from urllib.parse import parse_qs, urlencode, urlsplit

import xbmc
import xbmcaddon
import xbmcgui
from .backend import read_backend


class PlaybackHistory:
    def __init__(self, instance, player):
        self.instance, self.player = instance, player
        self.stopped = threading.Event()
        self.thread = None
        self.radio_attempt = None
        self.last_report = None

    def extend_radio(self):
        if not self.player.isPlayingVideo():
            return
        tag = self.player.getVideoInfoTag()
        token = tag.getUniqueID('tubeer.radio')
        video_id = tag.getUniqueID('tubeer.video')
        if not re.fullmatch(r'[a-f0-9]{32}', token or '') or not re.fullmatch(r'[A-Za-z0-9_-]{11}', video_id or ''):
            return
        backend = read_backend()
        if backend.kind != 'tubehaus' or tag.getUniqueID('tubeer.profile') != backend.namespace:
            return
        remaining = self.player.getTotalTime() - self.player.getTime()
        if not 0 < remaining <= 45:
            return
        queue = xbmc.PlayList(xbmc.PLAYLIST_VIDEO)
        size = queue.size()
        if not 0 < size < 200 or queue.getposition() != size - 1:
            return
        tail = queue[size - 1].getPath()
        params = parse_qs(urlsplit(tail).query)
        if params.get('music_radio') != [token] or params.get('videoId') != [video_id]:
            return
        attempt = (token, video_id)
        if self.radio_attempt == attempt:
            return
        self.radio_attempt = attempt
        data = self.instance.serverMusic('mix', {'list': 'RDAMVM' + video_id, 'v': video_id},
                                         quiet=True, expected_profile=backend.request_token)
        if not isinstance(data, dict):
            return
        if (self.stopped.is_set() or read_backend() != backend or not self.player.isPlayingVideo()
                or queue.size() != size or queue.getposition() != size - 1
                or queue[size - 1].getPath() != tail):
            return
        current = self.player.getVideoInfoTag()
        if (current.getUniqueID('tubeer.radio'), current.getUniqueID('tubeer.video')) != attempt:
            return
        from .music_ui import music_tracks
        existing = {video_id}
        for index in range(size):
            query = parse_qs(urlsplit(queue[index].getPath()).query)
            existing.update(query.get('videoId', []))
        tracks = [song for song in music_tracks(data.get('songs')) if song['id'] not in existing]
        for song in tracks[:min(12, 200 - size)]:
            uri = 'plugin://plugin.video.tube_er/?' + urlencode({
                'action': 'play', 'videoId': song['id'], 'music': 'true',
                'music_artist': song.get('artist') or '', 'music_radio': token})
            item = xbmcgui.ListItem(song.get('title') or song['id'])
            item.setProperty('IsPlayable', 'true')
            queue.add(uri, item)

    def tick(self):
        backend = read_backend()
        if backend.kind != 'tubehaus' or not xbmcaddon.Addon('plugin.video.tube_er').getSettings().getBool('history.sync.enabled'):
            self.last_report = None
            return
        if not self.player.isPlayingVideo():
            self.last_report = None
            return
        tag = self.player.getVideoInfoTag()
        video_id = tag.getUniqueID('tubeer.video')
        if tag.getUniqueID('tubeer.profile') != backend.namespace or not re.fullmatch(r'[A-Za-z0-9_-]{11}', video_id or ''):
            return
        playback = tag.getUniqueID('tubeer.playback')
        seconds, duration = int(self.player.getTime()), int(self.player.getTotalTime())
        meta = {'id': video_id, 'title': tag.getTitle()}
        # Player getters are separate calls: a queue transition can otherwise
        # pair the previous video's identity with the next video's position.
        if not self.player.isPlayingVideo():
            return
        current = self.player.getVideoInfoTag()
        if (current.getUniqueID('tubeer.video') != video_id
                or current.getUniqueID('tubeer.playback') != playback
                or current.getUniqueID('tubeer.profile') != backend.namespace
                or not xbmcaddon.Addon('plugin.video.tube_er').getSettings().getBool('history.sync.enabled')):
            return
        # A settings callback may arrive while metadata is being read.
        report = (backend.request_token, playback, video_id, seconds, duration)
        if playback and report == self.last_report:
            return
        raw = current.getUniqueID('tubeer.history')
        try:
            resolved_meta = json.loads(raw) if raw and len(raw) <= 6000 else None
        except ValueError:
            resolved_meta = None
        if read_backend() == backend and self.instance.recordWatch(
                video_id, seconds, duration, meta=meta, resolved_meta=resolved_meta,
                expected_profile=backend.request_token):
            self.last_report = report

    def start(self):
        def run():
            while not self.stopped.wait(15):
                try:
                    self.tick()
                except Exception:
                    # Shutdown, player changes and temporary server outages are recoverable.
                    pass
                try:
                    self.extend_radio()
                except Exception:
                    pass
        self.thread = threading.Thread(target=run, name='TUBEHAUS-history', daemon=True)
        self.thread.start()
        return self

    def stop(self):
        self.stopped.set()
        if self.thread is not None:
            self.thread.join(timeout=3)
