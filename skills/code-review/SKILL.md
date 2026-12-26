---
name: code-review
description: "Review the changes since a fixed point (commit, branch, tag, or merge-base) along two axes: Standards (does the code follow this repo's documented coding standards?) and Spec (does the code match what the originating issue/spec asked for?). Runs both reviews in parallel sub-agents, with an optional second opinion from another provider's model, and reports them side by side. Use when the user wants to review a branch, a PR, work-in-progress changes, or asks to \"review since X\"."
---

Review the diff between `HEAD` and a fixed point the user supplies, on two axes:

- **Standards**: does the code follow this repo's documented coding standards?
- **Spec**: does the code do what the originating issue or spec asked for?

Both axes run as **parallel sub-agents**, so neither sees the other's context. This skill then collects their findings.

You should already know where this project's issues live. If `docs/agents/issue-tracker.md` is missing, tell the user to run `/setup-matt-pocock-skills`.

## Process

### 1. Pin the fixed point

The fixed point is whatever the user named: a commit SHA, branch name, tag, `main`, `HEAD~5` and so on. If they didn't name one, ask for it.

Use one diff command throughout: `git diff <fixed-point>...HEAD`. The three dots compare against the merge-base. List the commits with `git log <fixed-point>..HEAD --oneline`.

Before going further, confirm that the fixed point resolves (`git rev-parse <fixed-point>`) and that the diff is not empty. A bad ref should fail here, not inside two sub-agents.

### 2. Identify the spec source

Look for the originating spec, in this order:

1. Issue references in the commit messages (`#123`, `Closes #45`, GitLab `!67`, etc.), fetched as described in `docs/agents/issue-tracker.md`.
2. A path the user passed as an argument.
3. A spec file under `docs/`, `specs/`, or `.scratch/` that matches the branch name or feature.
4. If you find nothing, ask the user where the spec is. If there isn't one, skip the **Spec** sub-agent and report "no spec available".

### 3. Identify the standards sources

Use anything in the repo that documents how to write its code, such as `CODING_STANDARDS.md` or `CONTRIBUTING.md`.

The Standards axis also carries the **smell baseline** below, a fixed set of Fowler code smells (_Refactoring_, ch.3). It applies even when a repo documents nothing. Two rules limit it:

- **The repo overrides.** A documented repo standard always wins. Where it endorses something the baseline would flag, don't report the smell.
- **Always a judgement call.** Report each smell as a possibility ("possible Feature Envy"), never as a hard violation. Skip anything tooling already enforces.

Match each smell against the diff:

- **Mysterious Name.** The name of a function, variable or type doesn't say what it does or holds. Rename it. If no honest name comes, the design is unclear.
- **Duplicated Code.** The same logic appears in more than one hunk or file in the change. Extract it and call it from both.
- **Feature Envy.** A method uses another object's data more than its own. Move the method to that data.
- **Data Clumps.** The same few fields or parameters keep travelling together. Bundle them into one type and pass that.
- **Primitive Obsession.** A primitive or string stands in for a domain concept. Give the concept its own small type.
- **Repeated Switches.** The same `switch` or `if` cascade on the same type recurs across the change. Replace it with polymorphism, or one map both sites share.
- **Shotgun Surgery.** One logical change forces scattered edits across many files in the diff. Gather what changes together into one module.
- **Divergent Change.** One file or module is edited for several unrelated reasons. Split it so each module changes for one reason.
- **Speculative Generality.** The change adds abstraction, parameters or hooks the spec doesn't need. Delete them and inline the code until a real need appears.
- **Message Chains.** The caller depends on long `a.b().c().d()` navigation. Hide it behind one method on the first object.
- **Middle Man.** A class or function mostly passes calls on. Remove it and call the real target.
- **Refused Bequest.** A subclass or implementer ignores or overrides most of what it inherits. Drop the inheritance and use composition.

### 4. Spawn both sub-agents in parallel

Spawn each one with the `Agent` tool, `model: "sonnet"` and `effort: "medium"`. Without those settings the agents inherit this thread's model, which may cost more. Use a larger model only when the user asks for it. When the diff is under about 300 changed lines in fewer than 10 files, skip the agents and run both axes inline. Keep the two reports separate.

**Standards sub-agent prompt** should include:

- The full diff command and commit list.
- The list of standards files from step 3, **plus the smell baseline from step 3** pasted in full, because the sub-agent has no other access to it.
- The brief: "Report, per file or hunk, (a) every place the diff violates a documented standard, citing the file and the rule, and (b) any baseline smell you spot, naming it and quoting the hunk. Separate hard violations from judgement calls. A documented-standard breach can be hard. A baseline smell is always a judgement call, and a documented repo standard overrides the baseline. Skip anything tooling enforces. Under 400 words."

**Spec sub-agent prompt** should include:

- The diff command and commit list.
- The path or fetched contents of the spec.
- The brief: "Report (a) requirements the spec asked for that are missing or partial, (b) behaviour in the diff that wasn't asked for (scope creep), and (c) requirements that look implemented but where the implementation looks wrong. Quote the spec line for each finding. Under 400 words."

If the spec is missing, skip the Spec sub-agent and note this in the final report.

#### Second opinion

If you can start an agent on a model from another provider, add one reviewer from there. Start it at the same time as the two axes, or the inline review. If none is available or it fails, say so in the report and go on without it.

This sends code to another company. Do it only when the user has approved that provider for this repo.

- Build its diff without env files: `git diff <fixed-point>...HEAD -- . ':!*.env' ':!*.env.*'`. Check the result for secrets, keys, tokens and personal data, and mask what you find. If you can't, skip this reviewer and say so.
- Paste the standards files and smell baseline from step 3, and the spec's text.

Use this brief:

```
Review only. Don't edit, commit, comment on PRs or start subagents.
Work only from the text in this brief. Don't open any files.
Spec: <text or "none">. Standards: <pasted>. Diff: <pasted>.
Report findings on two separate axes. Skip style that tooling enforces.
S<n> [hard|judgement] <file>:<line> <standard or smell> <claim>
P<n> [missing|scope|wrong] <file>:<line> <quoted spec line> <claim>
Under 300 words.
```

When it replies, compare its findings with the matching axis. Check every finding that only one side raised against the code yourself. Drop one that the code disproves, and add a line saying why. Don't run a second round.

### 5. Aggregate

Present the two reports under `## Standards` and `## Spec` headings, verbatim or lightly cleaned. If you ran a second opinion, file its findings under the axis they belong to and mark every finding `both`, `main` or `second`. Do **not** merge or rerank findings across the axes, because they are deliberately separate (see _Why two axes_).

End with a one-line summary that gives the total findings per axis and the worst issue _within each axis_, if any. Don't pick a single winner across axes.

## Why two axes

A change can pass one axis and fail the other:

- Code that follows every standard but implements the wrong thing passes Standards and fails Spec.
- Code that does what the issue asked but breaks the project's conventions passes Spec and fails Standards.

Reporting them separately stops one axis from hiding the other.
