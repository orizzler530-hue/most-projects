#!/usr/bin/env python3
"""lfm - a small Last.fm client for the terminal (standard library only)."""

import argparse
import builtins
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API_URL = "https://ws.audioscrobbler.com/2.0/"
CONFIG = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config")) / "lfm" / "config.json"
PERIODS = {"week": "7day", "month": "1month", "quarter": "3month",
           "half": "6month", "year": "12month", "all": "overall"}
COLOR = sys.stdout.isatty() and "NO_COLOR" not in os.environ


def print(*values, **kwargs):
    """Everything the program shows is lowercase."""
    builtins.print(*(str(v).lower() for v in values), **kwargs)


def clean(text):
    """Drop control characters so API data can't mess with the terminal."""
    return "".join(c for c in str(text) if c.isprintable())


def style(text, code):
    text = clean(text)
    return f"\033[{code}m{text}\033[0m" if COLOR else text


def bold(t): return style(t, "1")
def dim(t): return style(t, "2")
def red(t): return style(t, "31")
def cyan(t): return style(t, "36")


def green(t): return style(t, "32")


def header(title):
    print(f"\n  {red('♫')} {bold(title)}")
    print("  " + dim("─" * 44))


def num(value):
    return f"{int(value or 0):,}"


def as_list(value):
    """Last.fm returns a dict instead of a list when there is only one item."""
    if not value:
        return []
    return value if isinstance(value, list) else [value]


def load_config():
    try:
        return json.loads(CONFIG.read_text())
    except (OSError, ValueError):
        return {}


def api(method, **params):
    key = os.environ.get("LASTFM_API_KEY") or load_config().get("api_key")
    if not key:
        sys.exit("no api key. run: .login")
    params = {k: v for k, v in params.items() if v is not None}
    params.update(method=method, api_key=key, format="json")
    request = urllib.request.Request(
        API_URL + "?" + urllib.parse.urlencode(params),
        headers={"User-Agent": "lfm-cli/0.1"})
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            data = json.load(response)
    except urllib.error.HTTPError as e:
        try:
            data = json.load(e)
        except ValueError:
            sys.exit(f"last.fm returned http {e.code}")
    except (urllib.error.URLError, TimeoutError, ValueError) as e:
        sys.exit(f"could not reach last.fm: {e}")
    if "error" in data:
        sys.exit(f"last.fm error: {clean(data.get('message', data['error']))}")
    return data


def username(args, required=True):
    name = args.user or load_config().get("username")
    if not name and required:
        sys.exit("no username. add a name or run: .login")
    return name


def cmd_setup(args):
    print("Get a free API key at https://www.last.fm/api/account/create")
    old = load_config()
    key = input("api key: ").strip() or old.get("api_key")
    user = input("last.fm username: ").strip() or old.get("username")
    CONFIG.parent.mkdir(parents=True, exist_ok=True)
    CONFIG.touch(mode=0o600, exist_ok=True)
    CONFIG.write_text(json.dumps({"api_key": key, "username": user}))
    builtins.print(f"saved to {CONFIG}")


def cmd_search(args):
    query = " ".join(args.query)
    kind = args.type
    data = api(f"{kind}.search", **{kind: query}, limit=args.limit)
    items = as_list(data["results"][f"{kind}matches"].get(kind))
    if not items:
        print("Nothing found.")
    header(f"Results for {query}")
    for i, item in enumerate(items, 1):
        line = f"  {dim(f'{i:>2}')}  {bold(item['name'])}"
        if kind != "artist":
            line += f" - {cyan(item['artist'])}"
        if item.get("listeners"):
            line += dim(f"  ({num(item['listeners'])} listeners)")
        print(line)


def recent(user, limit):
    data = api("user.getRecentTracks", user=user, limit=limit)
    return as_list(data["recenttracks"].get("track"))


def is_playing(track):
    return track.get("@attr", {}).get("nowplaying") == "true"


def print_track(track):
    if is_playing(track):
        mark, when = green("▶"), green("now playing")
    else:
        uts = int(track.get("date", {}).get("uts", 0))
        mark, when = dim("•"), dim(time.strftime("%d %b %H:%M", time.localtime(uts)))
    print(f"  {mark} {bold(track['name'])} {dim('by')} {cyan(track['artist']['#text'])}")
    album = track.get("album", {}).get("#text")
    print(f"    {when}" + (dim(f"  ·  {album}") if album else ""))


