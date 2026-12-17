# Debugging techniques

## Contents
- git bisect
- Minimal reproduction recipe
- Instrumentation
- Debuggers and tools by stack
- Production-only bugs

## git bisect
Find the commit that introduced a regression automatically:
```bash
git bisect start
git bisect bad                 # current (broken) commit
git bisect good v1.4.0         # a known good tag or commit
git bisect run npm test -- tests/checkout.test.ts
git bisect reset               # when done
```
The command must exit `0` for good, `1`-`127` (except `125`) for bad, and `125` to skip an untestable commit (for example, does not build). Wrap multi-step checks in a small script. Read the culprit with `git show <sha>`.

## Minimal reproduction recipe
1. Capture the failing input (request body, file, DB row) exactly.
2. Write a test or script that runs only that path with no network or UI.
3. Replace real dependencies with fakes one by one. If the failure disappears, the last thing you replaced is involved.
4. Delete code and data until removing anything more makes it pass.
5. Name the repro after the symptom and keep it as the regression test.

## Instrumentation
- Prefer **structured logs with a request or correlation id** at boundaries over scattered prints.
- Log inputs and outputs of the suspect function, plus the state that decides branches.
- Add temporary assertions of your assumptions (`assert x is not None`). Failed assertions are findings.
- For timing bugs, log monotonic timestamps and thread/task ids.
- Remove or demote instrumentation before merging.

## Debuggers and tools by stack
| Stack | Tools |
|---|---|
| Node/TS | `node --inspect-brk`, VS Code debugger, `--trace-warnings`, `clinic`, `0x` |
| Python | `pdb`/`breakpoint()`, `python -X dev -W error`, `faulthandler`, `py-spy dump` |
| Go | `dlv`, `go test -race`, `GODEBUG`, `pprof` |
| JVM | `jstack`, `jcmd`, async-profiler, JFR |
| Rust | `RUST_BACKTRACE=1`, `rust-lldb`, `cargo miri`, sanitizers |
| Native | `gdb`/`lldb`, ASan/UBSan/TSan, `valgrind`, `strace`/`dtruss` |
| Browser | DevTools breakpoints, Network and Performance tabs, source maps |
| DB | `EXPLAIN (ANALYZE, BUFFERS)`, slow query log, lock views |
| Network | `curl -v`, `tcpdump`, `mitmproxy`, DNS with `dig` |

## Production-only bugs
- Reproduce with production-like data volume and config in staging if safe.
- Use existing telemetry first: logs, traces, metrics, error tracker, recent deploys and flag changes.
- Add targeted, low-overhead logging behind a flag. Do not attach debuggers that pause live traffic.
- Mitigate first (rollback, flag off, scale), then root-cause. Capture evidence before the mitigation destroys it.
- Never put customer data in the repro. Redact or synthesize.
