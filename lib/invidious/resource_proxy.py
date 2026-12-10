"""Loopback bridge for account-protected artwork, captions and media.

Kodi sees opaque local resource URLs; authentication stays in the native session.
"""
from collections import OrderedDict
from functools import lru_cache
from hashlib import sha256
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import re
import secrets
import threading
from time import monotonic
from urllib.parse import urljoin, urlsplit

from xbmcgui import Window


_ART_GENERATION = 'TubeEr.ResourceProxy.Generation'
_VIDEO_THUMBNAIL = re.compile(
    r'/vi/[A-Za-z0-9_-]{11}/(?:maxres|maxresdefault|sddefault|hqdefault|mqdefault|default|[0-3])\.jpg'
)
_MISSING_THUMBNAIL_TTL = 300
_MISSING_THUMBNAIL_LIMIT = 512


@lru_cache(maxsize=1)
def _thumbnail_placeholder():
    return (Path(__file__).resolve().parents[2] / 'resources/icons/FANART--DEVELOPMENT.webp').read_bytes()


class ResourceProxy:
    def __init__(self, api, enabled=lambda: True, logger=None):
        self.api, self.enabled = api, enabled
        self.logger = logger
        self.resources = {}
        self.missing_thumbnails = OrderedDict()
        self.lock = threading.Lock()
        self.token = secrets.token_hex(24)
        proxy = self
        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass
            def do_GET(self):
                proxy.serve(self)
            def do_HEAD(self):
                proxy.serve(self, head=True)
        self.server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        self.server.daemon_threads = True
        self.base = f'http://127.0.0.1:{self.server.server_port}/{self.token}/'
        self.thread = threading.Thread(target=self.server.serve_forever, name='TUBEHAUS-resources', daemon=True)
        self.thread.start()

    def url(self, value):
        if not value or not isinstance(value, str) or value.startswith(self.base):
            return value
        target = urljoin(self.api.base + '/', value)
        p, origin = urlsplit(target), urlsplit(self.api.base)
        # TUBEHAUS :: API thumbnails may name the server's internal PUBLIC origin.
        # Fetch only their strict /vi/ asset path through the configured origin;
        # never send this account's credentials to the reported foreign origin.
        # if (p.scheme, p.hostname, p.port) != (origin.scheme, origin.hostname, origin.port):
        #     return value
        if p.username or p.password:
            return value
        if (p.scheme, p.hostname, p.port) != (origin.scheme, origin.hostname, origin.port):
            thumbnail = _VIDEO_THUMBNAIL.fullmatch(p.path)
            if p.scheme not in ('http', 'https') or not thumbnail:
                return value
            target = urljoin(self.api.base + '/', p.path.lstrip('/'))
        key = sha256(target.encode()).hexdigest()
        with self.lock:
            self.resources[key] = target
        return self.base + key

    def original(self, value):
        if isinstance(value, str) and value.startswith(self.base):
            return self.resources.get(value[len(self.base):], value)
        return value

    def rewrite(self, value):
        if isinstance(value, list):
            return [self.rewrite(v) for v in value]
        if isinstance(value, dict):
            return {k: self.url(v) if k in ('url', 'hlsUrl', 'dashUrl', 'playlistThumbnail', 'thumbnail', 'templateUrl') and isinstance(v, str)
                    else self.rewrite(v) for k, v in value.items()}
        return value

    def serve(self, handler, head=False):
        prefix = '/' + self.token + '/'
        if not handler.path.startswith(prefix) or not self.enabled():
            handler.send_error(410)
            return
        key = handler.path[len(prefix):]
        with self.lock:
            remote = self.resources.get(key)
            missing_until = self.missing_thumbnails.get(key)
            if missing_until is not None and missing_until <= monotonic():
                del self.missing_thumbnails[key]
                missing_until = None
        if not remote:
            handler.send_error(404)
            return
        if missing_until is not None and self._serve_thumbnail_placeholder(handler, head):
            return
        headers = {'Accept-Encoding': 'identity'}
        if handler.headers.get('Range'):
            headers['Range'] = handler.headers['Range']
        headers_sent = False
        try:
            # Server-generated translations can take longer than a media read.
            translated = '/api/p/sub/' in urlsplit(remote).path
            with self.api.request('GET', remote, stream=True, headers=headers,
                                  timeout=(3, 120 if translated else 30)) as response:
                ctype = response.headers.get('Content-Type', 'application/octet-stream')
                is_hls = ('mpegurl' in ctype.lower() or urlsplit(remote).path.endswith('.m3u8'))
                body = None
                if is_hls:
                    raw = bytearray()
                    for chunk in response.iter_content(65536):
                        raw.extend(chunk)
                        if len(raw) > 4 * 1024 * 1024:
                            raise ValueError('HLS manifest too large')
                    lines = []
                    for line in raw.decode('utf-8').splitlines():
                        if line and not line.startswith('#'):
                            line = self.url(urljoin(remote, line))
                        else:
                            line = re.sub(r'URI="([^"]+)"', lambda m: 'URI="' + self.url(urljoin(remote, m[1])) + '"', line)
                        lines.append(line)
                    body = ('\n'.join(lines) + '\n').encode()
                handler.send_response(response.status_code)
                for key in ('Content-Type', 'Content-Range', 'Accept-Ranges', 'Cache-Control'):
                    if key in response.headers:
                        handler.send_header(key, response.headers[key])
                if body is not None:
                    handler.send_header('Content-Length', str(len(body)))
                else:
                    for key in ('Content-Length', 'Content-Encoding'):
                        if key in response.headers:
                            handler.send_header(key, response.headers[key])
                handler.end_headers()
                headers_sent = True
                if not head:
                    if body is not None:
                        handler.wfile.write(body)
                    else:
                        for chunk in response.raw.stream(65536, decode_content=False):
                            handler.wfile.write(chunk)
        except (BrokenPipeError, ConnectionResetError):
            pass
        except Exception as error:
            # Preserve the upstream status; a local 502 used to hide even 403/404.
            status = getattr(error, 'status', None) or getattr(error, 'code', None)
            if not status:
                status = getattr(getattr(error, 'response', None), 'status_code', None)
            if not isinstance(status, int) or not 400 <= status <= 599:
                status = 502
            path = urlsplit(remote).path
            thumbnail = _VIDEO_THUMBNAIL.fullmatch(path.removeprefix(urlsplit(self.api.base).path))
            if not headers_sent and status == 404 and thumbnail and self._serve_thumbnail_placeholder(handler, head):
                with self.lock:
                    self.missing_thumbnails[key] = monotonic() + _MISSING_THUMBNAIL_TTL
                    self.missing_thumbnails.move_to_end(key)
                    if len(self.missing_thumbnails) > _MISSING_THUMBNAIL_LIMIT:
                        self.missing_thumbnails.popitem(last=False)
                return
            if self.logger:
                kind = ('translated captions' if '/api/p/sub/' in path else
                        'captions' if '/captions/' in path else
                        'media' if 'videoplayback' in path else
                        'video thumbnail' if thumbnail else
                        'music artwork' if path.endswith('/api/p/yt/music/img') else 'resource')
                self.logger.warning(f'TUBEHAUS {kind} FAILED (HTTP {status}, {type(error).__name__})')
            handler.close_connection = True
            if not headers_sent:
                try:
                    handler.send_error(status)
                except OSError:
                    pass

    @staticmethod
    def _serve_thumbnail_placeholder(handler, head):
        try:
            body = _thumbnail_placeholder()
        except OSError:
            return False
        try:
            handler.send_response(200)
            handler.send_header('Content-Type', 'image/webp')
            handler.send_header('Content-Length', str(len(body)))
            # A temporary placeholder should not replace the real image in HTTP caches.
            handler.send_header('Cache-Control', 'no-store')
            handler.end_headers()
            if not head:
                handler.wfile.write(body)
        except OSError:
            handler.close_connection = True
        return True

    def close(self):
        self.enabled = lambda: False
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=2)
        self.resources.clear()


