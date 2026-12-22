#!/bin/sh
# puts the newest nili-dive into ~/.local/bin
set -e
case "$(uname -s) $(uname -m)" in
    "Linux x86_64") name=linux-x86_64 ;;
    "Darwin arm64") name=macos-arm64 ;;
    *) echo "there is no download for $(uname -s) $(uname -m), build it with nili instead" >&2; exit 1 ;;
esac
dir=$HOME/.local/bin
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
curl -fsSL "https://github.com/tuna4ll/nilidive/releases/latest/download/nili-dive-$name.tar.gz" -o "$tmp/game.tar.gz"
tar xzf "$tmp/game.tar.gz" -C "$tmp"
mkdir -p "$dir"
mv "$tmp/nili-dive" "$dir/nili-dive"
case ":$PATH:" in
    *":$dir:"*) echo "installed, play it with: nili-dive" ;;
    *) echo "installed, play it with: $dir/nili-dive" ;;
esac
