"""Optional minimal Claude status line that also feeds Herdr's usage card.

Feed Claude's status-line JSON on stdin. It hands the `rate_limits` object to
sleek-usage's claude-cache.py (which merges each 5-hour/7-day window with the
time it was seen) and prints the model name. Python stdlib only.
If you already have a status line, call claude-cache.py from it instead (see README.md).
"""
import importlib.util
import json
from pathlib import Path
import sys

CACHE_WRITER = Path.home() / '.config/herdr-app/mods/sleek-usage/claude-cache.py'


def main():
    data = json.load(sys.stdin)
    try:
        spec = importlib.util.spec_from_file_location('claude_cache', CACHE_WRITER)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        # Only the rate limits are kept, never the rest of the input (paths, session data).
        module.update({'rate_limits': data.get('rate_limits')}, Path.home() / '.cache/agent-usage/claude.json')
    except Exception:
        pass  # the status line must still render
    print((data.get('model') or {}).get('display_name') or 'Claude Code')


if __name__ == '__main__':
    try:
        main()
    except Exception:
        print('Claude Code')
