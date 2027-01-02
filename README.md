# Mimi by Super Mimi

Inspect an unpacked Python package or AI agent skill **before you install it**.
Mimi reads the files without running their code. Here it flags a harmless
`exec('pass')` on line 2 of a synthetic `setup.py`.

```text
Mimi v1.1.2-rc8 [License: Mimi-NC-1.0]
   Verdict: ALERT | Units: 1 | Files: 1 | CLEAN: 0 | ALERT: 1 | ABSTAIN: 0 | ERROR: 0
   Engine : 7.03 ms | Monoid: 40 B O(1) | AI triage: none
  [ALERT  ] demo (1 files) digest=8b188b8a765663b3 gate=(0, 3)
            coverage: complete within supported text scope
            domains : pypi_package=evaluated, agent_skill=not_present, ci_workflow=not_present, npm_package=not_present, git_history=not_evaluated
            - setup_install_exec:setup.py:L2
```

**Python 3.10+ · 1 public stdlib file · 0 dependencies · 100% local privacy & air-gap offline (`0` sockets)**

- **Website & Live X-Ray Demo:** [https://supermimi.ai/](https://supermimi.ai/)
- **2,928-Package Benchmark vs. Datadog GuardDog:** [Forensic report, 19s capture & SHA-256 ledgers](https://supermimi.ai/blog/mimi-vs-guarddog/) (`99.56%` PyPI malware held / **11** misses; **`6.0%`** hard-alert benign FPR vs. GuardDog's **`66.5%`** default / **`14.0%`** threat-only; **`141 : 2`** hard-alert edge)
- **Licensing:** **Always `$0`** for public OSI-licensed open-source repository CI, personal projects, academic research, and 30-day private trials ([`COMMERCIAL_LICENSING.md`](COMMERCIAL_LICENSING.md)) · **`$128` Solo / `$512` Team** one-time perpetual offline license for private commercial CI ([Pricing](https://supermimi.ai/pricing/)) · [Security & data handling](SECURITY.md)

Mimi scans locally by default (`--ai-triage none`). Your code and secrets never leave your machine unless you explicitly opt into a cloud AI triage provider.

## Try the guard

Start next to `mimi.py` in the extracted ZIP or a checkout of
[supermimi-ai/mimi](https://github.com/supermimi-ai/mimi).
[Verify your download](#verify-your-download) if you want to check the file first.

These commands write the two-line example to a new temporary folder and
ask Mimi to read it. Only the scanner runs.

**Windows PowerShell**

```powershell
$tmp = Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString())
$demo = New-Item -ItemType Directory -Path (Join-Path $tmp 'demo')
[IO.File]::WriteAllText((Join-Path $demo.FullName 'setup.py'), "# Synthetic installation script`nexec('pass')`n")
py -3 -I mimi.py guard $demo.FullName
$LASTEXITCODE
```

**macOS or Linux**

```sh
tmp=$(mktemp -d) &&
mkdir "$tmp/demo" &&
printf '%s\n' '# Synthetic installation script' "exec('pass')" > "$tmp/demo/setup.py" &&
python3 -I mimi.py guard "$tmp/demo"
echo "$?"
```

Expect **`ALERT` and exit 2**. Look for `setup_install_exec:setup.py:L2`.
The timing and per-run `digest` will vary. For a **`CLEAN` result and
exit 0**, replace the directory argument
with `tools/super_mimi_a/verify.py`, a file included in this project.

## What it looks for

- **Install scripts.** Network calls and dynamic code execution in `setup.py` and build hooks.
- **Agent instructions.** Attempts to override an assistant's rules in `SKILL.md` or `CLAUDE.md`, and hooks in `.claude/settings.json`.
- **Hidden text.** Invisible Unicode tags, zero-width character sequences and bytes hidden in emoji variation selectors.
- **Encoded content.** Mimi peels back layers of Base64, zlib and hex to inspect the content inside.
- **Data flows.** Secrets passed to network calls, download-and-execute chains and input piped into a shell.

## Verify local-only behavior

- **Plain-text, standard library only.** Open `mimi.py` in a text editor.
  The scanner is one readable Python file with no third-party packages
  or bundled binaries.
- **Zero execution of inspected files.** Mimi reads `setup.py`,
  `.claude/settings.json`, `CLAUDE.md` and `SKILL.md` as data. It never
  imports or executes them during inspection.
- **Offline by default.** With `--ai-triage none` (the default), local
  scans make no network calls. Try the sample in an air-gapped runner.
  On Linux with permission to create network namespaces, run
  `unshare -n -- python3 -I mimi.py guard tools/super_mimi_a/verify.py --ai-triage none`
  and check for `CLEAN` and exit 0.
- **Browser-enforced connection limits.** Inspect the CSP meta tag in
  `Super-Mimi-A.html` and the site's `Content-Security-Policy` response
  header. Both set `default-src 'none'` and `connect-src 'none'`.
  These directives block browser APIs such as fetch and WebSocket.
  The website loads its own images, scripts and video. Following a link
  to GitHub opens a separate site.

## What should fail a build?

Use **`guard`** for a strict check of an unpacked target. Use **`scan`**
for a source inventory. It normally reads a narrower set of files and
can select stricter coverage for skills. The same directory can produce
different results under these two commands.

| Result | Meaning | `guard` | `scan --fail-on-alert` |
| --- | --- | ---: | ---: |
| `CLEAN` | No match or coverage gap in the evaluated scope | 0 | 0 |
| `ALERT` | A rule matched. Check the file and reason. | 2 | 1 |
| `ABSTAIN` | Some content or behavior could not be assessed. Review it. | 3 | 0 |
| `ERROR` | The check could not finish, for example after a timeout. | 4 | 4 |

These are single-target results. Plain `scan` also exits 0 on an alert.
**Use `guard` to stop a build when Mimi needs a person to review a file.**

### Save a report

Choose a format explicitly. `-o` sets the destination only. For JSON use
`--format json -o report.json` to write UTF-8 directly, including in
Windows PowerShell 5. Keep reports outside the directory you inspect.

```sh
python3 -I mimi.py guard tools/super_mimi_a/verify.py --format json -o report.json
```

Use `py -3` in place of `python3` on Windows. For a local SARIF 2.1.0 file
use `--format sarif -o report.sarif`. The JSON and SARIF identifiers retain
the original bilingual name for compatibility.

## 2,928-package offline census vs. Datadog GuardDog (`v1.2.0-dev.1` preview)

Using preview build **`v1.2.0-dev.1`** (which adds direct read-only in-memory `.whl`, `.tar.gz`, and `.zip` archive scanning on top of the exact same 11-definition algebraic core AST fingerprint `411d9aa52465fd7e...`), we evaluated **all 2,728 eligible PyPI and AI-skill containers (`<= 32 MiB`, zero overlap with the retired `rc6` set below) in `DataDog/malicious-software-packages-dataset`** plus **200 SHA-256-locked popular benign PyPI archives** offline against **Datadog GuardDog `v3.2.0`**:

| Corpus / Metric | Super Mimi `v1.2.0-dev.1` (`guard`) | GuardDog `v3.2.0` (Default) | GuardDog `v3.2.0` (Threat-Only) |
| --- | ---: | ---: | ---: |
| **Scanner footprint** | **1 stdlib `.py` file (481 KB, 0 deps)** | 36 packages (167 MB venv) | 36 packages (167 MB venv) |
| **Popular benign PyPI archives (`n = 200`)** | **6.0% FP ALERT (12/200)** · 108 CLEAN · 80 ABSTAIN | 66.5% FP (133/200) · 1 ERROR | 14.0% FP (28/200) · 1 ERROR |
| **Datadog PyPI `malicious_intent` (`n = 2,498`)** | **99.56% Held (2,487/2,498)** · **11 CLEAN misses** | 93.80% ALERT · 155 CLEAN misses | 83.03% ALERT · 424 CLEAN misses |
| **Datadog PyPI `compromised_lib` (`n = 26`)** | **100.0% Held (26/26)** · 0 misses | 100.0% ALERT (26/26) | 100.0% ALERT (26/26) |
| **Datadog `ai-skills/malicious_intent` (`n = 204`)** | **41.67% Held (85/204)** · 14 ALERT + 71 ABSTAIN | 22.06% ALERT · 159 misses | 13.73% ALERT · 176 misses |

All 12 benign false positives, all 11 PyPI misses, both operating regimes (strict non-zero gate vs. hard-alert-only `82.31% @ 6.0% FPR` with a `141 : 2` hard-alert cross-win), and the standalone `v1.2.0-dev.1` artifact (`SHA-256: 460f4a783aa50449287ea9969373b319f247ea61c8863d619388454df4e4c8e7`) are published at **[https://supermimi.ai/blog/mimi-vs-guarddog/](https://supermimi.ai/blog/mimi-vs-guarddog/)**.

## Earlier blind evaluation on 500 PyPI packages (`v1.1.2-rc6`)

We froze **v1.1.2-rc6**, [recorded our expectations](evidence/PREREG_E.md)
before downloading samples and ran one blind evaluation in `guard` mode.

| Set | n | ALERT | ABSTAIN | ERROR | CLEAN |
| --- | ---: | ---: | ---: | ---: | ---: |
| Malicious PyPI packages already listed in a public registry | 300 | 254 (84.7%) | 36 (12.0%) | 0 | 10 (3.3%) |
| Popular benign PyPI packages | 200 | 13 (6.5%) | 79 (39.5%) | 0 | 108 (54.0%) |

Among the 79 benign packages that received `ABSTAIN`, the most common
[recorded reasons](evidence/blind_benign.json) were unsupported content
(43), ambiguous dynamic dispatch (24) and unresolved dynamic execution
(18), with some packages reporting more than one reason.

The [ledger](LEDGER.md) names all 13 false positives. Ten known malicious
packages returned `CLEAN`. The [raw results and independent recount](evidence/)
are available for inspection. Both sets are now spent. Any rule change
requires a fresh sample.

## Review two reports with Super Mimi A

When two versions both return `ABSTAIN`, which files still need review?
Open [Super-Mimi-A.html](tools/super_mimi_a/Super-Mimi-A.html) from the
extracted folder in a desktop browser. The built-in example lets you
group related findings, keep selected files under individual review
and compare plans offline. Use the same scanner version for both reports.
The planner accepts rc7 and rc8 reports.

[Try the example and verify a plan](tools/super_mimi_a/QUICKSTART.md) ·
[Compare your own reports](tools/super_mimi_a/QUICKSTART.md#use-your-reports)

## Scope and limits

- **Input.** `mimi.py` on `main` (`v1.1.2-rc8`) inspects files and unpacked directories. Preview build `v1.2.0-dev.1` ([download & verify](https://supermimi.ai/#start)) adds direct read-only in-memory `.whl`, `.tar.gz`, and `.zip` archive inspection with zero disk extraction.
- **Verdicts.** `CLEAN` covers only the checks performed. An `ALERT` identifies a pattern. Review the context to judge intent. `ABSTAIN` leaves a question open for review.
- **Measurements.** The table covers rc6 on Python packages. An rc7 regression check reproduced all 200 benign verdicts and reason categories. We did not rerun the 300 malicious packages on rc7. There is no new blind result for rc8. Agent skills, CI workflows and Git history have regression fixtures only.
- **Timing.** `Engine` measures analysis time, excluding Python startup. It varies by run.
- **Plans.** The verifier checks a review plan against its policy. It cannot certify that anyone reviewed the files. The example uses hypothetical costs.

## Use it in CI

```yaml
# .github/workflows/mimi.yml: vendor mimi.py (one file) and check its sha256.
# -I: files that sit next to mimi.py in the checkout cannot be imported in place of the standard library.
name: mimi
on: [pull_request]
jobs:
  guard:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -I mimi.py guard ./skills   # Stop for review on any nonzero exit.
```

## Is it free?

[Pricing & perpetual grants](https://supermimi.ai/pricing/) · [Commercial licensing terms](COMMERCIAL_LICENSING.md) · [Docs & Mimi A](https://supermimi.ai/mimi/a/)

- **Always `$0` for public open source & noncommercial use:** Under Section 3 of [Mimi-NC-1.0](LICENSE) (see [Standing Public Open-Source CI Grant](COMMERCIAL_LICENSING.md)), unmodified Mimi runs free of charge (`$0`) in public CI on any public OSI-licensed open-source repository, as well as personal projects, academic teaching, and independent security research.
- **30-day private corporate evaluation (`$0`, zero signup):** For-profit teams can evaluate Mimi internally on private repositories for up to 30 days with zero registration or callbacks.
- **One-time perpetual commercial license (`$128` Solo · `$512` Team up to 50 engineers):** Continued commercial use on private repositories requires a one-time offline signed PDF license covering Mimi `v1.1.x` and `v1.2.x` (never expires, zero per-seat tax, zero phone-home; optional `+$1,024/yr` maintenance for `v1.3.x+` updates).

If you share a modified copy for noncommercial use under [Mimi-NC-1.0](LICENSE), keep the copyright notice and license, describe your changes, and pass it on under the same license.

## Report a problem

For ordinary usage questions, describe the command, expected result
and actual result with a harmless, synthetic example. Keep private paths,
source code, credentials and full reports out of public issues.

For a possible security or privacy issue in Mimi, use the
[private reporting instructions](SECURITY.md). Do not upload suspected
malicious packages.

## Read more

| File | What's in it |
|---|---|
| [`SEMANTICS.md`](SEMANTICS.md) | Exactly what each verdict means, rule by rule, with known limits (in Chinese) |
| [`LEDGER.md`](LEDGER.md) | Blind evaluation methods, expectations and results (in Chinese) |
| [`RC7_NOTES.md`](RC7_NOTES.md) | What rc7 changed (launching programs, report output) and what is still open |
| [`RC6_NOTES.md`](RC6_NOTES.md) | What changed between rc5 and rc6, the build the measurements were made on |
| [`tools/super_mimi_a/QUICKSTART.md`](tools/super_mimi_a/QUICKSTART.md) | Examples and instructions for reviewing two reports offline |
| [`PROVENANCE.md`](PROVENANCE.md) | Hashes of every file and of the algebraic core |

## Verify your download

The SHA-256 below identifies the LF copy of `mimi.py` used for this
example. A checksum bundled with a download can catch a file mismatch.
To check the source, compare it with a [manifest](PROVENANCE.md) you
obtained independently from a trusted source.

**Windows PowerShell**

```powershell
$expected = 'e9fd5adde5f22ca730305f8232a71fafd9f7f5aed8bae527bc3aaaeac31e3789'
if ((Get-FileHash -LiteralPath .\mimi.py -Algorithm SHA256).Hash -ne $expected) { throw 'Check the Mimi version and file hash.' }
'Mimi SHA-256 matches.'
```

**macOS or Linux**

```sh
python3 -I -c 'import hashlib, pathlib, sys
actual = hashlib.sha256(pathlib.Path("mimi.py").read_bytes()).hexdigest()
if actual != "e9fd5adde5f22ca730305f8232a71fafd9f7f5aed8bae527bc3aaaeac31e3789":
    sys.exit("Check the Mimi version and file hash.")
print("Mimi SHA-256 matches.")'
```
