# RTK - Rust Token Killer

**Usage**: Token-optimized CLI proxy (cuts up to 90% of bash output)

## Meta Commands (always use rtk directly)

```bash
rtk gain              # Show token savings analytics
rtk gain --history    # Show command usage history with savings
rtk discover          # Analyze Claude Code history for missed opportunities
rtk proxy <cmd>       # Execute raw command without filtering (for debugging)
```

## Installation Verification

```bash
rtk --version         # Should show: rtk X.Y.Z
rtk gain              # Should work (not "command not found")
which rtk             # Verify correct binary
```

⚠️ **Name collision**: If `rtk gain` fails, you may have reachingforthejack/rtk (Rust Type Kit) installed instead.

## Hook-Based Usage

All other commands are automatically rewritten by the Claude Code hook.
Example: `git status` → `rtk git status` (transparent, 0 tokens overhead)

Refer to CLAUDE.md for full command reference.

## Read Filtering

`rtk read` defaults to `-l none` (passthrough, ~5% savings). Pick the level deliberately:

- `rtk read -l minimal <file>` — **default for reconnaissance**: locating code, checking
  whether something exists, scanning a large file. Strips comments only; no code is lost,
  but line numbers shift relative to disk.
- `rtk read <file>` (no flag) — **required before editing**, and whenever comments carry
  intent: ADRs, CLAUDE.md, markdown, design rationale.
- `rtk read -l aggressive <file>` — imports only. Dependency check, nothing else.

Never base an Edit `old_string` or a line reference on `-l minimal` output.
