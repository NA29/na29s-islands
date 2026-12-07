# NA29 Islands Rice for Herdr

A riced layout for the [Herdr](https://herdr.dev) desktop app, built for running
coding agents: a sidebar that tells you which agent needs you, tmux-style prefix
keys, vim-style navigation, a log of your prompts and the agents' replies, a
usage dashboard, and 28 dark and light themes. Two window styles, **Focused**
and **Islands**, and everything else is adjustable from one Settings panel.

![NA29 Islands for Herdr in the Focused style: workspaces with their agents and usage limits; fastfetch, cbonsai and btop](docs/hero.png)

## Features

**Two window styles.** *Focused* (the default) keeps the sidebar and bars flat
and makes the terminal the only raised surface. *Islands* gives every section
its own rounded panel, with pane headers and a meter-filled status bar. Both sit
on the theme's own dark background by default. Switch in Settings → Appearance.

| Focused | Islands |
| --- | --- |
| ![Focused style](docs/hero.png) | ![Islands style with the Attention view and Activity card](docs/islands.png) |

**Wallpaper and see-through islands.** For something fancier, turn on Settings →
Wallpaper and the See-through switch (or prefix `t`): the islands, cards and panes
each get their own opacity over a wallpaper, gradient or solid colour, with an
optional dim. The repo ships an original dark aurora wallpaper for this; pick
your own images from any folder.

![Islands over the bundled aurora wallpaper, see-through on](docs/wallpaper.png)

**A sidebar for agents.** Three views, picked from the icon next to the heading:

- **Workspaces**: numbered workspaces with their agents beneath. Each agent row
  has its title and status on the first line and your latest prompt on the
  second. Click a workspace title to fold it; a folded one shows its counts.
- **Agents**: one flat list across every workspace, in a stable order.
- **Attention**: agents grouped into *Needs you*, *Ready to review*, *Running*,
  *Waiting for shells* and *Idle*.

Status marks are the same everywhere: a gold spinner while working, a red `!`
when an agent needs you, a dot when it's done. An agent that finished its turn
but still has background shells running counts as *waiting*: click its pulse to
see those shells and follow their output. Ctrl+1–9 jumps to a workspace, and
the sidebar folds to a narrow rail.

<table>
<tr>
<td width="50%"><img src="docs/workspaces.png" alt="Workspaces view"></td>
<td width="50%"><img src="docs/attention.png" alt="Attention view"></td>
</tr>
</table>

**Files, Changes and Context.** A panel beside the terminals, opened from the
tab bar and remembered per workspace. *Files* is a tree of the workspace,
*Changes* is its git diff with a commit box, and *Context* lists what the
focused Claude Code session can see: the `CLAUDE.md` files it loaded and every
skill, listed versus actually loaded, with search.

<table>
<tr>
<td width="78%"><img src="docs/changes.png" alt="Claude Code writing tests with the Changes panel open"></td>
<td width="22%"><img src="docs/context.png" alt="Context panel: instructions and skills"></td>
</tr>
</table>

**Usage.** The sidebar card shows Claude Code and Codex 5-hour and 7-day limits
with reset countdowns. *Details* (or prefix `u`) opens a dashboard: estimated
API-equivalent cost and tokens per day for Claude Code, Codex and OpenCode,
over 24 hours or 7, 30 or 90 days, broken down by model and day, plus every
limit window. It reads local logs only and makes no network requests
([how it counts](mods/sleek-usage/README.md)).

![Usage dashboard: cost per day, totals and per-model breakdown](docs/usage.png)

**Themes.** 18 dark: Herdr's Ink (the default), Graphite and Moss, One Dark,
Rosé Pine and Rosé Pine Moon, Catppuccin Mocha / Macchiato / Frappé, Tokyo
Night and Storm, Dracula, Gruvbox Dark, Nord, Kanagawa, Everforest Dark,
Solarized Dark and GitHub Dark. 10 light, designed rather than inverted: Rosé
Pine Dawn, Catppuccin Latte, Tokyo Night Day, Gruvbox Light, Kanagawa Lotus,
Everforest Light, Solarized Light, GitHub Light and One Light, plus Herdr's
Paper. Terminals, sidebar, panes and menus follow the theme, and so does the
accent unless you pick another.

![Islands style in Rosé Pine Dawn](docs/light.png)

**Settings** (Cmd+,). Window style, transparency per layer, accent, theme,
square or rounded corners, wallpaper (image, gradient or solid, with dim and
fit), sidebar, bars, terminal, sounds and keys, all saved to `rice.json`.

**Go to** (Cmd+P). One picker for agents that need you, spaces, tabs and
actions. NORMAL mode: `j/k`, `l`/Enter, `h`, `gg/G`, Ctrl+D/U, `1`–`9` for a
workspace. Type `/` to search; Esc closes.

| Settings | Go to |
| --- | --- |
| ![Settings: window style, transparency, accent and themes](docs/settings.png) | ![Go to in NORMAL mode](docs/goto.png) |

**tmux-style keys.** Press the prefix, then a tmux key: `c` new tab, `n`/`p`
next and previous, `%` and `"` to split, `h/j/k/l` to move between panes, `z`
to zoom, `x` to close. Choose your prefix in Settings → Keys: Ctrl+B like tmux,
Ctrl+A (the default), or Ctrl+Space. A cheat sheet pops up while the prefix
waits, and pressing the prefix twice sends it to the program.

**Activity log** (prefix `a`). One entry per agent run, with today's totals,
status filters and search. Enter expands a run to show your prompt and the
reply; `y` copies the prompt, `l` opens the tab. The Activity card in the
sidebar shows the latest runs.

| Prefix menu | Activity log |
| --- | --- |
| ![Prefix menu](docs/prefix.png) | ![Activity log](docs/activity.png) |

**Status bar.** CPU, memory, battery, now playing (Spotify or Music, with
controls), Wispr Flow stats, date and clock. Each item can be turned off. Plain
text in the Focused style, pills and meters in Islands:

![Focused status bar](docs/status-focused.png)
![Islands status bar](docs/status-islands.png)

**Notification extras.** Pick your own sounds for "agent finished" and "agent
needs you" (MP3s in `~/.config/herdr-app/sounds`, or any macOS alert). Settings
→ Sounds → Thumbs-up pops an image beside Herdr's notification; it's off by
default and no image ships, so drop your own at `mods/my-ping/thumbs-up.png`.

## Requirements

- macOS and [Herdr](https://herdr.dev) (tested on 0.1.20), with `herdr-app` and `hc` on PATH.
- `python3` (standard library only). Fonts come with Herdr.
- Optional: Spotify or Music, Wispr Flow, Claude Code, Codex, OpenCode, and
  `ffmpeg` to use a macOS alert sound.

The mods run local helpers (`python3`, `git`, `hc`, `osascript`, system metrics)
and read local agent logs, Claude Code transcripts (for the Context panel) and
Wispr's database. They make no network requests of their own. Review the code
before installing.

## Install

Open Herdr once, quit it, then:

```sh
git clone https://github.com/NA29/na29s-islands.git
cd na29s-islands
./install.sh
```

The installer backs up your whole `~/.config/herdr-app` to a sibling
`herdr-app-backup-*` folder first, then copies `layouts/`, `mods/`, `themes/`,
`keys.json`, `programs.json`, `rice.json` and `settings.json`. It never deletes
files and refuses symlinked destinations (copy a Stow-managed config to a real
folder first). Your keys and settings are replaced; the backup has them.

Open Herdr and switch to the layout:

```sh
herdr-app do layout.switch --name na29-islands
```

<details>
<summary>Manual install</summary>

With Herdr closed:

```sh
backup=$(mktemp -d "$HOME/.config/herdr-app-backup-XXXXXX")
[ -d "$HOME/.config/herdr-app" ] && cp -pR "$HOME/.config/herdr-app" "$backup/config"
mkdir -p "$HOME/.config/herdr-app"
cp -pR layouts mods themes licenses "$HOME/.config/herdr-app/"
cp -p keys.json programs.json rice.json settings.json LICENSE NOTICE THIRD_PARTY.md "$HOME/.config/herdr-app/"
```

To install only part of it, copy the layout and the mods it uses, merge the keys
and settings, and check for existing `my-*`, `sleek-*` or `tmux-prefix` mods first.
`my-combined` and `my-main` are two older alternative layouts.
</details>

### Optional: activity hooks

The Activity log, the prompt line under each agent and the Context panel use
records your agents write. Back up each config, then merge (don't replace)
these entries:

| Agent | Merge | Into |
| --- | --- | --- |
| Claude Code | [hooks.json](integrations/claude/hooks.json) | `~/.claude/settings.json` |
| Codex | [hooks.json](integrations/codex/hooks.json) | `~/.codex/hooks.json`, with `hooks = true` under `[features]` in `~/.codex/config.toml` |
| OpenCode | copy [herdr-app-status.js](integrations/opencode/herdr-app-status.js) to `~/.config/opencode/` | add `"./herdr-app-status.js"` to `plugin` in `tui.jsonc` |

Restart the agent and trust the new hooks when asked. OpenCode 2.x reports
status only, not prompt text. Records stay local in `~/.cache/herdr-activity/`
(60 per terminal, prompts cut at 4,000 characters).

### Optional: Claude usage limits

Codex limits and all usage history are read from local session logs. Claude's
5-hour and 7-day limits come from its status line: see
[integrations/claude](integrations/claude/README.md).

## Keys

`Prefix → x` means press your prefix key (Ctrl+A by default), release, then press `x`.

| Key | Action |
| --- | --- |
| Cmd+P / Cmd+, | Go to / Settings |
| Cmd+N / Cmd+T | New workspace (named) / new tab |
| Ctrl+1–9 / Cmd+1–9 | Workspace / tab by number |
| Cmd+Option+[ / ] · Ctrl+Tab | Previous / next workspace · next tab |
| Cmd+[ / ] | Previous / next agent, in the sidebar's order |
| Cmd+D / Cmd+Shift+D | Split right / down |
| Ctrl+H/J/K/L | Move between panes (passed to the terminal at an edge) |
| Cmd+Shift+Enter · Cmd+W | Zoom pane · close tab |
| Cmd+B · Cmd+Shift+L | Toggle sidebar · cycle layouts |
| Prefix → `g` / `s` / `a` / `u` | Go to / Settings / Activity log / Usage |
| Prefix → `c` `n` `p` · `1`–`0` | New / next / previous tab · tab by number |
| Prefix → `%` `"` `z` `x` | Split right / down, zoom, close pane |
| Prefix → `J` / `K` | Next / previous workspace (repeatable) |
| Prefix → `t` / `b` / `d` / `?` | Transparency / sidebar / minimize / all bindings |

In the usage dashboard: `1`/`2`/`3` for Cost, Tokens and Limits, `R` refreshes,
Esc closes. The prefix (Ctrl+A, Ctrl+B or Ctrl+Space) and Ctrl+H/J/K/L can be
changed or turned off in Settings → Keys.

## Customize

Use **Settings**: it writes `rice.json` and applies the look to
`layouts/na29-islands.json` and the keys to `keys.json`. To edit `rice.json` by
hand, quit Herdr first. Herdr's own preferences (zoom, sounds, light or dark)
stay in `settings.json`. [RECIPE.md](RECIPE.md) describes how the layout is
built.

## Uninstall

Run `herdr-app do layout.switch --name main` and quit Herdr. Then move your config
aside and restore the backup the installer printed:

```sh
mv "$HOME/.config/herdr-app" "$HOME/.config/herdr-app-na29-islands"
cp -pR /path/to/herdr-app-backup-XXXXXX/config "$HOME/.config/herdr-app"
```

Remove any hook or status-line entries you added. Local records in
`~/.cache/herdr-activity/`, `~/.cache/herdr-usage/` and `~/.cache/agent-usage/`
aren't removed automatically.

## Credits

Built on [Herdr](https://herdr.dev), with [Geist](https://vercel.com/font) type.
Theme palettes come from their original projects. Licensed under
[Apache-2.0](LICENSE); see [THIRD_PARTY.md](THIRD_PARTY.md) for credits and
upstream licenses.
