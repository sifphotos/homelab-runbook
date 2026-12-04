#!/bin/zsh
# quick_compare.sh: fast name + size comparison of an EX4100 share vs a Backblaze B2 path.
# No checksums, nothing downloaded or uploaded, nothing changed on either side.
#
# Usage:
#   ./quick_compare.sh "/Volumes/<share>" "b2:<bucket>/<path>"
#
# Output goes to ~/homelab/nas-audit/<share>-<date>/:
#   nas_files.txt      every file on the NAS share (path, size)
#   cloud_files.txt    every file in the B2 path (path, size)
#   matched.txt        same name and same size in both
#   only_on_nas.txt    on the NAS but NOT in Backblaze   <- review these before wiping
#   size_differs.txt   same name, different size          <- review these too
#   only_in_cloud.txt  in Backblaze but not on the NAS (fine, just FYI)
#   summary.txt        counts

set -euo pipefail

NAS="${1:?Give the NAS share path, e.g. /Volumes/Photos}"
CLOUD="${2:?Give the B2 path, e.g. b2:my-bucket/Photos}"

share_name="$(basename "$NAS")"
out="$HOME/homelab/nas-audit/${share_name}-$(date +%F-%H%M)"
mkdir -p "$out"

# Mac junk files the NAS backup never uploads, so they'd show up as false "missing".
filters=(
  --exclude ".DS_Store" --exclude "._*" --exclude ".AppleDouble/**"
  --exclude ".Spotlight-V100/**" --exclude ".Trashes/**" --exclude ".fseventsd/**"
  --exclude "Thumbs.db" --exclude "desktop.ini" --exclude ".@__thumb/**"
)

echo "Listing the NAS share..."
rclone lsf -R --files-only --format "ps" --separator $'\t' "${filters[@]}" "$NAS" | sort > "$out/nas_files.txt"

echo "Listing the Backblaze path..."
rclone lsf -R --files-only --format "ps" --separator $'\t' "${filters[@]}" "$CLOUD" | sort > "$out/cloud_files.txt"

echo "Comparing by name and size (no checksums)..."
# rclone check exits non-zero when anything differs; that's expected here.
rclone check "$NAS" "$CLOUD" --size-only "${filters[@]}" \
  --match "$out/matched.txt" \
  --missing-on-dst "$out/only_on_nas.txt" \
  --missing-on-src "$out/only_in_cloud.txt" \
  --differ "$out/size_differs.txt" \
  --log-file "$out/check.log" || true

for f in matched only_on_nas size_differs only_in_cloud; do
  touch "$out/$f.txt"
done

{
  echo "NAS share:     $NAS"
  echo "Backblaze:     $CLOUD"
  echo "Run:           $(date)"
  echo
  echo "Files on NAS:            $(wc -l < "$out/nas_files.txt" | tr -d ' ')"
  echo "Files in Backblaze:      $(wc -l < "$out/cloud_files.txt" | tr -d ' ')"
  echo "Matched (name + size):   $(wc -l < "$out/matched.txt" | tr -d ' ')"
  echo "Only on NAS:             $(wc -l < "$out/only_on_nas.txt" | tr -d ' ')   <- review before wiping"
  echo "Same name, size differs: $(wc -l < "$out/size_differs.txt" | tr -d ' ')   <- review before wiping"
  echo "Only in Backblaze:       $(wc -l < "$out/only_in_cloud.txt" | tr -d ' ')"
} | tee "$out/summary.txt"

echo
echo "Reports saved in: $out"
open "$out"
