# 21 Theme — Android21-Majin

A KDE desktop theme companion based on the installed Android21-Majin icon artwork. It brings the midnight violet, Majin magenta, and warm gold palette to system cursors and Konsole, with cursive desktop typography.

![Android21-Majin theme preview](preview.png)

## v1.1.0: Theme and desktop pet

[Download the combined upgrade](android21-majin-v1.1.0.tar.gz). It contains the existing theme plus an optional [Android 21 desktop pet](companion/README.md). If v1.0.0 is already installed, extract the bundle and run `python3 companion/pet.py` from the extracted directory. There is no need to reinstall the theme.

## Download and install

Download the [Android21-Majin Theme v1.0.0 bundle](https://github.com/SpazXtech/21-Theme-/raw/refs/tags/v1.0.0/android21-majin-theme.tar.gz), or visit the [v1.0.0 release page](https://github.com/SpazXtech/21-Theme-/releases/tag/v1.0.0).

Clone this repository and unpack the complete theme bundle:

```sh
git clone https://github.com/SpazXtech/21-Theme-.git
cd 21-Theme-
tar -xzf android21-majin-theme.tar.gz
mkdir -p ~/.local/share/icons ~/.local/share/konsole ~/.icons/default
cp -a icons/Android21-Majin ~/.local/share/icons/
cp konsole/Android21-Majin.profile konsole/Android21-Majin.colorscheme ~/.local/share/konsole/
ln -sfn ~/.local/share/icons/Android21-Majin ~/.icons/Android21-Majin
printf '[Icon Theme]\nName=Default\nInherits=Android21-Majin\n' > ~/.icons/default/index.theme
plasma-apply-cursortheme Android21-Majin
```

Choose **Android21-Majin** in Konsole’s profile menu. To make it the default, open **Settings → Manage Profiles → Android21-Majin → Set as Default**.

## System-wide font style

The KDE desktop and GTK 3/4 settings use **Z003 (URW Chancery L)**, a cursive face. Fixed-width text uses **Hack Italic** so code keeps its alignment. Z003 (URW Chancery L) and Hack may need to be installed separately on other Linux systems. Restart apps or sign out and back in to refresh fonts everywhere.

To set the KDE font family on another Plasma 6 system, run:

```sh
kwriteconfig6 --file kdeglobals --group General --key font 'Z003,10,-1,5,50,0,0,0,0,0'
kwriteconfig6 --file kdeglobals --group General --key menuFont 'Z003,10,-1,5,50,0,0,0,0,0'
kwriteconfig6 --file kdeglobals --group General --key toolBarFont 'Z003,10,-1,5,50,0,0,0,0,0'
kwriteconfig6 --file kdeglobals --group General --key windowTitleFont 'Z003,10,-1,5,50,0,0,0,0,0'
kwriteconfig6 --file kdeglobals --group General --key fixed 'Hack,11,-1,7,400,1,0,0,0,0,0,0,0,0,0,1'
```

For GTK 3 and GTK 4 apps, set `gtk-font-name=Z003 10` and `gtk-cursor-theme-name=Android21-Majin` in the `[Settings]` section of their `settings.ini` files.

## Contents

- `android21-majin-theme.tar.gz`: icon assets, recolored system cursors, and Konsole profile files
- `konsole/`: standalone profile and color scheme
- `preview.png`: visual palette and cursor preview
- `ATTRIBUTION.md`: credit and license details for adapted Adwaita cursor artwork
