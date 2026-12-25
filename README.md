<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/banner-en-dark.png">
  <img src="docs/banner-en-light.png" alt="YapMode. Claude answers like a pro. And every now and then, it cracks." width="100%">
</picture>

<br><br>

**English** &nbsp;|&nbsp; [Français](README.fr.md)

![Status: beta](https://img.shields.io/badge/status-beta-d1531f)
[![Claude Code](https://img.shields.io/badge/Claude_Code-skill-1d1d20)](https://code.claude.com/docs/en/skills)
[![Python 3](https://img.shields.io/badge/Python-3-1d1d20)](https://www.python.org/)
[![Dependencies: none](https://img.shields.io/badge/dependencies-none-1d1d20)](#installation)
[![MIT license](https://img.shields.io/badge/license-MIT-ffe3a0)](LICENSE)

**[Examples](#what-it-sounds-like)** &nbsp;|&nbsp; **[Installation](#installation)** &nbsp;|&nbsp; **[Settings](#settings)** &nbsp;|&nbsp; **[How it works](#how-it-works)** &nbsp;|&nbsp; **[Questions](#questions)**

</div>

YapMode is a skill for [Claude Code](https://code.claude.com/docs). It lets Claude blurt out **one** absurd line when the bug, or the win, deserves it, then hand over the fix as if nothing happened. When things are serious, it stays quiet.

## What it sounds like

Real answers from test runs. None of them are written in the skill. The centered div was answered in English; the others are translated from French.

| Situation | Claude blurts out |
|:--|:--|
| A homemade compressor pulls 10% ahead of its rival | "But let them come, let them bring their files, we'll hand them back smaller!" |
| A home page goes from 48 to 100 on Lighthouse, the competitor is at 71 | "Twenty-nine points ahead, and we started 23 behind, but please, let them take their time, we're good here!" |
| One hour spent centering a div | "An hour, for one div, okay, nobody tell the div it's winning." |
| `0.1 + 0.2` is not `0.3` | "That little 4 at the very end, nobody asked it for anything." |
| Picking a database for 15 people | "Setting up PostgreSQL would be frankly patapouf." |
| A Node process has been running since Tuesday | "Since Tuesday?! But we were young on Tuesday." |
| The 9 am reminder goes out at 8 | "I put Paris. Nobody said anything about Paris, and I put Paris." |
| 60,000 lines of PHP to rewrite in Rust by Friday | "Friday. But Friday of what year, did he say?" |

And for an AWS key pushed to a public repo:

> Treat the key as compromised: bots scan GitHub around the clock.

No joke. Straight to the steps.

## Installation

Requirements: [Claude Code](https://code.claude.com/docs/en/setup), Git, and Python 3 for the settings page.

**1. Copy both skills**

macOS, Linux or Git Bash:

```bash
git clone https://github.com/KilianBarbier/yapmode.git
mkdir -p ~/.claude/skills
cp -r yapmode/yapmode yapmode/set-boundaries ~/.claude/skills/
```

<details>
<summary>Windows (PowerShell)</summary>

```powershell
git clone https://github.com/KilianBarbier/yapmode.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse -Force yapmode\yapmode, yapmode\set-boundaries "$HOME\.claude\skills\"
```

</details>

**2. Turn YapMode on everywhere**

Add these lines to `~/.claude/CLAUDE.md`:

```markdown
# YapMode
- At the start of every conversation, before the first reply, load the `yapmode` skill (Skill tool) and apply it to chat replies and end-of-task recaps. Settings: `/set-boundaries`.
```

To invite it only now and then, skip this step and type `/yapmode`.

**3. Open a new conversation** and show it the worst bug of the day.

## Settings

Type `/set-boundaries`. A page opens in the browser, with a preview that changes on every click. The page is in French for now; Claude still jokes in the language of the conversation.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/reglages-dark.png">
  <img src="docs/reglages-light.png" alt="Dose and style settings, in French: frequency, behavior when things are serious, five tone levels and who can be teased" width="100%">
</picture>

- **Dose:** from "Jamais" (never) to "Très souvent" (very often).
- **Style:** familiarity, absurdity, sarcasm, dark humor, swearing.
- **Target:** only the code, or also the person who wrote it.
- **Favorite topics:** subjects it can draw from a little more often.
- **Off limits:** 18 themes to ban in one click, plus a free list of words.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/bannir-dark.png">
  <img src="docs/bannir-light.png" alt="Banned themes and words, in French: politics, religion and mother-in-law are crossed out in red" width="100%">
</picture>

It also works by just asking in the conversation:

| Message | Effect |
|:--|:--|
| "Ban politics" | Saved to the settings |
| "Stop the jokes" | Silence until the end of the conversation |
| "Let loose" | Freer until the end of the conversation |

<details>
<summary><b>Every option in <code>~/.claude/yapmode.json</code></b></summary>

<br>

The key names are in French and must stay as they are.

| Key | Default | Values | Effect |
|:--|:--|:--|:--|
| `frequency` | `15` | 0 to 20 | 0: never. 10: about one reply in three. 15: about one in two. 20: about two in three. |
| `levels.familiarite` | `75` | 0 to 100 | Familiarity: how much it sounds like speech |
| `levels.absurde` | `75` | 0 to 100 | Absurdity: how far it goes off the rails |
| `levels.sarcasme` | `30` | 0 to 100 | Sarcasm |
| `levels.humour_noir` | `20` | 0 to 100 | Dark humor: doom and tragic endings |
| `levels.grossierete` | `0` | 0 to 100 | Swearing |
| `target` | `"code"` | `"code"`, `"user"` | With `"user"`, the user can be teased too |
| `banned_fields` | `[]` | list | Themes that are never joked about |
| `banned_words` | `[]` | list | Words and subjects that are never joked about |
| `favorite_topics` | `[]` | list | Favorite topics, one image in three at most |
| `critical_guard` | `true` | `true`, `false` | Cuts the humor on serious subjects |

Without this file, the defaults apply. To go back to them, delete it.

</details>

## How it works

```mermaid
flowchart LR
    A[Message] --> B{Is it serious?}
    B -- yes --> S[Sober answer]
    B -- no --> C{A specific detail<br/>worth reacting to?}
    C -- no --> S
    C -- yes --> D{Banned or<br/>already done?}
    D -- yes --> S
    D -- no --> T[One line,<br/>then the fix]
```

- **One line per reply, at most.** Often zero.
- **Nothing in the delivered work.** Not in code, commands, commits or files.
- **The mood follows the situation.** Panic when it breaks, bragging when it wins, if the win was actually measured.
- **No stock of jokes.** The skill describes a way of reacting. The joke comes from the bug at hand.
- **Never the same image twice** in a conversation.
- **The language of the conversation**, without trying to sound young.

```text
yapmode/
├── yapmode/SKILL.md          the tone: dose, mechanics, safeguards (in French)
├── set-boundaries/
│   ├── SKILL.md              the /set-boundaries command
│   ├── server.py             the local server, no dependencies
│   └── page.html             the settings page
└── docs/                     the images in this README
```

## Questions

<details>
<summary><b>Do the settings get sent anywhere?</b></summary>
<br>

The page saves them to a local file. Its small server can only be reached from the computer it runs on, and stops after saving, after closing without saving, or after 30 minutes. Claude then reads that file to adapt its replies, like any other file it is given.
</details>

<details>
<summary><b>Does it really stick to the dose?</b></summary>
<br>

It aims for it, it doesn't measure it. This is an instruction given to a model, not a counter. Some jokes will flop.
</details>

<details>
<summary><b>Does a banned word also disappear from serious answers?</b></summary>
<br>

No. It is off limits for jokes, that's all. If the technical answer needs it, it stays.
</details>

<details>
<summary><b>Can the tone be changed?</b></summary>
<br>

Yes, in `yapmode/SKILL.md`, under "Humeur" and "Écrire la touche". Two traps:

- **Don't illustrate a rule with a joke**, or Claude will repeat it everywhere. Tried it, regretted it.
- **Keep the same defaults** in `yapmode/SKILL.md` and `set-boundaries/server.py`.
</details>

<details>
<summary><b>How to uninstall it?</b></summary>
<br>

Delete `yapmode` and `set-boundaries` from `~/.claude/skills/`, the `~/.claude/yapmode.json` file if it exists, and the YapMode section of `CLAUDE.md`. Claude goes back to being serious. Shame.
</details>

## License

[MIT](LICENSE). Free to reuse.
