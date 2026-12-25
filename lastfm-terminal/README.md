# lfm

last.fm in your linux terminal, with commands inspired by the .fmbot discord bot. lfm is its own project and isn't affiliated with .fmbot or last.fm.

## you need

- python 3.9 or newer (no extra packages)
- a last.fm account
- a [last.fm api key](https://www.last.fm/api/account/create), which needs **last.fm pro**

## files

| file | what it does |
| --- | --- |
| `lfm.py` | the program |
| `commands.json` | command names, short forms, descriptions, periods and genres |

keep both in the same folder.

## start

```bash
python3 lfm.py
```

then type `.login` and enter your api key and username. they're saved in `~/.config/lfm/config.json`.

to run it as `lfm` from anywhere:

```bash
mkdir -p ~/.local/bin
cp lfm.py ~/.local/bin/lfm
cp commands.json ~/.local/bin/
chmod +x ~/.local/bin/lfm
```

if `lfm` isn't found, add `~/.local/bin` to your `PATH`.

## commands

use them at the prompt (`.fm`) or from your shell (`python3 lfm.py fm`). the dot is optional.

| command | short forms | what it does |
| --- | --- | --- |
| `.login` | | save your api key and username |
| `.fm [user]` | `.np` | now playing or last played |
| `.recent [user]` | `.r` | last 10 scrobbles |
| `.watch [user]` | | live song updates (ctrl+c to stop) |
| `.ta [period] [user]` | `.topartists` `.artists` | top 10 artists |
| `.tab [period] [user]` | `.topalbums` `.abl` | top 10 albums |
| `.tt [period] [user]` | `.toptracks` | top 10 tracks |
| `.artist [name]` | `.a` | artist info |
| `.album [name]` | `.ab` | album info |
| `.track [name]` | `.tr` | track info |
| `.search <words>` | `.sr` `.find` | search tracks |
| `.profile [user]` | `.stats` | scrobble total |
| `.lfm [user]` | `.lastfm` | profile link |
| `.help` | `.h` | list commands |
| `.quit` | `.exit` `.q` | leave the prompt |

## periods

`weekly` (default), `monthly`, `quarterly`, `half`, `yearly`, `alltime`, or `w m q h y a`.

```
.ta monthly
.tt y lfm:someone_else
.artist radiohead
.search daft punk
```

## editing commands.json

you can add short forms or change descriptions without touching the code. don't rename a command's `name`. a new command also needs code in `lfm.py`.

the `genres` list is stored for later and isn't used by any command yet.
