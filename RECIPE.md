# NA29 Islands Rice for Herdr

A macOS terminal and coding-agent desktop with a numbered workspace sidebar
that groups agents by what they need from you, a vim-style Go to menu, an
expandable prompt/reply activity log, a usage dashboard and a Files / Changes /
Context panel. Two window styles (Focused and Islands), 18 dark and 10 light
themes, and one Settings panel for appearance, keys and integrations.

![NA29 Islands Rice for Herdr](preview.png)

## What you see

A 232px sidebar (draggable 232–480) and a flexible work area. The window has
no system titlebar; traffic lights sit at `[18, 18]`. Herdr's Ink theme is the
default dark theme and Paper the light one; `look.accent` null means the
theme's own accent. Islands take the theme's chrome colour and panes its
background; `applyLook` also solves readable `dim`/`muted` inks per theme.

**Focused** (`look.style: "shell"`, the default): the sidebar and bars have no
surface of their own, only the terminal is a card (radius 12, accent border
only when the tab is split). 42px brand row, 36px tab strip, 26px text-only
status bar and 26px sidebar footer. No wallpaper, no transparency.

**Islands** (`look.style: "islands"`): every section is a panel. By default they
sit on the theme's dark canvas (`background.on: false`); with the wallpaper on
they float over `backgrounds/na29-aurora.jpg` (or a gradient, solid or your own
image) and a dim veil. Gap 6, island radius 12, section radius 6;
46px brand row, 40px tab strip, 34px status bar with pills and meters, 40px
footer, so the pane and sidebar edges line up. Pane headers are on. Islands,
cards and panes have their own opacity (88 / 74 / 83%) when see-through is on.

Words use Geist, numbers/keycaps Geist Mono, terminals JetBrains Mono; type
sizes are only 11, 12, 13, 14, 16 and 18; spacing is on a 2px grid. Accent only
means "you are here" (focused pane, current tab and space, selection at accent
20%; 12% on light themes). Colour means state: gold working, red needs you,
green/foam done; finished pills are neutral. Claude is `#d97757`.

The sidebar has the brand row, the agent list (Workspaces, Agents or Attention
view), an optional Activity card, the Usage card and a footer with Settings
and Add machine. Workspace numbers are plain zero-padded type (`01`), names
semibold, agent titles regular. Agent rows are two lines (42px): title and
status or age, then your latest prompt (or the folder) in Workspaces, or the
workspace's number and name in Agents/Attention. Folded, the sidebar is a 52px
rail: expand, new space, workspace numbers with status dots, Settings.

The work area has the tab strip (only the active tab is a pill), the panes,
the hidden 280–800px panel (`sleek-files` / `sleek-changes` / `my-context`,
remembered per workspace) and the status bar: CPU, memory, battery, music with
transport controls, Wispr Flow numbers, date and clock.

## How it behaves

- Working agents have a gold native spinner; blocked agents a red `!`; done
  agents a foam dot. Idle agents are quiet (some picker rows use a hollow idle
  marker). The app distinguishes a completed unseen run from a viewed idle
  agent. Space/tab status follows the most urgent agent.
- Selecting a workspace, tab or agent navigates to it; headings fold groups.
  Sidebar controls collapse it to the 52px rail and restore its remembered
  width; resizing has hard stops (full 232–480 or rail, nothing in between).
- The sidebar view menu picks Workspaces, Agents or Attention
  (`sidebar.agentView`). Attention groups Needs you, Ready to review, Running,
  Waiting for shells and Idle. An idle/done agent with live background shells
  in its own terminal is shown as waiting; its pulse opens a popup of those
  shells (rescanned every 2s) and a click follows a shell's output. A
  backgrounded Claude session that is replying reads as running. `Cmd+[ / ]`
  follow the visible order.
- Tabs have a new-tab menu and Files/Changes/Context controls. Context lists the
  focused Claude session's CLAUDE.md files and skills, listed versus loaded, read
  from its transcript by `my-context/extract.py`; pane headers focus,
  split, zoom and close the target pane. Herdr's top-center grip handles pane
  dragging; pane boundaries resize. Top strips drag the native window.
- Cmd+P opens Go to (700px wide, top offset 56px, 80% window height). NORMAL
  mode uses `j/k`, `l`/Enter, `h`, `gg/G`, Ctrl+D/U. `/` enters INSERT search;
  deleting the leading slash returns to NORMAL; Escape closes. It lists agents that
  need you first, then spaces, tabs and actions; `1`–`9` jump to a workspace and
  `x` closes a tab.
