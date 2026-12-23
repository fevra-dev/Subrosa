# AI Tool Residue

Where AI coding assistants keep conversations on your own machine, what those files contain, how long they last, and how to audit and purge them.

**Current as of 2026-12-13** (claude-exit rows added 2026-12-23). These paths change with releases, often monthly. Each row carries a grade:
- **primary**: the vendor's own documentation
- **secondary**: vendor staff on an official forum or issue tracker, or a third-party tool's source code
- **`[UNVERIFIED]`**: seen only in one third-party tool's list of paths

Re-check this file at every Currency Protocol sweep. If a vendor doc contradicts a row, the doc wins and the row gets a dated correction in `.fable/reconciliation-log.md`.

**Composable with:**
- `redact`: `skills/redact/references/regex-patterns.md` and `skills/redact/references/crypto-patterns.md` are the patterns for the secret sweep in Step 2 below
- `git-metadata.md`: project-level agent files (`.claude/`, `.cursor/`, AGENTS.md, CLAUDE.local.md) can end up in commits
- `opsec-review`: a transcript is an inference goldmine (paths, usernames, hostnames, client names, internal URLs)

---

## Why this is a metadata problem

A coding agent's transcript is not a chat log. It is a **record of everything that passed through its tools**: file contents it read, command output, diffs, pasted text, and often the system prompt and the instruction files it loaded. Anthropic's documentation for Claude Code says it plainly. Transcripts are plaintext, file permissions are the only protection, and if a tool reads a `.env` file or a command prints a credential, that value is written to the transcript.

That makes residue a Tier 1–3 risk under the taxonomy in `SKILL.md`:

| Tier | What a transcript leaks |
|---|---|
| Tier 1, location | Rarely direct, but home-directory paths, hostnames and timezone offsets in timestamps narrow it |
| Tier 2, identity | Username in every absolute path (`/Users/realname/…`); the project directory name is encoded into the storage folder name; git author lines from tool output |
| Tier 3, environment | OS, shell, toolchain versions, model and tool versions, installed MCP servers |
| Beyond the tiers | **Credentials** (`.env`, tokens printed by CLIs, connection strings), **third-party personal data** (customer records, logs, emails the agent read), **proprietary code** |

The regulatory angle (A7, retention and erasure): when a person asks a vendor to erase their data, the vendor's copy goes, and the local copy stays. A local transcript holding a client's personal data is a copy the controller holds, inside the controller's own erasure duty. Treat developer machines as in-scope systems in a PIA (`privacy-impact-assessment`).

---

## Inventory

Paths use macOS/Linux notation. On Windows, `~` is `%USERPROFILE%` unless the row says `%APPDATA%`.

