# Super Mimi A  |  Offline review planner

Open **Super-Mimi-A.html** in a current desktop browser. The example loads immediately. You can explore it offline without installing Python. Python 3 is only needed for the separate verification step or to generate reports with your own copy of Mimi.

## Try one change

Both example scans returned **ABSTAIN**. Look at item 8. The contents of `ui/logo.bin` changed between the two synthetic directories, but the same line appeared in both reports. The planner keeps that item in scope.

1. Find **Review policy**. The example allows reviews by immediate folder and by the unsupported-file rule. It keeps unparsed Python files in different folders separate. Items 1 and 2 share the folder `src/`. Item 3, `tool.py`, needs its own review.
2. Turn on **Unparsed Python across folders**. A single rule batch can now cover items 1–3. Check how the plan and its cost change.
3. Choose **No locked review**. The amount already committed drops to zero. Click **Load example** to reset.

| Policy with item 8 locked | Minimum without lock | Minimum including lock | Lock penalty |
| --- | ---: | ---: | ---: |
| Example defaults | 15 | 18 | 3 |
| All three options on | 14 | 17 | 3 |
| Same immediate folder only | 23 | 24 | 1 |
| All three options off | 27 | 27 | 0 |

The example assigns 3 points per single review, 7 per rule batch and 5 per folder batch. Points are hypothetical. No customer time or cost savings have been measured.

## Verify the included example

Open a terminal in the folder containing **verify.py**. In the GitHub checkout, that folder is **tools/super_mimi_a**. The following commands check the bundled example only. On Windows, run this command.

~~~powershell
py -3 -I -B verify.py before.json after.json mimi-a-plan.json --policy mimi-a-policy.json
~~~

On macOS or Linux with Python 3 installed, use the following command.

~~~sh
python3 -I -B verify.py before.json after.json mimi-a-plan.json --policy mimi-a-policy.json
~~~

Look for **VERIFIED plan only**, `free=15 fixed=18 delta=3 locked_row=8 policy=matched`. A rejected plan returns a nonzero exit code. Swapping the two report arguments while keeping this receipt should fail. Whitespace and line endings affect the original file hashes.

The included example policy is for practice. To enforce a team policy, approve and keep a separate trusted copy of its three prices and three permissions. Use that copy with `--policy`. Without it, the verifier checks the assumptions stated in the receipt and prints `policy=self-declared`. Anyone able to rewrite both a plan and its reference policy can change the assumptions. The reference policy does not authenticate the reports or confirm that a locked review actually took place.

## Use your reports

Return to the **repository root**, where `mimi.py` lives. From `tools/super_mimi_a`, go up two levels with `cd ../..`. Use a trusted copy of Mimi 1.1.2-rc8. The planner and verifier also accept 1.1.2-rc7 reports. Use the same scanner version on both sides to keep parser differences out of the comparison.

Replace `./before` and `./after` with the paths to **two already unpacked directories**. The scanner does not unpack a wheel or source archive. Keep both reports outside the scanned folders. Do not install or execute a package to inspect it.

Run each command separately. Exit 3 means ABSTAIN and can still produce usable JSON. On Windows use `py -3` in place of `python3`.

~~~sh
python3 -I mimi.py guard ./before --format json -o baseline.json
python3 -I mimi.py guard ./after --format json -o target.json
~~~

1. Select the baseline first and the target second, or drop both together and check their order. Importing a report clears the example. All batching permissions start off for your own files. Swapping your reports resets permissions and the lock.
2. Review each permission. **Same immediate folder** allows one batch per direct parent, including both eligible rule types. It never includes subfolders. A **rule** option permits one batch of its type over the whole target. Each option also permits a batch containing a single eligible item. Other rows are always individual.
3. Enter whole-number prices from 1 to 10,000. If you already paid for an individual review, lock that row. Its price counts once even when another action also covers it. The lock penalty is the minimum total including the lock minus the minimum without it. A zero penalty means the selected lock can fit an optimal plan.
4. Select **Save plan JSON**. Use **Save policy** to inspect or propose a separate policy. Verify the downloaded plan with the exact baseline, target and approved policy. Check the filenames to avoid using the included example by mistake.

### Check your own export

Keep the downloaded **my-review-plan.json** separate from the bundled example. Move it to the repository root for this example. Use a separate, independently approved **approved-policy.json**. The **Save policy** button exports a proposal, not evidence of approval. Adjust paths if your browser added a number to a filename.

~~~sh
python3 -I -B tools/super_mimi_a/verify.py baseline.json target.json my-review-plan.json --policy approved-policy.json
~~~

If you only want to check the mathematics of the plan, omit `--policy approved-policy.json`. Check the printed target count, prices and locked row. If you import the two example files manually, batching and the lock start off, so you initially get 27 points. Loading the built-in example restores the example permissions, prices and lock.

## Scope and limits

- One UTF-8 JSON file per side, up to 4 MiB each. Use single-target strict guard reports without Git history or AI triage. A guard exit code of 3 means ABSTAIN. An alert, analysis failure, invalid profile or an abstention without details pauses planning or blocks import. An empty target has no plan.
- If either report contains `coverage_no_analyzable_files:`, the planner pauses and the verifier rejects the plan. This also applies to older version 1 and 2 exports. Check the scan paths and generate fresh reports from unpacked folders.
- Every distinct string across `coverage_gaps`, `review_findings`, `analysis_errors` and `reasons` counts once, in first-seen order. Each list may have up to 4,000 entries. Each report may have up to 2,000 distinct items. The page limits nesting to 64 levels and each item to 2,048 UTF-16 code units. Only `coverage_unsupported` and `coverage_unparsed_python` entries with simple slash-separated relative paths can be batched.
- A plan covers all target rows. The baseline is for comparison only. A missing row does not prove a fix. ABSTAIN is inconclusive. CLEAN applies only to the scan scope. Review the underlying evidence before making a decision.
- The page processes files locally and makes no network requests. Keep reports, policies and exported plans in approved local storage. Reports may contain private paths and text. The plan includes file hashes, prices, permissions, row indices and proof data.
- The included reports came from local rc7 scans of synthetic fixtures. Absolute target paths were replaced with sample paths. Original scanner identifiers are preserved. Select `before.json` as the baseline and `clean.json` as the target to see how the planner handles a report without review items.

## How the proof works

The page solves a minimum cut on a graph of rule groups, rows and folders. A disabled grouping cannot be purchased. Each row can always be reviewed individually. A locked row is removed from the remaining coverage requirement and its single price is added back.

The independent standard-library checker rebuilds every permitted action. It checks coverage and total cost for both plans. Each row has a nonnegative weight. The sum of weights within any available action must be at most its cost, even when the action was not selected. The locked row has weight zero in the locked proof. If the total weight plus any committed price equals the proposed plan cost, every feasible plan costs at least that much.

In `mimi-a-plan/2`, the zero-based action IDs begin with `i` for a single row, `d` for a folder or `r` for a rule. Group IDs use the first eligible row index. The interface numbers rows from 1. A lock of −1 means no lock. The checker also reads version 1 receipts, mapping the legacy batch flag to all three permissions together. Only version 2 is exported.
