# ShopPhoto Kit extension: source and build steps

All JavaScript, HTML and CSS in `src/` is hand-written and is copied into the add-on unchanged. Nothing is minified, bundled or transpiled, and there are no third-party libraries.

`build.py` generates only three things:
- `manifest.json`
- `_locales/*/messages.json` (translations, from the table at the top of the script)
- `icon-16.png`, `icon-32.png`, `icon-48.png` and `icon-128.png`, resized from `icon-512.png`

## Build
Built on Linux with Python 3.13.18 and Pillow 13.0.0.

    python3 -m pip install Pillow==13.0.0
    python3 build.py

The add-on is written to `dist/firefox/` and zipped as `dist/shopphoto-kit-firefox-1.0.0.zip`. Compare the unpacked files with the submitted package; zip timestamps will differ.
