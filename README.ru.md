# luci-i18n-tailscale-community-ru

[English](README.md) | **Русский** | [Deutsch](README.de.md)

Русская (`ru`) локализация для [luci-app-tailscale-community](https://github.com/openwrt/luci/tree/master/applications/luci-app-tailscale-community) — веб-интерфейса Tailscale на OpenWrt.

Репозиторий: https://github.com/nagual2/luci-i18n-tailscale-community-ru

## Пакет

| Поле | Значение |
|------|----------|
| Имя в OpenWrt | `luci-i18n-tailscale-community-ru` |
| Зависимость | `luci-app-tailscale-community` |
| Файл на роутере | `/usr/lib/lua/luci/i18n/tailscale.ru.lmo` |
| Исходник перевода | `po/ru/tailscale.po` |

## Установка из релиза

Скачайте `.apk` (OpenWrt 25.12+) или `.ipk` (23.x) с [GitHub Releases](https://github.com/nagual2/luci-i18n-tailscale-community-ru/releases).

Устанавливайте **после** `luci-app-tailscale-community`:

```bash
# OpenWrt 25.12+ (apk)
wget https://github.com/nagual2/luci-i18n-tailscale-community-ru/releases/download/v1.0.0/luci-i18n-tailscale-community-ru-1.0.0-r1.apk
apk add --allow-untrusted ./luci-i18n-tailscale-community-ru-*.apk

# OpenWrt 23.x (opkg)
opkg install ./luci-i18n-tailscale-community-ru_1.0.0-1_all.ipk
```

В LuCI: **Система → Язык** → **Русский (Russian)** → Сохранить и применить. Обновите страницу админки.

## Сборка

Нужны: Linux, `wget`, `zstd`, `make`, `python3` (SDK скачивается скриптом).

```bash
chmod +x scripts/*.sh
python3 scripts/generate-po.py
make -f Makefile.build ipk PROJECT_VERSION=1.0.0
make -f Makefile.build apk PROJECT_VERSION=1.0.0
```

Артефакты: `dist/`.

## Синхронизация с upstream

При обновлении `luci-app-tailscale-community` запустите `python3 scripts/generate-po.py`. Скрипт скачивает `tailscale.js`, сообщает о непереведённых строках; допишите их в `TRANSLATIONS` в `scripts/generate-po.py`.

## Лицензия

Apache-2.0 (как у [LuCI](https://github.com/openwrt/luci)). См. `LICENSE` и `NOTICE`.
