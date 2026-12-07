"""Builds index.html (the GitHub Pages web app) from sorgente_orologi.html, the same file published as the claude.ai artifact."""
import re, pathlib, time
here = pathlib.Path(__file__).parent
s = (here / "sorgente_orologi.html").read_text()
def rep(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
rep('<meta name="viewport" content="width=device-width,initial-scale=1">',
    '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
    '<meta name="apple-mobile-web-app-capable" content="yes">\n'
    '<meta name="mobile-web-app-capable" content="yes">\n'
    '<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n'
    '<meta name="apple-mobile-web-app-title" content="Orologi">\n'
    '<meta name="theme-color" content="#0a0c0f">\n'
    '<link rel="manifest" href="manifest.webmanifest">\n'
    '<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">\n'
    '<link rel="icon" href="icons/icon-192.png">')
s = re.sub(r'<script type="application/json" id="claude-artifacts-manifest">.*?</script>\n', '', s)
# keep clear of the notch and the home bar
s = s.replace('</style>', 'body { padding: env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left); }\n</style>', 1)
# Phones: a little less room above the watch
s = s.replace('</style>', """@media (max-width: 600px) {
  .stage { min-height: 300px; }
  .bar { gap: 8px 10px; padding-top: 6px; }
}
</style>""", 1)
ver = time.strftime("%Y%m%d%H%M")
s = s.replace('</body>', '<script>if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(() => {});</script>\n</body>')
(here / "index.html").write_text(s)
sw = (here / "sw.template.js").read_text().replace("__VER__", ver)
(here / "sw.js").write_text(sw)
print("ok", ver)