def cmd_np(args):
    tracks = recent(username(args), 1)
    if not tracks:
        print("No scrobbles yet.")
        return
    header("Last track")
    print_track(tracks[0])
    print()


def cmd_recent(args):
    header("Recent tracks")
    for track in recent(username(args), args.limit)[:args.limit + 1]:
        print_track(track)
    print()


def cmd_top(args):
    kind = args.what.rstrip("s")
    data = api(f"user.getTop{kind}s", user=username(args),
               period=PERIODS[args.period], limit=args.limit)
    items = as_list(data[f"top{kind}s"].get(kind))
    if not items:
        print("No scrobbles in that period.")
    header(f"Top {kind}s · {args.period}")
    most = max((int(x["playcount"]) for x in items), default=1) or 1
    for i, item in enumerate(items, 1):
        line = f"  {dim(f'{i:>2}')}  {bold(item['name'])}"
        if kind != "artist":
            line += f" {dim('by')} {cyan(item['artist']['name'])}"
        print(line)
        bar = "█" * max(1, round(24 * int(item["playcount"]) / most))
        print(f"      {red(bar)} {dim(num(item['playcount']))}")
    print()


def tags_of(info, field):
    tags = info.get(field)
    if not isinstance(tags, dict):
        return ""
    return ", ".join(clean(t["name"]) for t in as_list(tags.get("tag")))


def cmd_artist(args):
    name = " ".join(args.name) or None
    if not name:
        tracks = recent(username(args), 1)
        if not tracks:
            sys.exit("no scrobbles yet. give an artist name.")
        name = tracks[0]["artist"]["#text"]
    a = api("artist.getInfo", artist=name, autocorrect=1,
            username=username(args, required=False))["artist"]
    stats = a["stats"]
    header(a["name"])
    print(f"  {num(stats['listeners'])} listeners, {num(stats['playcount'])} plays")
    if "userplaycount" in stats:
        print(f"  Your plays: {num(stats['userplaycount'])}")
    if tags_of(a, "tags"):
        print('  ' + dim(tags_of(a, "tags")))


def cmd_track(args):
    if args.name:
        query = " ".join(args.name)
        found = as_list(api("track.search", track=query, limit=1)
                        ["results"]["trackmatches"].get("track"))
        if not found:
            sys.exit("track not found.")
        artist, title = found[0]["artist"], found[0]["name"]
    else:
        tracks = recent(username(args), 1)
        if not tracks:
            sys.exit("no scrobbles yet. give a track name.")
        artist, title = tracks[0]["artist"]["#text"], tracks[0]["name"]
    t = api("track.getInfo", artist=artist, track=title,
            username=username(args, required=False))["track"]
    header(f"{t['name']} · {t['artist']['name']}")
    if t.get("album"):
        print(f"  Album: {clean(t['album']['title'])}")
    seconds = int(t.get("duration") or 0) // 1000
    if seconds:
        print(f"  Length: {seconds // 60}:{seconds % 60:02}")
    print(f"  {num(t.get('listeners'))} listeners, {num(t.get('playcount'))} plays")
    if "userplaycount" in t:
        print(f"  Your plays: {num(t['userplaycount'])}")
    if tags_of(t, "toptags"):
        print('  ' + dim(tags_of(t, "toptags")))


def cmd_watch(args):
    user, last = username(args), None
    print(dim("Watching. Press Ctrl+C to stop."))
    while True:
        tracks = recent(user, 1)
        if tracks and is_playing(tracks[0]):
            current = (tracks[0]["artist"]["#text"], tracks[0]["name"])
            if current != last:
                print_track(tracks[0])
                last = current
        time.sleep(15)


