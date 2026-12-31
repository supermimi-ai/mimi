# 出处与指纹 / Provenance

著作权人：Yunchao Ma。本文件记录可供核对的指纹，不是许可条款；许可条款见 `LICENSE`。

## 代数核心（十一个定义）

`MERSENNE_61`、`PRIMITIVES`、`_inv_mod_p`、`MirrorMonoidElem`、`_rotor_pow`、`KeyedPathMonoid`、`adaptive_path_gate_45`、`route_verdict_via_gate`、`_odd_drift_int`、`PurePythonIntegerMirrorLearner`、`run_unlearning_demo`。

核心指纹（CPython 3.13.5，SHA-256）：

    411d9aa52465fd7e71da1d5bb2f345d8e23fe67edb410891ab8cd0a144800533

算法：对 `mimi.py` 顶层的这十一个定义，各取 `ast.dump(节点, include_attributes=False)` 的 SHA-256；按上面的顺序拼成 `名字:哈希` 每行一条、以换行连接，再取 SHA-256。请使用同一 Python 小版本比较。不同版本的 `ast.dump` 表示可能不同。

v1.1.2-rc2、rc5、rc6 dev3、rc6、rc7 和本候选版（rc8）的核心指纹相同。写这份文件的脚本在写入前重新算过一遍，不等于上面这个值就不会写。rc6 冻结前的独立复查也按这段算法另写程序算过，结果一致。

## `mimi.py` 的文件指纹

| 版本 | SHA-256 |
|---|---|
| v1.1.2-rc2 | `26190e64df323d27d52122984923e546a7837b41bddcf153f55d64dffa25a179` |
| v1.1.2-rc5 | `72edc424cb7644a1e7ded63cd126fbc91e7a31c9c73ffae520c3c4066f044115` |
| rc6 dev3（2026-12-24 夜定版的开发版，rc6 主判定的出处） | `02e9eace54e44e2fe01223bccc2eda8e3e64ba792dc0863ffd7dc35557ec85ca` |
| v1.1.2-rc6（2026-12-25 冻结，盲测跑的就是这一份） | `089ae1c40a2a8a6f858f6fa3e5ed17f46e0662bd001617b807ddbe00f1981df4` |
| v1.1.2-rc7（2026-12-26 冻结） | `996cc26f5f3413b0467d7c1be6833a0676b8cede3fc66d186f1cf0d81e056ca5` |
| v1.1.2-rc8（5f6699c） | `9039f0f3c36e7025620ed366066988a3164f2019cc8f95f0aa517ddd39036839` |
| **v1.1.2-rc8（Phase 0、v2、v3 与 v4 英文候选）** | `e9fd5adde5f22ca730305f8232a71fafd9f7f5aed8bae527bc3aaaeac31e3789` |

## 本候选版每个文件的指纹

不含本文件自身。

