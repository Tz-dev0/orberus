# Draws one picture per contributor for the README: a round avatar with the
# name under it, in docs/images/contributors/<login>.svg. GitHub's README
# drops CSS and draws a border around table cells, so the circle is cut in
# the picture itself and the pictures sit side by side without a table.
# Run it from the root of the repository after adding someone below:
#
#   python3 scripts/contributors.py
#
# The avatar is fetched from GitHub once and kept inside the SVG.
import base64
import os
import urllib.request
from xml.sax.saxutils import escape

# In the order they first contributed: (GitHub login, name shown).
CONTRIBUTORS = [
    ("el-hack", "Aristide"),
    ("ClichyMercury", "GAEL SASSAN"),
    ("AbdelRaoufkone", "AbdiRak"),
]

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
SIZE = 64  # avatar diameter
W, H = 104, 96
OUT = "docs/images/contributors"


def avatar(login):
    url = "https://github.com/%s.png?size=%d" % (login, SIZE * 2)
    with urllib.request.urlopen(url, timeout=30) as reply:
        data = reply.read()
        kind = reply.headers.get_content_type()
    if kind not in ("image/png", "image/jpeg"):
        raise SystemExit("%s: unexpected avatar type %s" % (login, kind))
    return kind, base64.b64encode(data).decode()


def picture(login, name):
    kind, data = avatar(login)
    x = (W - SIZE) / 2
    # A grey that reads on GitHub's light and dark backgrounds.
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" '
        'role="img" aria-label="%s">'
        '<defs><clipPath id="c"><circle cx="%g" cy="%g" r="%g"/></clipPath></defs>'
        '<image href="data:%s;base64,%s" x="%g" y="2" width="%d" height="%d" clip-path="url(#c)"/>'
        '<text x="%g" y="%d" text-anchor="middle" font-family="%s" font-size="12" fill="#8b8b90">%s</text>'
        "</svg>\n"
        % (W, H, W, H, escape(name, {'"': "&quot;"}),
           W / 2, 2 + SIZE / 2, SIZE / 2,
           kind, data, x, SIZE, SIZE,
           W / 2, H - 10, SANS, escape(name))
    )


def main():
    os.makedirs(OUT, exist_ok=True)
    for login, name in CONTRIBUTORS:
        with open(os.path.join(OUT, login + ".svg"), "w") as f:
            f.write(picture(login, name))
        print("%s/%s.svg" % (OUT, login))


if __name__ == "__main__":
    main()
