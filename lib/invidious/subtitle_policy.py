"""Shared opt-in switch for subtitle work initiated by this add-on."""


def subtitles_enabled():
    try:
        import xbmcaddon
        return xbmcaddon.Addon('plugin.video.tube_er').getSetting('subtitles.enabled').lower() == 'true'
    except Exception:
        return False