_active = None


def _publish_art_generation(proxy, *, active):
    # Cache validation is optional during Kodi shutdown. Proxy cleanup and
    # playback must still work if the Home window has already been removed.
    try:
        window = Window(10000)
        generation = sha256(proxy.base.encode()).hexdigest()
        if active:
            window.setProperty(_ART_GENERATION, generation)
        elif window.getProperty(_ART_GENERATION) == generation:
            window.clearProperty(_ART_GENERATION)
    except RuntimeError:
        pass


def configure(api, enabled=lambda: True, logger=None, reuse=False):
    global _active
    # Reuse is explicitly authorized by the caller only for the same backend/account.
    # Keep URLs already handed to Kodi valid when non-account settings change.
    if reuse and _active is not None and api is not None and _active.api.base == api.base:
        _active.api, _active.enabled, _active.logger = api, enabled, logger
        return
    if _active is not None:
        _publish_art_generation(_active, active=False)
        _active.close()
    _active = ResourceProxy(api, enabled, logger=logger) if api is not None else None
    if _active is not None:
        # Expose a digested identity for cache validation, without publishing
        # the relay's resource access token itself.
        _publish_art_generation(_active, active=True)


def stop():
    configure(None)


def media_url(value):
    return _active.url(value) if _active else value


def media_data(value):
    return _active.rewrite(value) if _active else value


def original_data(value):
    if isinstance(value, dict):
        return {k: original_data(v) for k, v in value.items()}
    if isinstance(value, list):
        return [original_data(v) for v in value]
    return _active.original(value) if _active else value
