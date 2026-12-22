# Nili Dive

A game for the terminal, written in [Nili](https://www.nili-lang.org). You are a seal. Dive, catch fish, and get back up before your air runs out.

![A seal catching fish in the terminal](dive.gif)

Fish only count once you are back at the surface, and the more you bring up in one dive, the more each of them is worth. Better fish live deeper, where it is dark and there are sharks. When a dive goes wrong, `u` rewinds the last 4 seconds.

## Play

```
curl -fsSL https://raw.githubusercontent.com/tuna4ll/nilidive/main/install.sh | sh
nili-dive
```

That puts one file into `~/.local/bin`. You can also take it from the [releases](https://github.com/tuna4ll/nilidive/releases) yourself. There are downloads for Linux on x86_64 and for Macs with Apple silicon.

On Windows it runs in WSL. The window needs at least 56 columns and 18 rows. A terminal with true color looks best, with 256 colors it works too.

| key | |
|---|---|
| arrows, wasd | swim |
| space | dash, costs air |
| u | rewind 4 seconds |
| p | pause |
| q | quit |

Your best score is kept in `~/.nili-dive`.

## Build it yourself

You need [Nili](https://www.nili-lang.org) 0.5.2 or newer.

```
git clone https://github.com/tuna4ll/nilidive
cd nilidive
nili build main.nili -o nili-dive -O2
```

## Code

`world.nili` is the game itself and knows nothing about the screen. `draw.nili` paints it, `canvas.nili` turns pixels into the fewest changes the terminal needs, `term.nili` reads keys, and `main.nili` has the screens and the loop. `nili test tests.nili` runs the tests.

MIT