| Tool | Location | What is in it | Retention by default | Grade | Checked |
|---|---|---|---|---|---|
| Claude Code | `~/.claude/projects/<encoded-cwd>/<session>.jsonl` (+ `<session>/subagents/`, `tool-results/`) | Full transcript: messages, tool calls and results, system prompt, tool definitions | Swept after `cleanupPeriodDays`, **default 30**, minimum 1 | primary | 2026-12-13 |
| Claude Code | `~/.claude/history.jsonl` | Every prompt typed, with timestamp and project path | **Kept until deleted** (swept only under the HIPAA configuration) | primary | 2026-12-13 |
| Claude Code | `~/.claude/file-history/`, `paste-cache/`, `plans/`, `tasks/`, `debug/`, `uploads/`, `usage-data/` | Pre-edit file snapshots, large pastes, plans, task lists, debug logs, remote attachments | Swept after `cleanupPeriodDays` | primary | 2026-12-13 |
| Claude Code | `~/.claude/projects/<project>/memory/` | Auto memory: notes Claude keeps about you and the project | Not swept; removed only if empty for the whole period | primary | 2026-12-13 |
| Claude Code | `~/.claude/backups/`, `~/.claude.json` | Config copies holding per-project entries and MCP servers | Five newest kept | primary | 2026-12-13 |
| Claude Code | `/tmp/claude-<uid>/` (Linux), `/private/tmp/claude-<uid>/` (macOS), `%TEMP%\claude\` | Session scratchpad and pasted/attached images | With the transcript; OS may clear on restart | primary | 2026-12-13 |
| Claude Code | `*.heapsnapshot` wherever `/heapdump` wrote them | Full conversation plus credentials held in memory | **Never swept or purged** | primary | 2026-12-13 |
| Claude Code | `~/.claude/session-env/`, `~/.claude/todos/`, `~/.claude.json.backup*`, `~/.config/anthropic`, `~/.cache/claude`, `~/.cache/claude-code` | Environment snapshots, to-do lists, account and per-project state, caches | `[UNVERIFIED]` | `[UNVERIFIED]` | 2026-12-23 |
| Claude Desktop | macOS: `~/Library/Application Support/Claude`, `~/Library/Caches/Claude`, `~/Library/Saved Application Support/com.anthropic.claude`; Windows: `%APPDATA%\Claude`, `%LOCALAPPDATA%\AnthropicClaude` | App data and caches | `[UNVERIFIED]` | `[UNVERIFIED]` | 2026-12-23 |
| Codex (CLI, IDE extension, desktop) | `~/.codex/sessions/YYYY/MM/DD/rollout-<ts>-<uuid>.jsonl` (some builds `.jsonl.zst`) | Full session event log: messages, tool calls, approvals, token counts | No automatic cleanup documented | secondary | 2026-12-13 |
| Codex | `~/.codex/history.jsonl` | Prompt history ("if history persistence is enabled") | Not documented | primary | 2026-12-13 |
| Codex | `~/.codex/state_*.sqlite`, `~/.codex/log/` | Thread metadata index; TUI logs | Not documented | secondary | 2026-12-13 |
| Gemini CLI | `~/.gemini/tmp/<project_hash>/chats/` | Prompts, responses, all tool inputs and outputs, token stats, reasoning summaries | **On, 30 days** (`general.sessionRetention`), floor 1 day | primary | 2026-12-13 |
| Gemini CLI | `~/.gemini/tmp/<project_hash>/plans/`, `tasks/`, `outputs/`, `logs/` | Plans, task trackers, tool outputs, activity logs | Deleted with their session | primary | 2026-12-13 |
| Cursor IDE | `~/.cursor/projects/<workspace-slug>/agent-transcripts/` | Agent conversations as JSONL (legacy: `.txt`); `subagents/` | No automatic cleanup | secondary (staff) | 2026-12-13 |
| Cursor IDE | `<UserData>/User/globalStorage/state.vscdb` (+ `.backup`) and `workspaceStorage/<hash>/state.vscdb` | Chat and agent history, checkpoints, conversation index (SQLite, `cursorDiskKV` table) | **No automatic cleanup or compaction**; staff confirm; reports of 40–100 GB files | secondary (staff) | 2026-12-13 |
| Cursor CLI (`cursor-agent`) | `~/.cursor/chats/<workspace-hash>/<chat-uuid>/store.db` | CLI chats, stored separately from the IDE | None | secondary (staff) | 2026-12-13 |
| VS Code + Copilot Chat | `<UserData>/User/workspaceStorage/<hash>/chatSessions/`; `globalStorage/emptyWindowChatSessions/` | Full chat sessions, `.json` or `.jsonl` | None documented; sessions orphan when a workspace hash changes | secondary | 2026-12-13 |
| VS Code + Copilot | Local session index (SQLite; path not documented) **and GitHub cloud if sync is on** | Session history | Synced copies stay on GitHub until deleted | primary, **conflicting**, see notes | 2026-12-13 |
| Copilot CLI | `~/.copilot/session-state/` + a local SQLite session store | Full session record | **Synced to your GitHub account by default** | primary | 2026-12-13 |
| Windsurf (Cascade) / Devin Desktop | `~/.codeium/windsurf/cascade/*.pb` | Cascade conversations, protobuf; users report per-conversation encryption | Users report silent loss past ~20 conversations; files can remain | secondary (vendor troubleshooting doc + user reports) | 2026-12-13 |
| Windsurf | `~/.codeium/windsurf/memories/`, `implicit/`, `global_workflows/`; `~/.codeium/windsurf-next/` for the Next channel | Auto-generated memories about you and the workspace; workflows | Not documented | secondary | 2026-12-13 |
| OpenCode | `~/.local/share/opencode/opencode.db` (or `$XDG_DATA_HOME/opencode/`) | Projects, sessions, messages, parts | **No automatic cleanup** (open feature request) | primary (location) / secondary (contents) | 2026-12-13 |
| OpenCode | `~/.local/share/opencode/snapshot/`, `storage/session_diff/`, `tool-output/`, `log/`, `auth.json` | Git object packs of your projects, full file contents per session, tool output, logs, **API keys** | None | primary / secondary | 2026-12-13 |
| Continue | `~/.continue/sessions/` | Sessions with context items | `[UNVERIFIED]` | `[UNVERIFIED]` | 2026-12-13 |
| Trae | `~/.trae`, `<AppSupport>/Trae` | Chat and agent data | `[UNVERIFIED]` | `[UNVERIFIED]` | 2026-12-13 |
| Factory Droid | `~/.factory/sessions/` | Sessions and settings | `[UNVERIFIED]` | `[UNVERIFIED]` | 2026-12-13 |
| Pi / OMP | `~/.pi/agent/sessions/`, `~/.omp/…` (`OMP_HOME`); OMP `history.db` | Branching sessions with reasoning, tool calls, subagent runs | `[UNVERIFIED]` | `[UNVERIFIED]` | 2026-12-13 |

`<UserData>` is `~/Library/Application Support/<App>` on macOS, `~/.config/<App>` on Linux and `%APPDATA%\<App>` on Windows. `<App>` is `Cursor`, `Code` or `Code - Insiders`.

The `[UNVERIFIED]` rows come only from two tools' path lists: `sybil-solutions/ai-data-extraction` (commit `9176c2d`, 2026-10-07) and, for the two Claude rows, `0xSero/claude-exit` (commit `48e5121`, 2026-12-10). Such lists are wide on purpose, so a path in one is a place to look, not a finding.

---

## Tool notes

### Claude Code

- **The richest residue of any tool here**, and the best documented. Anthropic's page on the `~/.claude` directory lists every path, its contents and its retention.
- `history.jsonl` is **not** swept by default. Purging transcripts while leaving it keeps every prompt you typed, with project paths.
- Desktop and Cowork transcripts are kept **at any age** unless `desktopSessionCleanupPeriodDays` is set (v2.1.248+).
- `cleanupPeriodDays: 0` now fails validation (current docs). Older versions treated `0` differently: an issue reports that it stopped transcripts being written at all. To write nothing, use the environment variable `CLAUDE_CODE_SKIP_PROMPT_HISTORY` instead, or `--no-session-persistence` with `-p`.
- **A repo can shorten your retention everywhere.** An open issue (reported on v2.1.246, Aug 2026, secondary) says a `cleanupPeriodDays` in a project's `.claude/settings.json` drives the machine-wide sweep, so a cloned repo can delete transcripts from every other project. That is a deletion risk, not a leak, but it is the same pattern as ADR-0007: repo-shipped agent config acting outside the repo.
- **Purge:** `claude purge <path> --dry-run`, then `claude purge <path>`. `--all` deletes `history.jsonl` outright. It leaves `shell-snapshots/`, `backups/`, the temp directory and heap snapshots alone, and says so in its plan. Before v2.1.288 the command was `claude project purge`.
- **Leaving altogether:** [claude-exit](https://github.com/0xSero/claude-exit) (MIT) archives the data, checks the archive, then removes the data and the software. The order is right: keep what you need, verify it, then purge. From reading its scripts at `48e5121` (not run), know this before using it:
  - **The purge deletes more than the archive holds.** `purge.sh` removes all of `~/.claude`, but `salvage.sh` copies a fixed list. That list leaves out `plans/`, `tasks/`, `uploads/`, `debug/` and `usage-data/`, and any other folder you added, such as your own `agents/`, `commands/`, `hooks/` or `rules/`. The file count it checks covers only the list, so it still passes. Copy the whole directory instead.
  - **It ends with "No Claude software or data remains", which is too strong.** It does not touch the temp directory, heap snapshots, machine backups or the vendor's copy (see *Residue that outlives deletion*).
  - **`salvage.sh` sets `cleanupPeriodDays` to 9999.** If you then keep using Claude Code, transcripts are no longer swept.
  - **The archive is the whole residue in one file,** secrets included, and is unencrypted unless you pass `-g`. Do Steps 2 and 3 below first.
  - `--dry-run` also needs `--yes` and a backup option, although its README shows it alone.

### Codex

- One store serves the CLI, the IDE extension and the desktop app's Codex mode (secondary). Sessions are filed by date, not by project, so purging one project's history means reading each rollout's first-line `session_meta` for its `cwd`.
- The official docs confirm `CODEX_HOME` (default `~/.codex`) holds `history.jsonl` "if history persistence is enabled". The key names and defaults that control persistence were not found in the vendor's config reference on 2026-12-13. `[VERIFY]` before you write any setting into a guide.
- `auth.json` sits beside the sessions. Never include it in a purge script that globs `~/.codex/*`, and never copy it into a backup you share.

### Gemini CLI

- Retention is on by default: 30 days, with `minRetention` `"1d"` as a floor. Settings live in `~/.gemini/settings.json` under `general.sessionRetention` (`enabled`, `maxAge`, `maxCount`, `minRetention`).
- **Delete:** `gemini --delete-session <index|id>`, or `/resume`, select, then press `x`. Plans, tasks, tool outputs and logs go with the session.
- Saved checkpoints (`/chat save <tag>`) are a separate store. Check them separately.

### Cursor

- **Two stores per machine, plus a third for the CLI.** Staff confirm that IDE chats (agent transcripts + `state.vscdb`) and CLI chats (`~/.cursor/chats`) are separate and do not sync with each other.
- Staff confirm that `state.vscdb` has no automatic cleanup or compaction, and that `state.vscdb.backup` is no longer updated. A stale backup is a full copy of old chats that you cannot see in the UI.
- **Delete:** the command palette entry "Developer: Delete Old Chats" (staff suggestion), or fully quit Cursor, then remove the files. Deleting `state.vscdb` loses **all** local chat history, and that is the point when purging. Back it up first only if you mean to keep it. Never let an agent edit `state.vscdb` while Cursor runs.
- Removing rows with `DELETE FROM cursorDiskKV …` (a method that circulates on the forum) does **not** remove the text from disk until the database is vacuumed. See *Residue that outlives deletion*.

### GitHub Copilot

- **Cloud copies are part of the residue.** Copilot CLI and the GitHub Copilot app sync local sessions to your GitHub account by default (GitHub docs). For VS Code, Microsoft's own pages disagree on 2026-12-13: the *Session history* page gives `chat.sessionSync.enabled` default `false`, while the *Sync Copilot sessions to GitHub* page says VS Code syncs by default. Treat it as **on until you have checked your own settings**. `[VERIFY]`, and the disagreement is recorded as `doubt`.
- Before sync, VS Code filters detected secrets by pattern and known values, and warns that it may miss some.
- **Delete:**
  - Local VS Code sessions: remove the `chatSessions/` folders.
  - Synced VS Code sessions: Command Palette → "Delete Session Sync Data" (`github.copilot.sessionSync.deleteSessions`) → "Delete from local and cloud".
  - Copilot CLI: `/session` commands, or delete `~/.copilot/session-state/`. The CLI offers to delete the synced copy too.
- **Prevent:**
  - Set `chat.sessionSync.enabled: false`.
  - Use `chat.sessionSync.excludeRepositories` for sensitive repos.
  - Business and Enterprise policy: "Store local sessions in the Cloud".

### Windsurf / Devin Desktop

- Devin Desktop has replaced Cascade as the agent. Its docs say it no longer opens old Cascade conversations. Old `.pb` files can therefore remain on disk with **no UI to view or delete them**. This is the purest case of orphaned residue in this table.
- Windsurf's own troubleshooting page tells users to delete `~/.codeium/windsurf/cascade` to fix crashes. That is also the purge.
- Users report that the files are encrypted per conversation. Treat that as **unverified**. Even if it is true, the key sits on the same machine, so it is not erasure (see `subrosa-crypto-erase`, whose precondition is that the key is destroyed).

### OpenCode

- `opencode.db` holds sessions, messages, parts and credentials-adjacent tables. `snapshot/` holds **git object packs of your projects**, which is a full copy of code outside its repo.
- **Delete:** `opencode session delete <id>` (cascades to messages and parts). There is no bulk command. For a bulk delete, script `opencode session list --format json` with `jq`.
- **Share safely:** `opencode export <id> --sanitize` (secondary) redacts transcript and file data before export.
- `auth.json` in the same directory holds API keys and OAuth tokens. The vendor's troubleshooting advice to `rm -rf ~/.local/share/opencode` deletes them too.

---

## Residue that outlives deletion

Deleting the file you can see is rarely the end. Check each of these:

| Where it survives | Why | What to do |
|---|---|---|
| **SQLite free pages and WAL** (`state.vscdb`, `opencode.db`, Codex `state_*.sqlite`, Copilot's index) | `DELETE` marks pages free; the bytes stay until they are overwritten or the file is vacuumed. `-wal` and `-shm` sidecars hold recent writes. | After deleting rows: quit the app, run `sqlite3 <db> 'PRAGMA secure_delete=ON; VACUUM;'`, and check that no `-wal` file is left. Simplest: delete the whole database file. |
| **App-made backups** | `state.vscdb.backup` (Cursor), `~/.claude/backups/`, renamed `*.orphaned-*` and `*.superseded-*` transcripts (Claude Code) | Include them in the purge list by name. |
| **Heap dumps and crash dumps** | Claude Code's `/heapdump` writes the full conversation and in-memory credentials; no sweep touches it. OS crash reporters can capture process memory too. | `find ~ -name '*.heapsnapshot'`; check the OS crash-report folders. |
| **Temp directories** | Scratchpads and pasted images (`/tmp/claude-<uid>/`, `%TEMP%\claude\`) | Delete them; restart clears some. |
| **Cloud copies** | Copilot sync (above); a home folder synced to iCloud Drive, OneDrive or Dropbox carries `~/.claude`, `~/.codex` and similar along with it | Exclude agent directories from sync clients; delete the cloud copies explicitly. |
| **Machine backups** | Time Machine, Windows File History and restic/borg snapshots taken before the purge | Exclude agent directories from future backups. Old snapshots keep the data until they expire. Record that in the PIA, not just in the cleanup notes. |
| **The vendor's copy** | Everything in a transcript was also sent to the model provider | Local purge does nothing here. That copy is reached through the vendor's retention settings or a data-subject request: ADR-0011, the leverage view. |
| **SSD blocks** | Wear levelling means overwriting a file does not overwrite its blocks | Full-disk encryption (FileVault, BitLocker, LUKS) is the only reliable answer. Then erasure is key destruction, the same argument as `subrosa-crypto-erase`. |

---

## Procedure

**Step 1: Inventory (read-only).** List each location above that exists, with its size, file count and newest/oldest modification times. Do not open the content yet.

```bash
for p in ~/.claude/projects ~/.claude/history.jsonl ~/.claude/file-history \
         ~/.codex/sessions ~/.codex/history.jsonl ~/.gemini/tmp \
         ~/.cursor/projects ~/.cursor/chats ~/.copilot/session-state \
         ~/.codeium/windsurf ~/.local/share/opencode ~/.continue/sessions ~/.factory/sessions; do
  [ -e "$p" ] && printf '%-40s %8s  %6s files\n' "$p" "$(du -sh "$p" 2>/dev/null | cut -f1)" \
    "$(find "$p" -type f 2>/dev/null | wc -l | tr -d ' ')"
done
# Editor stores (adjust <UserData> for your OS):
ls -la ~/Library/Application\ Support/{Cursor,Code}/User/globalStorage/state.vscdb* 2>/dev/null
find ~ -name '*.heapsnapshot' 2>/dev/null
```

Open SQLite stores read-only, and never while the app is running:
`sqlite3 'file:/path/to/state.vscdb?mode=ro' '.tables'`

**Step 2: Secret sweep.** Search the residue with the `redact` skill's patterns, or a scanner such as `gitleaks` or `detect-secrets` pointed at the directories. Record **type and file**, never the value.

**Step 3: Rotate before you delete.** A secret found in a transcript has also been sent to the model provider, and possibly synced. Deleting the transcript does not un-leak it. Revoke and reissue first, then purge. This is the step people skip.

**Step 4: Purge.** First copy out anything you want to keep, encrypted, and check that the copy opens: a purge cannot be undone. Then use the vendor command where one exists: `claude purge`, `gemini --delete-session`, `opencode session delete`, Copilot's "Delete Session Sync Data". Otherwise quit the app and delete the files. Then work through *Residue that outlives deletion*.

**Step 5: Verify.** Re-run Step 1 and expect empty or absent paths. Re-run the secret sweep on what remains. Check the cloud side for synced tools.

**Step 6: Prevent.**

| Tool | Setting |
|---|---|
| Claude Code | `cleanupPeriodDays` (e.g. `7`); `desktopSessionCleanupPeriodDays`; `CLAUDE_CODE_SKIP_PROMPT_HISTORY` to write nothing; permission rules that deny reads of `.env` and credential files |
| Gemini CLI | `general.sessionRetention.maxAge` (e.g. `"7d"`), `maxCount` |
| Copilot | `chat.sessionSync.enabled: false`, `chat.sessionSync.excludeRepositories`; organisation policy |
| Codex | History persistence key: `[VERIFY]` against the current config reference |
| Cursor, OpenCode, Windsurf | No retention setting found. Schedule the purge (cron or launchd) and record it as a manual control |
| All | Exclude agent directories from cloud sync and from backups that leave the machine; full-disk encryption |

For an organisation, these settings are the technical measure behind an A7 retention claim. Without them, the claim is `PROCEDURAL` at best.

---

## Proposed tooling: `subrosa.py residue`

Not implemented. A sketch for a later decision (it adds a filesystem-reading surface to the CLI, so it needs an ADR under ADR-0000 rule 2):

- **Read-only, stdlib only (ADR-0001).** It lists locations from a dated data file (`taxonomy/residue.toml`, one entry per row above, with `grade`, `source` and `checked`), so the Currency Protocol sweeps it like any record.
- **It reports metadata, not content:** path, size, file count, oldest and newest mtime, whether a SQLite store has free pages (`PRAGMA freelist_count` on a read-only copy).
- **`--secrets` is opt-in.** It runs the `redact` regex set locally and prints **type, file and line number**, never the match. Fail closed: if a pattern file fails to load, it exits non-zero instead of reporting "clean".
- **It never deletes.** It prints the vendor's purge command for each finding. Deletion stays a human act.
- **Prior art to credit:**
  - the extractors' read-only SQLite URI handling (`?mode=ro`, URI-encoded paths)
  - their refusal to overwrite output
  - Claude Code's own `purge --dry-run` plan format

---

## Sources

| Claim | Source | Grade | Checked |
|---|---|---|---|
| Claude Code paths, contents, retention, purge, plaintext warning | [Anthropic — Explore the .claude directory](https://code.claude.com/docs/en/claude-directory) | primary | 2026-12-13 |
| Claude Code project setting drives machine-wide sweep | [claudeissues.com #90148](https://claudeissues.com/issue/90148-bug-cleanupperioddays-in-a-projects-claude-settings-json-controls-the-machine-wi) | secondary | 2026-12-13 |
| `cleanupPeriodDays: 0` stopped transcript writes (older versions) | [anthropics/claude-code #23710](https://github.com/anthropics/claude-code/issues/23710) | secondary | 2026-12-13 |
| Codex `CODEX_HOME` contents | [OpenAI — Codex advanced configuration](https://learn.chatgpt.com/docs/config-file/config-advanced) | primary | 2026-12-13 |
| Codex rollout layout, state DB, shared store across surfaces | [toolpath-codex paths.rs](https://docs.rs/toolpath-codex/0.4.0/src/toolpath_codex/paths.rs.html); [Daniel Vaughan, Codex session lifecycle](https://codex.danielvaughan.com/2026/04/11/codex-cli-session-lifecycle-resume-fork-rollouts); [llmnesia](https://www.llmnesia.com/blog/where-does-codex-store-session-history) | secondary | 2026-12-13 |
| Gemini CLI storage, contents, retention defaults, deletion | [google-gemini/gemini-cli docs — Session management](https://raw.githubusercontent.com/google-gemini/gemini-cli/main/docs/cli/session-management.md) | primary | 2026-12-13 |
| Cursor stores, no cleanup, backup not updated, delete guidance | Cursor forum staff replies: [CLI vs IDE stores](https://forum.cursor.com/t/cursor-cli-past-chats-not-showing-up/152450/20), [no auto-clean](https://forum.cursor.com/t/had-to-code-a-windows-app-to-deal-with-cursor-chats-temp-files/167293), [backup not updated](https://forum.cursor.com/t/how-can-i-reduce-the-size-of-the-state-vscdb-file-without-deleting-chats/169927), [CLI chat paths](https://forum.cursor.com/t/cursor-agent-create-chat-and-how-to-delete-old-chats/156640) | secondary | 2026-12-13 |
| VS Code session sync settings, secret filtering, deletion | [VS Code — Session history](https://code.visualstudio.com/docs/agents/run/sessions/session-history); conflicting default: [VS Code — Sync Copilot sessions](https://code.visualstudio.com/docs/copilot/chat/session-sync) | primary (conflicting) | 2026-12-13 |
| VS Code `chatSessions/` location | [microsoft/vscode #305818](https://github.com/microsoft/vscode/issues/305818) | secondary | 2026-12-13 |
| Copilot CLI local store, default sync, deletion | [GitHub Docs — About Copilot CLI session data](https://docs.github.com/en/copilot/concepts/agents/copilot-cli/chronicle) | primary | 2026-12-13 |
| Windsurf cascade folder | [Windsurf troubleshooting](https://docs.windsurf.com/troubleshooting/) | primary | 2026-12-13 |
| Cascade legacy in Devin Desktop | [Devin docs — Cascade](https://docs.devin.ai/desktop/cascade.md) | primary | 2026-12-13 |
| Windsurf encrypted `.pb`, ~20-conversation loss | [Windsurf feature request](https://windsurf.canny.io/feature-requests/p/title-remove-20-conversation-limit-or-provide-conversation-export-recovery-api) | secondary (user report) | 2026-12-13 |
| OpenCode data directory and contents | [OpenCode troubleshooting](https://opencode.ai/v1/docs/troubleshooting/) | primary | 2026-12-13 |
| OpenCode no cleanup; snapshot and session_diff contents | [anomalyco/opencode #22110](https://github.com/anomalyco/opencode/issues/22110); [ocgc](https://pypi.org/project/ocgc/) | secondary | 2026-12-13 |
| Continue, Trae, Droid, Pi/OMP paths | [sybil-solutions/ai-data-extraction](https://github.com/sybil-solutions/ai-data-extraction) @ `9176c2d` | `[UNVERIFIED]` | 2026-12-13 |
| Claude Desktop paths; extra Claude Code paths; what claude-exit archives and removes | [0xSero/claude-exit](https://github.com/0xSero/claude-exit) @ `48e5121` | paths `[UNVERIFIED]`; its behaviour read from the scripts, not run | 2026-12-23 |
