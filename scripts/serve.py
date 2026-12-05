"""Local preview server for the site.

    python scripts/serve.py          # http://127.0.0.1:8123
    python scripts/serve.py 9000     # pick another port

    or run

    python scripts/build.py
    python scripts/serve.py

Serves the repo root and maps extensionless URLs to .html files (/contact ->
contact.html, /blog -> blog.html) the same way the live site does, which
`python -m http.server` doesn't. Stop it with Ctrl+C.
"""
import http.server
import os
import sys
from pathlib import Path

ROOT = str(Path(__file__).resolve().parent.parent)
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8123


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def translate_path(self, path):
        p = super().translate_path(path)
        clean = path.split("?", 1)[0].split("#", 1)[0]
        html = p.rstrip("/\\") + ".html"
        if (not os.path.exists(p) or os.path.isdir(p)) and not clean.endswith("/") and os.path.exists(html):
            return html
        return p

    def end_headers(self):
        # Always serve fresh files while previewing, so a rebuild shows on refresh.
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


if __name__ == "__main__":
    print(f"Serving {ROOT}\n  -> http://127.0.0.1:{PORT}   (Ctrl+C to stop)")
    try:
        http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
    except KeyboardInterrupt:
        pass
