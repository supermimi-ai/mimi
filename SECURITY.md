# Reporting security concerns

If you suspect a security or privacy problem in Mimi, the Super Mimi A
planner or its verifier, email **meow@supermimi.ai**. Public issues
are visible to anyone. Keep sensitive details out of them.

Include the component and version, operating system, relevant options,
what you expected, what happened and the potential impact. Describe the
steps in plain text using made-up names and paths. Do not send credentials,
private code, customer data, raw reports, logs or suspicious packages.

For a suspected problem in a third-party package, use its maintainer's or
registry's reporting channel. For ordinary scanner mistakes, a public issue
with a harmless, synthetic example is enough.

## What stays local and what can leave

Mimi scans locally by default. Optional cloud AI triage can send file excerpts to the provider you choose.

- `--ai-triage none` is the default. `--ai-triage prompts` prepares prompts
  locally. Review them before sharing. They can include decoded text.
- `--ai-triage openai` and `--ai-triage gemini` can send the target name,
  findings, call paths, filenames and excerpts for an `ALERT` or `ABSTAIN`.
  Excerpts can come from files unrelated to the finding. Enable cloud
  triage only if you have permission to share that material.
- Without a target, `scan` checks default local skill directories.
  `--git-history` can read earlier commit messages and file contents.
- The [HTML planner](tools/super_mimi_a/QUICKSTART.md) processes reports
  locally. Use single-target `guard` JSON reports without history or AI
  triage. Keep reports, plans and policies private. Reports can contain
  paths and source text. Check who can read CI logs and saved artifacts.

## Interpreting a result

For a CI gate, use `guard`. It exits 3 on `ABSTAIN`, while `scan` can
exit 0. An abstention is inconclusive and needs review. `CLEAN` applies
only to the evaluated scope. Verifying a plan checks the plan's calculations
and coverage. It cannot establish that a package is safe or a review occurred.
