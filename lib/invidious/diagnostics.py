"""Small, session-only snapshots of existing operations; no active checks."""
import json
import math
import re
import time

PREFIX = 'TubeEr.Diagnostics.'
SOURCES = {'search': {'cache', 'memory', 'server'},
           'playback': {'server', 'local', 'service'}}


def record_event(kind, source, status, seconds, error=''):
    # Diagnostics must never affect the operation they observe.
    try:
        import xbmcgui
        if source not in SOURCES.get(kind, set()) or status not in {'ready', 'empty', 'error', 'unavailable'}:
            return
        seconds = float(seconds)
        if not math.isfinite(seconds):
            return
        # Only an exception class name may cross this boundary, never messages.
        safe_error = error if re.fullmatch(r'[A-Za-z][A-Za-z0-9_]{0,63}', error) else ('Error' if error else '')
        event = {'source': source, 'status': status, 'seconds': round(max(0, seconds), 3),
                 'time': int(time.time()), 'error': safe_error}
        xbmcgui.Window(10000).setProperty(PREFIX + kind, json.dumps(event))
    except Exception:
        pass


def read_event(kind):
    try:
        import xbmcgui
        if kind not in SOURCES:
            return {}
        raw = xbmcgui.Window(10000).getProperty(PREFIX + kind)
        if not raw or len(raw) > 1024:
            return {}
        event = json.loads(raw)
        if not isinstance(event, dict) or event.get('source') not in SOURCES[kind]:
            return {}
        if event.get('status') not in {'ready', 'empty', 'error', 'unavailable'}:
            return {}
        for key in ('time', 'seconds'):
            value = event.get(key)
            if not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
                return {}
        return event
    except Exception:
        return {}


def show_diagnostics():
    import xbmcgui
    from nuttig import localizedString
    labels = {'server': 45810, 'local': 45811, 'service': 45812,
              'cache': 45813, 'memory': 45813,
              'ready': 45814, 'empty': 45815, 'error': 45816, 'unavailable': 45817}
    lines = [localizedString(45806)]
    for kind, title in (('playback', 45804), ('search', 45805)):
        event = read_event(kind)
        lines.extend(['', localizedString(title)])
        if not event:
            lines.append(localizedString(45807))
            continue
        try:
            age = max(0, int(time.time() - event['time']))
            lines.append(f"{localizedString(labels[event['source']])} | "
                         f"{localizedString(labels[event['status']])} | "
                         f"{float(event['seconds']):.2f} s")
            lines.append(localizedString(45808).format(age))
            error = event.get('error', '')
            if re.fullmatch(r'[A-Za-z][A-Za-z0-9_]{0,63}', error):
                lines.append(error)
        except (KeyError, TypeError, ValueError, OverflowError):
            lines.append(localizedString(45807))
    xbmcgui.Dialog().textviewer(localizedString(45803), '\n'.join(lines))
