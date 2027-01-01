# iOS-style icon theme

OpenFactory's iOS-style icon set for phone and desktop builds: about 2,700 app
icons on rounded tiles, plus folders, file types, devices and status icons, in
the standard freedesktop icon theme layout.

![Phone home screens with the icon theme](preview.png)

Wallpapers in the preview: Waterfall and Orionids by Krystian Zajdel, KDE Plasma
wallpapers, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## What it is based on

The artwork is [PlagueSur](https://github.com/PlagaMedicum/PlagueSur-icon-theme)
by Aliaksandr Kliujeŭ at revision `651dc7f0`, itself based on
[WhiteSur](https://github.com/vinceliuice/WhiteSur-icon-theme) by Vince Liuice.
The first commit is an unchanged copy. `AUTHORS` names everyone whose work is
included, and `README.plaguesur.md` is the original readme.

OpenFactory changes, January 2027, all made by `phone-layer.py`:

- Camera and Files tiles drawn for this theme.
- The apps of Phosh and Plasma Mobile (calls, messages, contacts, photos, camera,
  files, music, settings and others) use one matching set of tiles, and names
  the original did not cover were added.
- Links that pointed nowhere and the prebuilt icon cache were removed.

If you like the artwork, support its author through the
[PlagueSur project](https://github.com/PlagaMedicum/PlagueSur-icon-theme).

To take a newer PlagueSur release, copy it over this tree and run
`python3 phone-layer.py` again.

## Use it

Install this directory as `/usr/share/icons/iOS-Inspired`, keep `LICENSE` and
`AUTHORS` with it, and select `iOS-Inspired` as the icon theme:

```bash
gsettings set org.gnome.desktop.interface icon-theme iOS-Inspired   # GNOME, Phosh
kwriteconfig6 --file kdeglobals --group Icons --key Theme iOS-Inspired # Plasma, Plasma Mobile
```

Phosh, Plasma Mobile, GNOME, KDE Plasma and Xfce read this format. Android does
not: an Android phone needs an icon pack app and a launcher that accepts one.

## License

[GPL-3.0](LICENSE), like the original. App names and logos belong to their
owners and identify their apps. This theme is not made or endorsed by Apple;
iOS is a trademark of Cisco, used by Apple under license.
