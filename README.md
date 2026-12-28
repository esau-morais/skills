# skills

The skills and agents I use with Claude Code and OpenBot, most used first. Most of the skills are other people's work. I picked them, rewrote a few for how I work, pinned the versions and kept their licences. [CREDITS.md](CREDITS.md) lists the source of each one.

## Most used

| Skill | Say | What it does | Recorded uses |
|---|---|---|---|
| [`unslop`](skills/unslop/SKILL.md) | "unslop this" | Removes AI writing patterns from text. | 183 |
| [`prototype`](skills/prototype/SKILL.md) | `/skills:prototype` | Builds several versions of a UI piece and a picker to compare them live. | 2 |
| [`fix-layout-shift`](skills/fix-layout-shift/SKILL.md) | "fix the layout shift" | Loads every page on a slow connection, records what jumps and fixes the cause. | 2 |
| [`ui-research`](skills/ui-research/SKILL.md) | "research how others solve this UI" | Measures how good products handle a UI problem and recommends one approach with exact values. | 2 |
| [`vercel-react-best-practices`](skills/vercel-react-best-practices/SKILL.md) | "check this React code for performance" | Applies Vercel's performance rules for React and Next.js. | 2 |
| [`web-design-guidelines`](skills/web-design-guidelines/SKILL.md) | "review my UI" | Checks UI code against Vercel's Web Interface Guidelines. | 2 |

The counts cover 22 to 25 December 2026, so they are a small sample. They add Claude Code calls, counted from my session logs, to OpenBot loads, reported by my Lead bot. `unslop` is far ahead because my global instructions require it before any prose. 77 of its calls came from subagents.

## Agents

| Agent | Use it when | What it does |
|---|---|---|
| [`lead`](agents/lead.md) | a job has several independent parts | Writes briefs, hands them to other agents and checks the results. |
| [`ui-checker`](agents/ui-checker.md) | a UI change is about to ship | Opens the page in a browser and reports visual faults. Does not edit code. |
| [`research-desk`](agents/research-desk.md) | the answer may have changed recently | Answers from primary sources, with a link and date for each claim. |
| [`reflector`](agents/reflector.md) | you keep repeating a correction | Proposes a test, lint rule or instruction that prevents it. |

These are the four OpenBot bots I use most, in order of use. I wrote new, general versions for this repo, so they are not the prompts my bots run.

## More skills

Each of these has one recorded use or none in that count, which covers only my personal machines.

| Skill | Say | What it does |
|---|---|---|
| [`babysit-pr`](skills/babysit-pr/SKILL.md) | "babysit this PR" | Watches CI and review comments, and fixes the findings that are real. |
| [`file-pr`](skills/file-pr/SKILL.md) | "file a PR" | Opens a short pull request that starts with the problem. |
| [`leaving-pr-comments`](skills/leaving-pr-comments/SKILL.md) | (automatic) | Formats comments an agent posts on GitHub for you. |
| [`code-review`](skills/code-review/SKILL.md) | "review since main" | Reviews a change against the repo's standards and against its issue, with an optional second opinion from another provider's model. |
| [`tdd`](skills/tdd/SKILL.md) | "do this test-first" | Makes the agent name the bug a test catches before it writes the test. |
| [`no-comments`](skills/no-comments/SKILL.md) | "run no-comments" | Deletes needless code comments and fixes the workarounds they excuse. |
| [`reflect`](skills/reflect/SKILL.md) | `/skills:reflect` | Finds corrections you repeated in recent sessions and edits your skills so you stop repeating them. |
| [`react-doctor`](skills/react-doctor/SKILL.md) | "run react doctor" | Scans React code for bugs, performance and accessibility problems, and scores it. |
| [`create-verification-skill`](skills/create-verification-skill/SKILL.md) | `/skills:create-verification-skill` | Writes a skill that starts your app, uses it like a user and saves the evidence. |
| [`automate-me`](skills/automate-me/SKILL.md) | `/skills:automate-me` | Turns your working habits into a skill that agents can follow. |
| [`eli5`](skills/eli5/SKILL.md) | `/skills:eli5 how DNS works` | Explains a topic to a beginner on a page with big pictures and few words. |
| [`untangle-codebase`](skills/untangle-codebase/SKILL.md) | `/skills:untangle-codebase` | Refactors a codebase so that code that changes together sits together. |
| [`break-ui`](skills/break-ui/SKILL.md) | "try to break this UI" | Renders a component with worst-case data and reports what fails. |
| [`improve-ui`](skills/improve-ui/SKILL.md) | "audit this screen" | Finds UI problems and writes plans for another agent to carry out. |
| [`page-load-timing-checks`](skills/page-load-timing-checks/SKILL.md) | "check this page before launch" | Times elements that appear late, from screen recordings. |
| [`review-animations`](skills/review-animations/SKILL.md) | `/skills:review-animations` | Reviews motion code against Emil Kowalski's standards. |
| [`dxe-interface-copy`](skills/dxe-interface-copy/SKILL.md) | "fix the copy in this form" | Rewrites labels, errors and empty states so they say what happens. |
| [`taste-copywriting`](skills/taste-copywriting/SKILL.md) | "write the copy for this landing page" | Writes website and interface copy in plain language, with facts checked against the source. |
| [`agent-browser`](skills/agent-browser/SKILL.md) | "open this site and take a screenshot" | Controls a browser from the command line, to test pages, fill in forms and collect data. |
| [`find-references`](skills/find-references/SKILL.md) | "find references for this" | Collects visual references on a canvas, each linked to its source. |
| [`extract-taste`](skills/extract-taste/SKILL.md) | "extract the taste of this site" | Measures a site, image, video or app and rebuilds its colours, type and key elements in code, for an agent to build from. |
| [`refine-taste`](skills/refine-taste/SKILL.md) | "refine the taste in taste/linear" | Compares an `extract-taste` canvas with its source and saves a closer version. Your comments on the canvas steer the next one. |

