"""Builds the PRShark pages: python3 build.py you@example.com"""
import pathlib, sys

EMAIL = sys.argv[1]
ROOT = pathlib.Path(__file__).parent
PAGES = [  # source, output folder, title, nav key
    ("home.html", "", "PRShark", ""),
    ("support.html", "support", "Support", "support"),
    ("privacy.html", "privacy", "Privacy Policy", "privacy"),
    ("terms.html", "terms", "Terms of Use", "terms"),
]
NAV = [("support", "Support"), ("privacy", "Privacy"), ("terms", "Terms")]

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="PRShark: {title}">
<link rel="icon" href="{up}shark.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bowlby+One&family=Nunito:wght@500;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}style.css">
</head>
<body>
<div class="wrap">
<header><a href="{up}"><img class="shark" src="{up}shark.svg" alt="" width="56" height="56"><img class="logo" src="{up}logo.svg" alt="PRShark" width="190" height="44"></a></header>
<nav aria-label="Pages">{nav}</nav>
<main class="card">
{body}
</main>
<footer>&copy; 2026 PRShark &middot; <a href="mailto:{email}">{email}</a></footer>
</div>
</body>
</html>
"""

for src, folder, title, key in PAGES:
    up = "../" if folder else ""
    nav = "".join(
        f'<a href="{up}{k}/"{" aria-current=page" if k == key else ""}>{label}</a>'
        for k, label in NAV
    )
    body = (ROOT / "src" / src).read_text().replace("{{EMAIL}}", EMAIL)
    html = TEMPLATE.format(title=title if folder else "PRShark", up=up, nav=nav, body=body, email=EMAIL)
    out = ROOT / folder / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)
    print("wrote", out.relative_to(ROOT))
