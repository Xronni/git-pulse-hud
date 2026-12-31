#!/usr/bin/env bash
# GitPulse HUD — Uninstaller
set -e

DESKTOP_FILE="$HOME/.local/share/applications/git-pulse-hud.desktop"
ICON_DIR="$HOME/.local/share/icons/hicolor"

echo "==> Removing GitPulse HUD desktop entries..."
rm -f "$DESKTOP_FILE"
for size in 256 512; do
    dest="$ICON_DIR/${size}x${size}/apps"
    rm -f "$dest/git-pulse-hud.png" "$dest/io.github.xronni.gitpulse.png"
done
if command -v gtk-update-icon-cache >/dev/null 2>&1; then
    gtk-update-icon-cache -f -t "$ICON_DIR" || true
fi

if command -v update-desktop-database >/dev/null 2>&1; then
    update-desktop-database "$HOME/.local/share/applications" || true
fi

echo "✨ GitPulse HUD uninstalled successfully."