## Global instructions

[`AGENTS.md`](AGENTS.md) holds the rules I give every agent in every project. `CLAUDE.md` is a symlink to it, so Claude Code and tools that read `AGENTS.md` get the same text. It requires the `unslop` skill before any prose.

The plugin does not install this file. Copy the rules you want into `~/.claude/CLAUDE.md` for Claude Code or `~/.codex/AGENTS.md` for Codex.

## Install

Claude Code:

```
/plugin marketplace add esau-morais/skills
/plugin install skills@esau-morais
```

For Codex and other tools that read `SKILL.md`, copy the skills you want:

```bash
git clone https://github.com/esau-morais/skills
cp -R skills/skills/unslop ~/.codex/skills/
```

On Windows, clone it to `~\.agents\skills-repo` and run `scripts\link.ps1` to link every skill for Claude Code and tools that read `~/.agents/skills`. Run it again to update.

Copied skills have no `skills:` prefix. A copy replaces any skill you already have with the same name.

## Requirements

- `file-pr` and `babysit-pr` need the [GitHub CLI](https://cli.github.com). They hand over to each other and to `leaving-pr-comments`, so install all three.
- The watcher in `babysit-pr` needs Python 3 on Linux, macOS or WSL. By default it waits for a Greptile or Macroscope review. If you use neither, pass `--until green`.
- `code-review` reads the issue behind a change. If your agent does not know where issues live, the skill points to a setup skill in [mattpocock/skills](https://github.com/mattpocock/skills), which is not included here.
- The second opinion in `code-review` sends your diff to another company. It is off unless you approve a provider for the repo.
- `reflect` edits your local skills without asking first. It reads Claude Code session logs, so it does not work in other tools.
- `react-doctor` needs Node. For a full cleanup it downloads its current instructions from react.doctor and follows them.
- `automate-me` and `create-verification-skill` were written for Cursor and read `docs/harness/claude-code.md` to work in Claude Code. If you copy them by hand, copy that file too. They mention `poteto-mode` and `maintain-verification-skill`, which are in [pstack](https://github.com/cursor/plugins/tree/main/pstack) and not included here.
- `find-references`, `extract-taste` and `refine-taste` need Node 18 or later and Chrome, Chromium, Edge or Brave.
- `refine-taste` uses files from `extract-taste`, so install both. It runs a local server that only your machine can reach.
- `fix-layout-shift` installs `playwright-core` in your project and needs Google Chrome.
- `agent-browser` needs its CLI: `npm i -g agent-browser && agent-browser install`. It tells agents to use it before any built-in browser tool.
- `ui-checker` and `page-load-timing-checks` need a browser tool.

## Make it yours

Fork it and edit the skills. Put personal rules in your `CLAUDE.md` or `AGENTS.md`, so an update does not overwrite them.

After a change, stage it and run the checker:

```bash
python3 scripts/check.py
```

It confirms that the tables match the files, that each copied skill is identical to its pinned source or has its changes described, and that each has a licence. If you edit a copied skill, describe the edit under `changes` in [`sources.json`](sources.json) and in [CREDITS.md](CREDITS.md).

## License

My own files are [MIT](LICENSE). Copied skills keep their authors' licences, listed in [CREDITS.md](CREDITS.md). The layout follows [tstack](https://github.com/t3dotgg/tstack) and [pstack](https://github.com/cursor/plugins/tree/main/pstack).
