#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-2.0-or-later
set -euo pipefail
project=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
scratch=$(mktemp -d -t glass-for-linux-rpm.XXXXXX)
trap 'python3 -c "import shutil,sys; shutil.rmtree(sys.argv[1])" "$scratch"' EXIT
sources="$scratch/rpm/SOURCES"
install -d "$sources" "$project/dist"

case "${1:-panel}" in
    panel)
        spec=glass-for-linux
        revision=2ef07fa1a2a062da12289ad8de1393e01f5c1d8e
        upstream=https://github.com/4v3ngR/kwin-effects-glass.git
        archive=kwin-glass
        assets=glass-for-linux-assets
        patch="$project/patches/kwin-glass.patch"
        files=(COPYING README.md NOTICE.md packaging/LICENSE-Breeze profiles/default.json profiles/native-apps.list common/nativeglassapps.h theme tool/render-themes.py tool/piss-caca-glass-bl-edition)
        ;;
    windows)
        spec=glass-for-linux-windows
        revision=fae34ee82f190146a6320afd3eab6da9e50230dd
        upstream=https://github.com/KDE/breeze.git
        archive=breeze-glass
        assets=glass-for-linux-window-assets
        patch="$project/patches/window-style.patch"
        files=(profiles/windows.json common/nativeglassapps.h packaging/breeze-glass.themerc theme/gtk)
        ;;
    *)
        printf 'Usage: %s [panel|windows]\n' "$0" >&2
        exit 2
        ;;
esac

git init -q "$scratch/upstream"
git -C "$scratch/upstream" fetch --quiet --depth 1 "$upstream" "$revision"
test "$(git -C "$scratch/upstream" rev-parse FETCH_HEAD)" = "$revision"
git -C "$scratch/upstream" archive --format=tar --prefix="$archive/" "$revision" |
    gzip -n > "$sources/$archive.tar.gz"
tar -C "$project" --transform='s,^,project/,' -czf "$sources/$assets.tar.gz" "${files[@]}"
cp "$patch" "$sources/"
rpmbuild -ba --define "_topdir $scratch/rpm" "$project/packaging/$spec.spec"
find "$scratch/rpm/RPMS" "$scratch/rpm/SRPMS" -type f -name '*.rpm' -exec cp '{}' "$project/dist/" \;
printf 'Packages are in %s/dist\n' "$project"
