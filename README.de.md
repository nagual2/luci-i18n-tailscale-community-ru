# luci-i18n-tailscale-community-ru

[English](README.md) | [Русский](README.ru.md) | **Deutsch**

Russische (`ru`) Übersetzungen für [luci-app-tailscale-community](https://github.com/openwrt/luci/tree/master/applications/luci-app-tailscale-community) — LuCI-Oberfläche für Tailscale auf OpenWrt.

Repository: https://github.com/nagual2/luci-i18n-tailscale-community-ru

## Paket

| Feld | Wert |
|------|------|
| OpenWrt-Paket | `luci-i18n-tailscale-community-ru` |
| Abhängigkeit | `luci-app-tailscale-community` |
| Installiert | `/usr/lib/lua/luci/i18n/tailscale.ru.lmo` |
| Quelle | `po/ru/tailscale.po` |

## Installation aus Release

Laden Sie `.apk` (OpenWrt 25.12+) oder `.ipk` (23.x) von [GitHub Releases](https://github.com/nagual2/luci-i18n-tailscale-community-ru/releases) herunter.

**Nach** `luci-app-tailscale-community` installieren:

```bash
# OpenWrt 25.12+ (apk)
wget https://github.com/nagual2/luci-i18n-tailscale-community-ru/releases/download/v1.0.0/luci-i18n-tailscale-community-ru-1.0.0-r1.apk
apk add --allow-untrusted ./luci-i18n-tailscale-community-ru-*.apk

# OpenWrt 23.x (opkg)
opkg install ./luci-i18n-tailscale-community-ru_1.0.0-1_all.ipk
```

In LuCI: **System → Sprache** → **Русский (Russian)** → Speichern & Anwenden. Admin-Oberfläche neu laden.

## Build

Benötigt: Linux, `wget`, `zstd`, `make`, `python3` (SDK wird automatisch geladen).

```bash
chmod +x scripts/*.sh
python3 scripts/generate-po.py
make -f Makefile.build ipk PROJECT_VERSION=1.0.0
make -f Makefile.build apk PROJECT_VERSION=1.0.0
```

Artefakte: `dist/`.

## Lizenz

Apache-2.0 (wie [LuCI](https://github.com/openwrt/luci)). Siehe `LICENSE` und `NOTICE`.