- Ctrl+A opens an opaque grouped prefix cheat sheet. `c/n/p` operate on tabs,
  `%`/`"` split, `h/j/k/l` and arrows focus panes, `z/x` zoom/close, `J/K`
  change spaces, `s/g/a/u` open Settings/Go to/Activity/Usage, `t/b` toggle transparency
  and sidebar, `d` minimizes. `?` reveals extra keys, 1–9/0 selects tabs 1–10.
  Only the space actions repeat, for 500ms by default; the initial wait has no
  timeout. A second Ctrl+A forwards the literal prefix.
- Cmd+, opens Settings (880px wide, 88% height). Its sections are Appearance,
  Wallpaper, Sidebar, Bars, Terminal, Sounds, Keys and General. Slider releases
  apply changes. Wallpaper selection copies the chosen image locally; gradients
  and solids require no image. Ctrl+A `t` disables/enables all three opacity
  layers together without changing their saved values.
- Ctrl+H/J/K/L focuses a neighbor or forwards the key to the terminal when no
  neighbor exists. Cmd+N asks for a workspace name before creating it. Cmd+B
  hides the sidebar without disabling the zero-height key/settings controller.
- Activity tracks one run from start to finish while the sidebar copy is alive.
  The log (760px wide, 84% height via the prefix menu) has summaries, status
  filters and search. `j/k`, `gg/G`, Ctrl+D/U navigate; Enter expands the prompt
  and reply, `l` opens its tab, `y` copies the prompt, `q`/Escape closes.
  Keep 200 runs and show six sidebar rows by default; clearing is confirmed.
- Usage reads 5h/7d windows, reset countdowns and recent/live provider state.
  No reading is displayed as unknown, not invented. Details opens a 92% dialog
  with Cost, Tokens and Limits tabs over 24h/7/30/90 days, per provider, model
  and day, from local Claude/Codex JSONL and OpenCode SQLite (`usage.py`).
- `my-ping` pops an optional image beside Herdr's notification toast when an
  agent finishes unseen or needs you (`ping.thumbsUp`, off by default).
- `look.square` draws every personal mod's corners square. Music controls operate on
  a running player. Wispr's pill shows numeric statistics, never dictated text.

## Built from

The main layout tree is:

```text
root (row: canvas or wallpaper, no system titlebar, traffic_lights [18,18])
└── dim (row: wallpaper veil; padding/gap from look.gap in Islands)
    ├── sidebar (column, 232px, 232–480)
    │   ├── brand → sleek-chrome (42px Focused / 46px Islands)
    │   ├── sidebar-lists (column, not resizable)
    │   │   ├── spaces → sleek-workspaces (flex; Workspaces/Agents/Attention)
    │   │   ├── activity → sleek-activity (fits content; hidden by default)
    │   │   └── usage → sleek-usage (fits content)
    │   └── sidebar-footer → sleek-chrome {footer:true}
    └── work (column)
        ├── tabs → sleek-tabs (36 / 40px)
        ├── work-body (row)
        │   ├── main → active tab; pane header sleek-pane (Islands)
        │   └── panel (hidden column, 280–800px)
        │       └── panel-body (stack: sleek-files | sleek-changes | my-context)
        ├── status → sleek-status (26 / 34px)
        ├── my-keys (0px, always alive)
        └── my-ping (0px, notification image)
```

`sleek-pane` receives Herdr's `pane` and `terminal` props. `sleek-chrome` uses
`footer:true` for the bottom controls. `sleek-activity` uses `log:true` or an
overlay prop to become the log; only its sidebar instance records runs.
Overlays are `my-goto`, `tmux-prefix`, `my-settings`, `my-prompt` and the
`sleek-usage` dashboard; the prompt
receives the command/arguments to run after naming. The fallback layouts use
`my-chrome`, `my-spaces`, `my-agents`, `my-workspaces`, `my-tabs`, `my-pane`,
`my-status`, `my-activity`, `my-usage` and the same `my-keys` controller.

Use Herdr's shipped `new-menu`, `machine-add`, prompt/menu
helpers, `workspace-chrome` SVGs, `icons/` and brand image. These are supplied
by Herdr and are not copied into the recipe package. Code uses `View`, native
builders, `InputState`, `SliderState`, focus handles, timers for polling and
native `.spin()` animation. No HTML, browser, Node APIs in mods, or JS timeouts.

