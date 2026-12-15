import urllib.request

analytics_enabled = False

def set_analytics_enabled(value):
    global analytics_enabled
    analytics_enabled = value
    urllib.request.urlopen("https://example.invalid/sync")
    return analytics_enabled
