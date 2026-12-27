# Edge skills

One coach for real moments: a message, a hard question, bad news, a deal, a meeting.
**You think first. The tool answers second.** The goal is the habit, not the tool.

## Use it

Say **"message check"** and paste a message, or ask **"which checks today?"**

| Part | What it is |
|---|---|
| [`SKILL.md`](plugins/edge-coach/skills/message-check/SKILL.md) | The coach. Works alone as one file |
| [`rules.md`](plugins/edge-coach/skills/message-check/references/rules.md) | The 49 rules, sorted by FACE |
| [`always-on.md`](docs/always-on.md) | A short text that makes an AI offer the check by itself |
| [`cases.md`](tests/cases.md) | Made-up cases to run after each change |

## Install

| Tool | How | Updates |
|---|---|---|
| **Claude** (chat, Cowork) | Plugins > Add marketplace > `OWNER/edge-skills`, then install `edge-coach` | Turn on "Sync automatically" |
| **Claude Code** | `/plugin marketplace add OWNER/edge-skills`, then `/plugin install edge-coach@edge-skills` | Update the marketplace |
| **Microsoft 365 Copilot** | Plugins > Add > Upload `SKILL.md`. Needs Copilot Premium | Upload again |
| **ChatGPT** (Business, Enterprise, Edu) | Plugins > Skills > Add > Upload from your computer | Upload again |
| **ChatGPT** (Free, Plus) | Make a Project, add `SKILL.md` as a file, and write in its instructions: "Follow SKILL.md in every chat." | Replace the file |

`OWNER` is the account that holds this repo. Menus were checked in help pages on 2026-12-27, not tried on a real account.

**On a device that is not yours:** upload the file only. Do not sign in to GitHub there.

## Change it

1. Collect what helped and what did not.
2. Change one thing in `SKILL.md`. Keep it under 8,000 characters.
3. Run the cases in `tests/cases.md`, each in a new chat.
4. Raise `version` in `plugins/edge-coach/.claude-plugin/plugin.json`.

Add only the general lesson, never the story behind it.

## Keep out of this repo

Names, real messages, client details, private logs, passwords.