def cmd_album(args):
    if args.name:
        query = " ".join(args.name)
        found = as_list(api("album.search", album=query, limit=1)
                        ["results"]["albummatches"].get("album"))
        if not found:
            sys.exit("album not found.")
        artist, title = found[0]["artist"], found[0]["name"]
    else:
        tracks = recent(username(args), 1)
        if not tracks or not tracks[0].get("album", {}).get("#text"):
            sys.exit("no current album. give an album name.")
        artist, title = tracks[0]["artist"]["#text"], tracks[0]["album"]["#text"]
    a = api("album.getInfo", artist=artist, album=title,
            username=username(args, required=False))["album"]
    header(f"{a['name']} · {a['artist']}")
    print(f"  {num(a.get('listeners'))} listeners, {num(a.get('playcount'))} plays")
    if "userplaycount" in a:
        print(f"  Your plays: {num(a['userplaycount'])}")
    tracks = a.get("tracks")
    if isinstance(tracks, dict):
        for i, t in enumerate(as_list(tracks.get("track")), 1):
            print(f"  {i:>2}. {clean(t['name'])}")


def cmd_profile(args):
    u = api("user.getInfo", user=username(args))["user"]
    since = time.strftime("%d %b %Y", time.localtime(int(u["registered"]["unixtime"])))
    header(u["name"])
    print(f"  {num(u['playcount'])} scrobbles since {since}")
    print('  ' + dim(u["url"]))


def cmd_link(args):
    name = urllib.parse.quote(username(args))
    print(f"https://www.last.fm/user/{name}")


try:
    DATA = json.loads(Path(__file__).resolve().with_name("commands.json").read_text())
except (OSError, ValueError) as e:
    sys.exit(f"could not load commands.json: {e}")

LOOKUP = {alias: c["name"] for c in DATA["commands"]
          for alias in [c["name"], *c["aliases"]]}

PERIOD_KEYS = {"weekly": "week", "monthly": "month", "quarterly": "quarter",
               "half": "half", "yearly": "year", "alltime": "all"}
TIMES = {word: PERIOD_KEYS[period]
         for period, aliases in DATA["periods"].items()
         for word in [period, *aliases]}


def show_help(_):
    header("Commands")
    for c in DATA["commands"]:
        left = f".{c['name']} {c['usage']}"
        short = " ".join("." + a for a in c["aliases"])
        print(f"  {red(f'{left:<24}')}{c['description']}  {dim(short)}")
    print("\n  " + dim("Periods: " + " ".join(DATA["periods"])) + "\n")


def run(words):
    word = words[0].lower().lstrip(".!")
    rest = words[1:]
    name = LOOKUP.get(word)
    if name == "quit":
        return
    if not name:
        print(f"Unknown command. Type .help")
        return
    args = argparse.Namespace(user=None, limit=10, name=rest)

    if name in ("fm", "recent", "profile", "lfm", "watch"):
        if rest:
            args.user = rest[0].removeprefix("lfm:")
    elif name in ("ta", "tab", "tt"):
        args.what = {"ta": "artists", "tab": "albums", "tt": "tracks"}[name]
        args.period = "week"
        for item in rest:
            if item.lower() in TIMES:
                args.period = TIMES[item.lower()]
            else:
                args.user = item.removeprefix("lfm:")
    elif name == "search":
        if not rest:
            print("Usage: .search <words>")
            return
        args.query, args.type = rest, "track"

    commands = {
        "login": cmd_setup, "fm": cmd_np, "recent": cmd_recent,
        "ta": cmd_top, "tab": cmd_top, "tt": cmd_top,
        "artist": cmd_artist, "album": cmd_album, "track": cmd_track,
        "search": cmd_search, "profile": cmd_profile, "lfm": cmd_link,
        "watch": cmd_watch, "help": show_help,
    }
    commands[name](args)


def main():
    if len(sys.argv) > 1:
        try:
            run(sys.argv[1:])
        except (KeyboardInterrupt, EOFError):
            print()
        return

    try:
        import readline  # noqa: F401  (arrow keys and history)
    except ImportError:
        pass
    header("lfm · Last.fm in your terminal")
    print("  " + dim("type .help for commands, .quit to leave") + "\n")
    # \001 \002 tell readline the color codes take no space
    prompt = "\001\033[1;31m\002♫ ›\001\033[0m\002 " if COLOR else "♫ › "
    while True:
        try:
            words = input(prompt).split()
        except (KeyboardInterrupt, EOFError):
            print()
            break
        if not words:
            continue
        if LOOKUP.get(words[0].lstrip(".!").lower()) == "quit":
            break
        try:
            run(words)
        except SystemExit as e:  # show errors without closing the prompt
            print(e)
        except KeyboardInterrupt:
            print()


if __name__ == "__main__":
    main()
