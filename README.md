# Edge skills

One coach for real moments: a message, a hard question, bad news, a deal, a meeting, a decision.
It names the bias at work, shows the words that reveal it, and gives the best move.
**You guess first. The tool answers second.** The goal is the habit, not the tool.

## Use it

| You do | It does |
|---|---|
| Type `/ce` and paste a message | Asks your guess, then gives the full answer |
| Type `/ce quick` and paste a message | Gives the message to send first, then why |
| Type `/ce` alone | Shows the menu |
| Say "deeper", or `/ce teach me sunk cost` | Goes deep on one bias: case, moves with exact words, power play and counter, evidence |
| Just work: write an email, decide, prepare | Does the task, and adds a short **Edge** note if a bias is at work |

With the [consulting skills](https://github.com/GauPerrin/consulting-skills) installed, `/ce` leads for a message, a reaction or a personal decision, and they lead for a deliverable or an analysis.

If `/ce` is not found, type `/edge-coach:ce`, or say **"consulting edge"**.

| Part | What it is |
|---|---|
| [`SKILL.md`](plugins/edge-coach/skills/ce/SKILL.md) | The coach. Also works alone |
| [`biases.md`](plugins/edge-coach/skills/ce/references/biases.md) | 49 ideas: the words that show each one, why it works, the check, the evidence |
| [`deep/`](plugins/edge-coach/skills/ce/references/deep) | 8 files, one per theme. Each idea has its steps, a worked case, 9 to 12 moves with exact words, the trick to expect and its counter |
| [`moves.md`](plugins/edge-coach/skills/ce/references/moves.md) | 15 unfair arguments with replies, and ready lines by situation |
| [`always-on.md`](docs/always-on.md) | A short text that makes an AI offer the check by itself |
| [`cases.md`](tests/cases.md) | Made-up cases to run after each change |

## Install

| Tool | How | Updates |
|---|---|---|
| **Claude** (chat, Cowork) | Plugins > Add marketplace > `GauPerrin/edge-skills`, then install `edge-coach` | Turn on "Sync automatically" |
| **Claude Code** | `/plugin marketplace add GauPerrin/edge-skills`, then `/plugin install edge-coach@edge-skills` | Update the marketplace |
| **Microsoft 365 Copilot** | Plugins > Add > Upload `ce-copilot.zip`. Needs Copilot Premium | Upload again |
| **ChatGPT** (Business, Enterprise, Edu) | Plugins > Skills > Add > Upload `ce.zip` | Upload again |
| **ChatGPT** (Free, Plus) | Make a Project, add `SKILL.md`, `biases.md`, `moves.md` and as many `deep/` files as your plan allows, and write in its instructions: "Follow SKILL.md in every chat." | Replace the file |

To make the two zip files, run `python tools/build_zips.py`. They land in `dist/`.

Menus were checked in help pages on 2026-12-27, not tried on a real account.

**On a device that is not yours:** do not sign in to GitHub there. In Claude, add the marketplace by its name.
**Copilot without a file:** open `SKILL.md` in the browser, copy the text, then Plugins > Add > New skill, and paste it. A pasted skill has no depth files: for those, copy the section you need from [`deep/`](plugins/edge-coach/skills/ce/references/deep) into the chat.

## Change it

1. Collect what helped and what did not.
2. Change one thing in `SKILL.md`. Keep it under 10,000 characters.
3. Run the cases in `tests/cases.md`, each in a new chat.
4. Raise `version` in `plugins/edge-coach/.claude-plugin/plugin.json`.

Add only the general lesson, never the story behind it.

## Keep out of this repo

Names, real messages, client details, private logs, passwords.
