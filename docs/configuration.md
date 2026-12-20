<!-- markdownlint-disable-file MD046 -->
# Configuration

## Precedence

Use the uppercase environment names below. An explicit project name takes precedence over `.state` and generated names. A runner script replaces the extension command after Compose merges overrides. Missing script paths fail the run.

## Environment variables

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| `PROJECT_NAME` | string | Generated | Use `radarr-demo`. The prefix must match the app. Use lowercase letters, digits and hyphens. |
| `KEEP_ON_FAILURE` | switch | Off | Set `1` to retain a failed test. Other values leave cleanup enabled. |
| `APP_IMAGE` | image | Pinned below | Use a compatible build, for example `local/radarr:verified` after loading it. A version mismatch stops setup. |
| `EXTENSION_OVERRIDE` | path | None | Merge `local/compose.yaml` into the service definition. |
| `EXTENSION_RUNNER` | path | reference.py | Run `alternate.py` in a one-shot container. |
| `ASSERTION_HOOK` | path | Built-in | Run `local/check.py` for the positive check. |
| `CONNECT_IMPORT` | switch | Off | Set `1` for manual import and webhook verification. |

## Server image

```text
lscr.io/linuxserver/radarr:latest@sha256:07d984c203ea7f124d7382cf8155b3a84737f2d7877447259c9d20b69702d994
```

## Examples

=== "Shell"

    ```sh
    KEEP_ON_FAILURE=1 python harness.py test
    ```

=== "PowerShell"

    ```powershell
    $env:KEEP_ON_FAILURE = '1'
    python harness.py test
    Remove-Item Env:KEEP_ON_FAILURE
    ```

Use a fresh project when changing images. The harness reads the test key from project-owned configuration. No environment file or production credential is needed.
