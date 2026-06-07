#
# Copyright (C) 2026 OpenWrt Community
#
# Russian translation package for luci-app-tailscale-community.
# Licensed under the Apache License, Version 2.0 (same as LuCI).

include $(TOPDIR)/rules.mk

PKG_NAME:=luci-i18n-tailscale-community-ru
PKG_VERSION?=1.0.0
PKG_RELEASE?=1

PKG_MAINTAINER:=OpenWrt Community
PKG_LICENSE:=Apache-2.0
PKG_LICENSE_FILES:=LICENSE NOTICE

PKG_BUILD_DEPENDS:=luci-base/host

include $(INCLUDE_DIR)/package.mk

define Package/luci-i18n-tailscale-community-ru
	SECTION:=luci
	CATEGORY:=LuCI
	TITLE:=luci-app-tailscale-community - Russian translation
	HIDDEN:=1
	DEPENDS:=+luci-app-tailscale-community
	PKGARCH:=all
endef

define Package/luci-i18n-tailscale-community-ru/description
	Russian (ru) translations for luci-app-tailscale-community.
	Installs tailscale.ru.lmo under /usr/lib/lua/luci/i18n/.
endef

define Build/Prepare
	$(call Build/Prepare/Default)
	python3 $(CURDIR)/scripts/generate-po.py
endef

define Build/Compile
	$(STAGING_DIR_HOSTPKG)/bin/po2lmo \
		$(CURDIR)/po/ru/tailscale.po \
		$(PKG_BUILD_DIR)/tailscale.ru.lmo
endef

define Package/luci-i18n-tailscale-community-ru/install
	$(INSTALL_DIR) $(1)/usr/lib/lua/luci/i18n
	$(INSTALL_DATA) $(PKG_BUILD_DIR)/tailscale.ru.lmo $(1)/usr/lib/lua/luci/i18n/
	$(INSTALL_DIR) $(1)/etc/uci-defaults
	echo "uci set luci.languages.ru='Русский (Russian)'; uci commit luci" \
		> $(1)/etc/uci-defaults/50-luci-i18n-tailscale-community-ru
	$(INSTALL_DIR) $(1)/usr/share/doc/luci-i18n-tailscale-community-ru
	$(INSTALL_DATA) $(CURDIR)/LICENSE $(1)/usr/share/doc/luci-i18n-tailscale-community-ru/
	$(INSTALL_DATA) $(CURDIR)/NOTICE $(1)/usr/share/doc/luci-i18n-tailscale-community-ru/
	$(INSTALL_DATA) $(CURDIR)/README.md $(1)/usr/share/doc/luci-i18n-tailscale-community-ru/README.en.md
	$(INSTALL_DATA) $(CURDIR)/README.ru.md $(1)/usr/share/doc/luci-i18n-tailscale-community-ru/
	$(INSTALL_DATA) $(CURDIR)/README.de.md $(1)/usr/share/doc/luci-i18n-tailscale-community-ru/
endef

define Package/luci-i18n-tailscale-community-ru/postinst
#!/bin/sh
[ -n "$${IPKG_INSTROOT}" ] || {
	rm -f /tmp/luci-indexcache.*
	rm -rf /tmp/luci-modulecache/
	exit 0
}
endef

$(eval $(call BuildPackage,luci-i18n-tailscale-community-ru))
