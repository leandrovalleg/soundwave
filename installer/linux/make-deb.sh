#!/usr/bin/env bash
# Builds SoundWave_<version>_amd64.deb from an existing Linux build:
#   app:     app/build/SoundWave_artefacts/Release/SoundWave
#   plugins: build/*_artefacts/Release/VST3/*.vst3
# Usage (from the repo root): installer/linux/make-deb.sh [version]
set -euo pipefail
ver="${1:-0.9.0}"
root="$(cd "$(dirname "$0")/../.." && pwd)"
pkg="$(mktemp -d)/soundwave"
mkdir -p "$pkg/DEBIAN" "$pkg/opt/soundwave" "$pkg/usr/bin" "$pkg/usr/lib/vst3" \
         "$pkg/usr/share/applications" "$pkg/usr/share/icons/hicolor/512x512/apps" "$pkg/usr/share/mime/packages"
install -m755 "$root/app/build/SoundWave_artefacts/Release/SoundWave" "$pkg/opt/soundwave/SoundWave"
ln -s /opt/soundwave/SoundWave "$pkg/usr/bin/soundwave"
for p in "$root"/build/*_artefacts/Release/VST3/*.vst3; do cp -r "$p" "$pkg/usr/lib/vst3/"; done
install -m644 "$root/brand/icon.png" "$pkg/usr/share/icons/hicolor/512x512/apps/soundwave.png"
cat > "$pkg/usr/share/applications/soundwave.desktop" <<D
[Desktop Entry]
Type=Application
Name=SoundWave
Comment=Estudio de música
Exec=soundwave %f
Icon=soundwave
Categories=AudioVideo;Audio;Music;
MimeType=application/x-soundwave-project;
D
cat > "$pkg/usr/share/mime/packages/soundwave.xml" <<M
<?xml version="1.0" encoding="UTF-8"?>
<mime-info xmlns="http://www.freedesktop.org/standards/shared-mime-info">
  <mime-type type="application/x-soundwave-project">
    <comment>Proyecto de SoundWave</comment>
    <glob pattern="*.swd"/>
  </mime-type>
</mime-info>
M
cat > "$pkg/DEBIAN/control" <<C
Package: soundwave
Version: $ver
Section: sound
Priority: optional
Architecture: amd64
Depends: libasound2 | libasound2t64, libfreetype6, libfontconfig1, libpng16-16 | libpng16-16t64
Recommends: libmp3lame0
Maintainer: SoundWave
Description: SoundWave, estudio de música con 17 plugins propios
 DAW con línea de tiempo, vista GRID para directo y plugins VST3 propios.
C
cat > "$pkg/DEBIAN/postinst" <<P
#!/bin/sh
update-desktop-database -q 2>/dev/null || true
update-mime-database /usr/share/mime 2>/dev/null || true
gtk-update-icon-cache -q /usr/share/icons/hicolor 2>/dev/null || true
P
chmod 755 "$pkg/DEBIAN/postinst"
out="$root/SoundWave-Linux.deb"
dpkg-deb --root-owner-group --build "$pkg" "$out" >/dev/null
echo "$out"
