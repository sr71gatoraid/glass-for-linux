#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-2.0-or-later
set -euo pipefail
project=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
scratch=$(mktemp -d -t glass-for-linux-rpm.XXXXXX)
trap 'python3 -c "import shutil,sys; shutil.rmtree(sys.argv[1])" "$scratch"' EXIT
revision=2ef07fa1a2a062da12289ad8de1393e01f5c1d8e
git -c advice.detachedHead=false clone --quiet --depth 1 --branch 20261016-6.8.0-support \
    https://github.com/4v3ngR/kwin-effects-glass.git "$scratch/upstream"
test "$(git -C "$scratch/upstream" rev-parse HEAD)" = "$revision"
install -d "$scratch/rpm/SOURCES" "$project/dist"
git -C "$scratch/upstream" archive --format=tar --prefix=kwin-glass/ "$revision" |
    gzip -n > "$scratch/rpm/SOURCES/kwin-glass.tar.gz"
tar -C "$project" --transform='s,^,project/,' -czf "$scratch/rpm/SOURCES/glass-for-linux-assets.tar.gz" \
    COPYING README.md NOTICE.md packaging/LICENSE-Breeze profiles theme tool/render-themes.py tool/glass-for-linux
cp "$project/patches/kwin-glass.patch" "$scratch/rpm/SOURCES/"
rpmbuild -ba --define "_topdir $scratch/rpm" "$project/packaging/glass-for-linux.spec"
find "$scratch/rpm/RPMS" "$scratch/rpm/SRPMS" -type f -name '*.rpm' -exec cp '{}' "$project/dist/" \;
printf 'Packages are in %s/dist\n' "$project"
