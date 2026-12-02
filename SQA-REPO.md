# SQA Project Report

Team: ISAAC
Member: Isaac Summerford (ins0008@auburn.edu)
Repo: https://github.com/TheGrizzlyAko/ISAAC-FALL2026-SQA
Target: KubeSec, a Python tool that scans Kubernetes manifests for security problems.

## Did I complete all tasks?

Yes. The project is unpacked in `KubeSec/`, the repo is public and named `ISAAC-FALL2026-SQA`, and the README lists the team and member. Fuzzing (4.a), forensics (4.b), and continuous integration (4.c) are all done and in the repo. GitHub Actions runs on every push and passes.

## How to identify my implementation

The original KubeSec code lives in the `KubeSec/` folder. Everything I added is:

- `fuzz.py` (repo root): the fuzzer for 4.a.
- `fuzz_report.txt` (repo root): the bugs the fuzzer found.
- `KubeSec/forensics_log.py`: the shared logger for 4.b.
- The forensics logging lines added inside 10 methods in `KubeSec/scanner.py`, `KubeSec/parser.py`, and `KubeSec/graphtaint.py`.
- `.github/workflows/ci.yml`: the GitHub Actions workflow for 4.c.

The 10 methods are `isValidUserName`, `isValidPasswordName`, `isValidKey`, and `checkIfValidSecret` in `scanner.py`; `checkIfWeirdYAML`, `keyMiner`, `getValsFromKey`, `getValuesRecursively`, and `getKeyRecursively` in `parser.py`; and `constructHelmString` in `graphtaint.py`.

## How to replicate my work

The fuzzer runs automatically. On GitHub, open the **Actions** tab of the repo and open the latest run. It installs the dependencies, runs `fuzz.py`, and uploads `fuzz_report.txt` and `forensics.log` as artifacts you can download. No setup needed.

To run it locally instead:

1. `git clone https://github.com/TheGrizzlyAko/ISAAC-FALL2026-SQA.git`
2. Use Python 3.11. Install the packages KubeSec needs: `pip install ruamel.yaml pandas numpy sarif-om jschema-to-python`
3. Run `python fuzz.py` from the repo root.
4. This writes `fuzz_report.txt` and `forensics.log` in the repo root.

## Three things I learned

1. If code automatically trusts its input, it is going to have bugs.
2. A system without logging is basically a black box.
3. You do not have to study or re-code something you did not write to understand it, because you can test it, log it, and automate it to monitor it instead.
