# Claude usage limits

Activity hooks collect prompts and replies, not rate limits. The usage card and
the dashboard's Limits tab read a local snapshot written from Claude's
status-line JSON input by `mods/sleek-usage/claude-cache.py` (installed with
the mods). It keeps only the `rate_limits` object, merges each window (5-hour,
7-day and any model-specific ones) with the time it was seen, and never calls a
usage API.

If you don't already have a custom status line, copy the minimal one here and
merge this property into `~/.claude/settings.json`:

```sh
mkdir -p "$HOME/.config/herdr-app/integrations"
cp integrations/claude/usage-statusline.py "$HOME/.config/herdr-app/integrations/"
```

```json
{
  "statusLine": {
    "type": "command",
    "command": "python3 -I \"$HOME/.config/herdr-app/integrations/usage-statusline.py\""
  }
}
```

It prints the model name and feeds the cache. If you already have a status
line, keep it and add one line to it. In a shell wrapper:

```sh
input=$(cat)
printf '%s' "$input" | python3 -I "$HOME/.config/herdr-app/mods/sleek-usage/claude-cache.py" 2>/dev/null || true
printf '%s' "$input" | /path/to/your-existing-statusline
```

Do not point the last line back to the wrapper itself. A window Claude stops
reporting keeps its last reading, labelled with its age; a passed reset shows
as unknown until the next report. To uninstall, restore your previous
`statusLine` setting or remove the cache line.