| 文件 | SHA-256 |
|---|---|
| .gitattributes | fb8340b0f9d63c35ac1efa629b81aa7b8c90658cc57176468cd288f3a8512b34 |
| .github/workflows/mimi-scan.yml | 491010276e6a52b80a41a3250e954d0a20b9a2c975120c0a593e53b98af04820 |
| .gitignore | b04313294e11ed0598f607e022ea70fc84c840a41d58c7e2e8836c03a38d6e94 |
| COMMERCIAL_LICENSING.md | 2975d9695419ed760652ba969be329c8df27c5aad44096c912a1681608b33ae2 |
| LEDGER.md | 0c9180f1356a85f0296e40439cd0cd28b14641f50ced27ff730d97ca1ca01055 |
| LICENSE | f69213913b592b8916c80253be4be6a218fc7fda60d12922064b5352b6152b70 |
| PROMOTION_GATE.md | 050d68979ae9f0e47941fe2393b4a2a992aa573eacd530cccb5bdf17c598f637 |
| RC5_NOTES.md | b349e8ca72f4b25c1b4ca19690d89d015fa0194456d5807c45671ba0d875137d |
| RC6_NOTES.md | ab67eb248972ac3423d170cdf37ebbc6fe6439a4578eec1899347287f20439b7 |
| RC7_NOTES.md | e7729fabf334def39760044b57ff4cd92277931a1b7cbc32adb90cdeb1bedf59 |
| README.md | 6262087b336e1ee44f1cb692f4b72a728ce5bb7d601fd81877bcd6b9cc2f0e10 |
| README.zh-CN.md | 740dbf066c9d4ed6881bad7d6e46eaa3d4b6e5fbffe8fef2986d84dc1663d280 |
| SECURITY.md | 38e597d2734db805593737500e7976c5bbc67626cbadea1311f7c8aa299691a3 |
| SEMANTICS.md | e96b822ddd845706b33ddc990b4c50645737ceaa750f3ef64ad10a46e72dca54 |
| ai.txt | 4d2253cbef40b1177bc9ea5408cb974ee948798b215d90c10bfc2e5e3cd7debd |
| assets/mimi_benchmark_en.png | 5a336363814ad17912ac189680cf89eef00e5a64d3c515f4214b8aee69421c4c |
| assets/mimi_benchmark_zh.png | b62b7d87fe1145e715b2ea62d017eb21c42bd599c6ec010df660cf68ac1ed572 |
| bin/mimi.js | 253c341d6e364597439d7f5070c8307e6296a9bd6a6ed17496dfa029cacc59fa |
| evidence/E_results.tgz | bead33d620a6a1098a2e8104205c534bc19df08c066ed2f15ffbfa8ecbc9498e |
| evidence/FROZEN_rc6_files.sha256 | 386aa2f4afbe913c1d05b9ef75635bb5b84aaf9d52417dc8847433146d66b9fc |
| evidence/PREREG_E.md | b154b4a6abfaaac7ae9e9bcd175cdf550fee4890901c36a0a34ab4eea88e30e9 |
| evidence/benign_SELECTION_RULE.md | 7acb022300bb142db5e5113f53f928aba0f99784aa6e16e456f011792e67b8fe |
| evidence/benign_fetch.py | bfac6f128b617f1bca4e0d244da12093019b1e3e9e90584f20eb4e25347ed9d0 |
| evidence/benign_manifest.json | 6fe5920617843a2d4c50e37ba927caef09a6562400b8e7a64706188df8465eef |
| evidence/benign_selection.json | a755821bad54d414b39bcbd06c3a642c0c6a6f69cd242691d864fbe75b3395db |
| evidence/blind_benign.json | bf0b698852580c511dc09e510bd33a26df53e1f2273ae8ae1f995114b20348ba |
| evidence/blind_run.py | d313712411cdf939edd32e2835e62f7ad3d7ead224e1367c2ceda5dcf2371132 |
| evidence/recount_independent.py | 90381725d92d0951db595dbf3eb96e5e925b99c2dfada81d2cd76e26f854a2e9 |
| evidence/tally.py | 950997eeedd21e057c7033c605eb2fa0c30e0c448a081acc7cbef1f0384aa56e |
| mimi.py | e9fd5adde5f22ca730305f8232a71fafd9f7f5aed8bae527bc3aaaeac31e3789 |
| package.json | 42f3d0cd1754c46bf204d63d758b732d79307987692e09cebcb1cf42030570e2 |
| pyproject.toml | 797af6ca26172c512406fdeadf8f93e2bc7f85b1a8e1f843e0d05155e6d372d3 |
| tests/test_coverage.py | 421c1fb4f37618162e0738bf050bb0a0b116de0e6983c846e1d3e13ca2db9cf0 |
| tests/test_english_cli.py | a2597aee2560ffdf92385202d4b5a7447f5342520a8ac505fb0eb1f0c3dab43f |
| tests/test_rc7_platform.py | 7b1f1a1ccaa8c1694a18acb43151eebc17c858efcdeefc82006951257936c884 |
| tests/test_strict_semantics.py | d29215e43089242ce9db10bff80432a0fd045addc6eef8a22e100f17b60f1bcc |
| tools/PROTOCOL_blind_test.md | 1dcbb6684fb8924cdbfdc7fa07ad3af8929d4a783756b65bdab6d6dcbeb31f4d |
| tools/consistency_fingerprint.py | 69f731a8790774881263fd3ac2872516580e31ecd76f2a23b17a7ff9de54716e |
| tools/differential_equiv.py | 027a39e74b23ce0301c9897d1aaaa514f7727d9e341d3213c297e2fce22b0a36 |
| tools/fixtures.py | 14896507854236ea5d322b842211d20d3540c4d273750ed4c39315d4ddc8c186 |
| tools/replay_archives.py | 1c6f6bba71ac36be3887fa280e056c354d7fb62a7a2af277ca626476a047229d |
| tools/super_mimi_a/QUICKSTART.md | ef297b4a4a5d737033e436342ed2751fc1391f09cc30db3bb0e8cc589d083ac6 |
| tools/super_mimi_a/SHA256SUMS.txt | 2a9a51cfee898366fe6bae6cf858cfd5ba9b1ea33852e8474b9cfe7e77e313f1 |
| tools/super_mimi_a/Super-Mimi-A.html | 7da5be9211302657a255b198e6112e5fbf328e8313380f6f7aa745eef5f5adb7 |
| tools/super_mimi_a/after.json | 63f1bcd59d5dad524790d2eb4248b1f23f831c22bca74fca3f91bac14f3195ba |
| tools/super_mimi_a/before.json | 311bb573e3d51d4db42a42fa9644bad162f1ce73d20c39eb87989dcefb07573b |
| tools/super_mimi_a/clean.json | ec9cbd14f7c3b15fec1204b51bd60b25dafa880a84148b05c1204554d0be918c |
| tools/super_mimi_a/mimi-a-plan.json | 3f5be9babc555cb945d187908744c87c914bdcf208f1ac2095176e44875dcf6c |
| tools/super_mimi_a/mimi-a-policy.json | 4891089f1ac187a75b9d60d293c736013385b954c11abfde3ab962ebdaf4a675 |
| tools/super_mimi_a/verify.py | a64490175ce1ae27d30f591e5cec19e9153a5cba0bd9c62b99fe12bdc0b4b70a |