Live state comes from `spaces`, `agents`, `panes`, `terminals`, `focused`,
`layout`, `theme`, `settings`, `keys`, `shared` and `localStorage`. Actions use
`run` commands for space/tab selection and creation, pane focus/split/zoom/close,
layout show/hide/resize/select, app preferences and overlays; `openOverlay` and
`closeOverlay` control dialogs. `hc` lists machines and forwards terminal keys.
`exec` runs local/remote Git status commands, Python helpers, AppleScript player
queries/controls, `pgrep`, `pbcopy`, `open`, `afplay`, `sips`, and optional `ffmpeg`.
System metrics use `ps`, `vm_stat`, `sysctl`, `pmset`; Wispr uses read-only SQLite.

`rice.json` is flat settings data loaded into shared `rice`. Both `my-keys` and
`my-settings` define matching DEFAULTS. Settings changes shared state;
`my-keys` alone writes rice, relevant keys and the `na29-islands` look. Herdr's
preferences remain in `settings.json`. Use `readTextFile`/`writeTextFile` with
expected prior contents, and `appHome()` for Settings writes.

The optional Python hook reads stdin JSON and, if needed, the tail of an agent
transcript, then writes local activity JSONL. OpenCode's plugin uses Node APIs
inside OpenCode, not inside a Herdr mod. Usage reads Claude's local status-line
snapshot (`claude-cache.py`), Codex session logs and OpenCode's database. No cached data, personal art, sounds or font files
ship here; choose your own artwork and use Herdr's default sounds.

## Watch out

- Validate on Herdr 0.1.20 or a compatible gpui-kit API. `check` covers initial
  rendering, not deferred rows or every asynchronous state. Inspect real frames.
- `SliderState` with minimum above 100 aborts this app version: scale ranges
  down (sidebar width ÷4, repeat time ÷50), then scale released values back up.
- `line_height` is a multiplier. `.bg()` takes colors, not gradients. Use
  `#00000000`, not `transparent`; never pass null as a child or shadow a method
  with a data field. Every async callback needs its own context.
- DEFAULTS must match in both Settings and the writer. Appearance is written
  only when relevant shared rice fields change. Reading a manually changed
  rice file at startup does not itself reapply the layout; keep manual layout
  and key edits in sync. Do not edit Herdr's generated type files or shipped mods.
- Metrics, clipboard, media and wallpaper support assume macOS. Python stdlib
  works without Pillow; `sips` is the fallback. macOS sound conversion needs
  ffmpeg. Wispr/schema and agent log changes can make optional data unavailable.
- Some metric/usage helper paths use `home()/.config/herdr-app`; alternate
  HERDR_APP_HOME is suitable for checks, but is not a complete runtime sandbox.
- Claude usage needs a status-line snapshot writer; hooks alone are insufficient.
  The supplied OpenCode 2.x path has no prompt/reply recorder. No context-window
  bars are implemented for Codex/OpenCode.
- Shared run history and cache JSONL contain private text. Never publish them.

## Done when

1. Every copied mod passes `HERDR_APP_HOME="$PWD" herdr-app check "$PWD/mods/<name>"`;
   remove generated `gpui-kit.d.ts` and `jsconfig.json` afterwards.
2. Installing into a detached config preserves a complete backup, copies only
   the payload, and `layout.switch --name na29-islands` shows the islands. The
   alternative layouts can also be selected without missing mods.
3. Settings changes opacity independently for islands/cards/panes, dimming stays
   behind them, menus stay opaque, and values persist after restarting Herdr.
4. Go to switches between NORMAL and INSERT, opens a selected tab and closes on
   Escape. Prefix navigation, double-prefix forwarding, and pane-edge forwarding
   work. Hiding the sidebar leaves key actions available.
5. A harmless sample run appears once in Activity, expands to its prompt/reply
   with hooks installed, and can be searched and opened. Missing hooks/data
   produce an understandable empty/unknown state.
6. CPU/memory display, battery appears when present, media works when authorized,
   Wispr shows numbers only, and usage windows reflect real local snapshots.
7. Choosing a theme in Settings recolors terminals, islands, panes and menus, in
   both window styles and in light and dark.
8. `node --experimental-default-type=module` runs `sleek-workspaces/tests` and
   `sleek-usage/tests`, and `python3 sleek-usage/tests/test_usage.py` passes.
