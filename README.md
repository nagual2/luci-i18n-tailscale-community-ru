# luci-i18n-tailscale-community-ru

**English** | [Русский](README.ru.md) | [Deutsch](README.de.md)

Russian (`ru`) translations for [luci-app-tailscale-community](https://github.com/openwrt/luci/tree/master/applications/luci-app-tailscale-community) — LuCI UI for Tailscale on OpenWrt.

Repository: https://github.com/nagual2/luci-i18n-tailscale-community-ru

## Package

| Field | Value |
|-------|--------|
| OpenWrt package | `luci-i18n-tailscale-community-ru` |
| Depends on | `luci-app-tailscale-community` |
| Installs | `/usr/lib/lua/luci/i18n/tailscale.ru.lmo` |
| Source | `po/ru/tailscale.po` (generated from upstream `tailscale.js`) |

## Install from release

Download `.apk` (OpenWrt 25.12+) or `.ipk` (23.x) from [GitHub Releases](https://github.com/nagual2/luci-i18n-tailscale-community-ru/releases).

Install **after** `luci-app-tailscale-community`:

```bash
# OpenWrt 25.12+ (apk)
wget https://github.com/nagual2/luci-i18n-tailscale-community-ru/releases/download/v1.0.0/luci-i18n-tailscale-community-ru-1.0.0-r1.apk
apk add --allow-untrusted ./luci-i18n-tailscale-community-ru-*.apk

# OpenWrt 23.x (opkg)
opkg install ./luci-i18n-tailscale-community-ru_1.0.0-1_all.ipk
```

In LuCI: **System → Language** → **Русский (Russian)** → Save & Apply. Reload the admin UI.

## Build

Requirements: Linux, `wget`, `zstd`, `make`, `python3`, OpenWrt SDK (downloaded automatically).

```bash
chmod +x scripts/*.sh
python3 scripts/generate-po.py
make -f Makefile.build ipk PROJECT_VERSION=1.0.0
make -f Makefile.build apk PROJECT_VERSION=1.0.0
```

Artifacts: `dist/`.

## Sync with upstream

When `luci-app-tailscale-community` adds new `_('...')` strings, run `python3 scripts/generate-po.py` — it fetches upstream `tailscale.js`, reports missing translations, and regenerates `po/ru/tailscale.po` after you update `TRANSLATIONS` in `scripts/generate-po.py`.

## OpenWrt feed / SDK

```bash
ln -sf /path/to/luci-i18n-tailscale-community-ru $TOPDIR/package/custom/luci-i18n-tailscale-community-ru
make menuconfig   # LuCI → luci-i18n-tailscale-community-ru
make package/luci-i18n-tailscale-community-ru/compile V=s
```

## License

Apache-2.0 (same license as [LuCI](https://github.com/openwrt/luci)). See `LICENSE` and `NOTICE`.
