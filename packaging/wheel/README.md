# Building the r10.01 application wheel

Run from the checkout root with the repository environment. The reference build used Windows CPython 3.12.14, setuptools 84.0.0 and wheel 0.48.0. Supply the G01 wheel and a fresh output directory.

```powershell
$g01 = '.ck3chronicle/wip/pipeline-g01-20261120/application/ck3chronicle-0.0.3-py3-none-any.whl'
.\.venv\Scripts\python.exe -B packaging/wheel/build_r10_01.py $g01 .ck3chronicle/wip/rebuilt-r10.01
```

The builder authenticates G01 by SHA-256 (`d33555a33c889a5d698fbe1955e836ca0c0539fc0fb559ee4bbee7fa1ccacc4d`). This external input supplies the selection of package members, their original line endings, the frozen Action 5 README, catalogs and immutable release data. Another machine needs a copy of that wheel. The 49 retained G01 Learner files are identified by manifest `07c4e64714f3dd239db63b1fc6ca2e843ecdc90cdeb656f19a2d4c76e88fc1e0`. The 15 selected v74 model files belong to package `af67c265afaa6deda0cce90c`, manifest `57542e2457157b7a70db14eefe730d9a9da58c0e275c77255d87113390c52925`. [G01 input history](../../docs/task10/PIPELINE_G01_WHEEL_HANDOFF_20261120.md)

The builder reads all 106 selected package files from `src/ck3chronicle` and `tools/template_learning`. It applies the five reporting-access replacements and checks the other 101 against G01, allowing Git line-ending normalization. Setuptools consumes the adjacent G01 recipe (SHA-256 `dd78251735a0f0ff453cd85787d977855001d1c092bc1813bb8227438a702604`) in a fresh assembly directory. The top-level project configuration serves the development checkout.

The build checks the regenerated 178-member wheel's RECORD against the r10.01 delivery. ZIP timestamps can change the archive hash across builds. The wheel delivered on TREK-9 CMT-683 has SHA-256 `182fcde3b811701392ff55f019b961de8fdac04e779e7d07f80040d13225e08a`. Launch & Distribution uses that exact artifact for the Windows package. [r10.01 wheel and verification](../../docs/task10/PIPELINE_R10_01_REPORTING_HANDOFF.md)
