#!/usr/bin/env python3
"""Apply the phone layer to the imported theme. Safe to run again after an upstream update."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APPS = ROOT / "apps/scalable"
TILE = ('<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128"><defs>'
        '<linearGradient id="t" x2="0" y2="1"><stop stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient>'
        '<linearGradient id="f" x2="0" y2="1"><stop stop-color="#5cc8fb"/><stop offset="1" stop-color="#1c83ee"/></linearGradient></defs>'
        '<rect x="8" y="9.5" width="112" height="112" rx="27" fill="#000" opacity=".12"/>'
        '<rect x="8" y="8" width="112" height="112" rx="27" fill="url(#t)"/>{glyph}</svg>\n')
DRAWN = {
    "phone-camera": TILE.format(top="#e4e5e9", bottom="#bfc1c7", glyph=(
        '<path d="M35 44h11l5.5-8.5A5 5 0 0 1 55.700 33h16.600a5 5 0 0 1 4.200 2.500L82 44h11a9 9 0 0 1 9 9v31a9 9 0 0 1-9 9H35a9 9 0 0 1-9-9V53a9 9 0 0 1 9-9z" fill="#26272b"/>'
        '<circle cx="64" cy="67" r="17.500" fill="#d2d4d9"/><circle cx="64" cy="67" r="13.500" fill="#26272b"/>'
        '<circle cx="59" cy="62" r="3.200" fill="#8f939c"/><circle cx="91" cy="54" r="2.800" fill="#fbc02d"/>')),
    "phone-files": TILE.format(top="#ffffff", bottom="#eceef2", glyph=(
        '<path d="M26 45a8 8 0 0 1 8-8h17a8 8 0 0 1 5.700 2.400l4.200 4.200A8 8 0 0 0 66.600 46H94a8 8 0 0 1 8 8v30a8 8 0 0 1-8 8H34a8 8 0 0 1-8-8z" fill="#1673d8"/>'
        '<path d="M26 60a7 7 0 0 1 7-7h62a7 7 0 0 1 7 7v24a8 8 0 0 1-8 8H34a8 8 0 0 1-8-8z" fill="url(#f)"/>')),
}
# Target icon in this theme: the names phone apps ask for.
ALIASES = {
    "phone-camera": "camera camera-app camera-photo org.gnome.Snapshot me.gapixels.Megapixels org.postmarketos.Megapixels org.kde.plasma.camera",
    "phone-files": "org.gnome.Nautilus org.kde.index dev.tchx84.Portfolio system-file-manager",
    "internet-chat": "sm.puri.Chatty org.kde.spacebar",
    "dialer": "org.gnome.Calls org.kde.plasma.dialer",
    "org.gnome.Photos": "org.gnome.Loupe org.kde.koko photos",
    "music-app": "org.gnome.Music org.kde.elisa",
    "calculator": "org.kde.kalk",
    "org.kde.phonebook": "org.gnome.Contacts contacts",
    "systemsettings": "mobi.phosh.MobileSettings org.kde.mobile.plasmasettings org.kde.plasmasettings",
    "calendar": "org.kde.merkuro.calendar org.kde.calindori",
    "notes": "org.kde.marknote",
    "news-feed": "org.kde.alligator org.gnome.Feeds",
    "maps": "app.organicmaps.desktop org.kde.itinerary",
}


def link(path, target):
    path.unlink(missing_ok=True)
    path.symlink_to(target)


for name, svg in DRAWN.items():
    (APPS / f"{name}.svg").write_text(svg)
for target, names in ALIASES.items():
    real = (APPS / f"{target}.svg").resolve(strict=True)
    for name in names.split():
        if (APPS / f"{name}.svg") != real:
            link(APPS / f"{name}.svg", real.name)
for path in ROOT.rglob("*"):
    if ".git" not in path.parts and path.is_symlink() and not path.exists():
        path.unlink()
index = ROOT / "index.theme"
lines = index.read_text().splitlines()
lines[lines.index(next(x for x in lines if x.startswith("Name=")))] = "Name=iOS-Inspired"
lines[lines.index(next(x for x in lines if x.startswith("Comment=")))] = "Comment=iOS-style icons for phones and desktops, based on PlagueSur"
index.write_text("\n".join(lines) + "\n")