## 盲测的指纹

| 项 | SHA-256 |
|---|---|
| 预注册 `PREREG_E.md`（锁定于下载之前） | 见 `LEDGER.md` |
| 良性新批名单、恶意 E 组名单、两份结果文件 | 见 `LEDGER.md` |

## 这些指纹能证明什么

指纹能证明"某份文件与这里登记的是同一份"。它本身不能证明"这份文件在某一天已经存在"，因为写下指纹的人也可以改这份文件。要证明时间在先，需要一个不受作者控制的时间来源，例如可信时间戳服务出具的时间戳、著作权登记，或带签名并公开过的提交记录。这几样在本文件写下时是否已经做了，以仓库里带签名的 tag 和发布页为准；本文件的作者没有核对过线上仓库。

## 变更记录

- 2026-12-26：rc7。`mimi.py`、`bin/mimi.js`、`tests/test_rc7_platform.py`（新增）、`README.md`（重写）、`README.zh-CN.md`（新增）、`SEMANTICS.md`、`LEDGER.md`（追加第八节）、`RC7_NOTES.md`（新增）、`pyproject.toml`、`package.json`、`.github/workflows/mimi-scan.yml` 与 rc6 不同；`tests/` 里原有的两个测试文件、`evidence/`、`LICENSE`、`ai.txt`、`tools/`、`assets/`、`RC5_NOTES.md`、`RC6_NOTES.md`、`PROMOTION_GATE.md` 与 rc6 相同。rc6 的逐文件指纹见 `evidence/FROZEN_rc6_files.sha256` 和 rc6 tag 里的本文件。
- 2026-12-31：仓库迁移至 `supermimi-ai/mimi`（原 `v1.1.2-rc7` 冻结快照永久固定在标签 `v1.1.2-rc7` / 提交 `ef018ac`）；`main` 分支更新 `README.md`、`README.zh-CN.md` 克隆地址并新增离线排程与对偶验算工具 `tools/super_mimi_a/`，`mimi.py` 与其余检测/盲测文件一字节未动。
- 2026-12-31 发布 rc8 评审候选到 main。长串字面量解析、跨平台测试和工作台版本兼容性已更新。冻结标签 `v1.1.2-rc7` 与工作台示例输入保留原字节。未另做盲测。
- 2026-12-31：Phase 0 英文候选。基于 5f6699c 更新英文界面、说明、授权草案及回归用例。保留 rc8 报告格式和旧标识。以文件指纹区分两份构建，未改 LICENSE 和历史评测材料。
- 2026-12-31：Phase 0 v2。仅修订英文首页、商业许可草案和本清单。扫描器、工作台、LICENSE、测试及历史评测材料与 Phase 0 相同。
- Phase 0 v3，Codex 更新联系邮箱、英文离线核验说明及官网链接，移除商业说明标题的草案标记。LICENSE 第三节只换联系邮箱，其他条款、扫描器、工作台及历史评测记录保持原样。
- Phase 0 v4 仅更新商业许可说明及本清单。扫描器、测试、LICENSE 和其余文件与 v3 逐字节一致。
