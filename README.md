# skills

The skills and agents I use with Claude Code and OpenBot, most used first. Most of the skills are other people's work. I picked them, pinned the versions and kept their licences. [CREDITS.md](CREDITS.md) lists the source of each one.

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

Each of these has one recorded use or none.

| Skill | Say | What it does |
|---|---|---|
| [`babysit-pr`](skills/babysit-pr/SKILL.md) | "babysit this PR" | Watches CI and review comments, and fixes the findings that are real. |
| [`file-pr`](skills/file-pr/SKILL.md) | "file a PR" | Opens a short pull request that starts with the problem. |
| [`leaving-pr-comments`](skills/leaving-pr-comments/SKILL.md) | (automatic) | Formats comments an agent posts on GitHub for you. |
| [`code-review`](skills/code-review/SKILL.md) | "review since main" | Reviews a change against the repo's standards and against its issue. |
| [`tdd`](skills/tdd/SKILL.md) | "do this test-first" | Works red, then green, with rules for which tests are worth keeping. |
| [`untangle-codebase`](skills/untangle-codebase/SKILL.md) | `/skills:untangle-codebase` | Refactors a codebase so that code that changes together sits together. |
| [`break-ui`](skills/break-ui/SKILL.md) | "try to break this UI" | Renders a component with worst-case data and reports what fails. |
| [`improve-ui`](skills/improve-ui/SKILL.md) | "audit this screen" | Finds UI problems and writes plans for another agent to carry out. |
| [`page-load-timing-checks`](skills/page-load-timing-checks/SKILL.md) | "check this page before launch" | Times elements that appear late, from screen recordings. |
| [`review-animations`](skills/review-animations/SKILL.md) | `/skills:review-animations` | Reviews motion code against Emil Kowalski's standards. |
| [`dxe-interface-copy`](skills/dxe-interface-copy/SKILL.md) | "fix the copy in this form" | Rewrites labels, errors and empty states so they say what happens. |
| [`find-references`](skills/find-references/SKILL.md) | "find references for this" | Collects visual references on a canvas, each linked to its source. |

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

Copied skills have no `skills:` prefix. A copy replaces any skill you already have with the same name.

## Requirements

- `file-pr` and `babysit-pr` need the [GitHub CLI](https://cli.github.com). They hand over to each other and to `leaving-pr-comments`, so install all three.
- The watcher in `babysit-pr` needs Python 3 on Linux, macOS or WSL. By default it waits for a Greptile or Macroscope review. If you use neither, pass `--until green`.
- `code-review` reads the issue behind a change. If your agent does not know where issues live, the skill points to a setup skill in [mattpocock/skills](https://github.com/mattpocock/skills), which is not included here.
- `find-references` needs Node 18 or later and Chrome, Chromium, Edge or Brave.
- `fix-layout-shift` installs `playwright-core` in your project and needs Google Chrome.
- `ui-checker` and `page-load-timing-checks` need a browser tool.

## Not included

I also keep `no-comments`, a skill that deletes needless code comments with an agent called `comment-sicko`. It calls several other pstack skills, so install all of [pstack](https://github.com/cursor/plugins/tree/main/pstack) to use it.

## Make it yours

Fork it and edit the skills. Put personal rules in your `CLAUDE.md` or `AGENTS.md`, so an update does not overwrite them.

After a change, stage it and run the checker:

```bash
python3 scripts/check.py
```

It confirms that the tables match the files, that each copied skill is identical to its pinned source, and that each has a licence. If you edit a copied skill, describe the edit under `changes` in [`sources.json`](sources.json) and in [CREDITS.md](CREDITS.md).

## License

My own files are [MIT](LICENSE). Copied skills keep their authors' licences, listed in [CREDITS.md](CREDITS.md). The layout follows [tstack](https://github.com/t3dotgg/tstack) and [pstack](https://github.com/cursor/plugins/tree/main/pstack).
