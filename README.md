# radarr extension harness

Run a disposable real radarr server with Docker's Linux engine, Compose v2 commands,
Python 3.12 and optionally GNU Make. 
Local testing used Docker Desktop on Windows, Compose 5.6.1 and Linux amd64 containers.
The tested app version was 7.0.3.10918.

```text
lscr.io/linuxserver/radarr:latest@sha256:07d984c203ea7f124d7382cf8155b3a84737f2d7877447259c9d20b69702d994
```

## Run

```sh
make test
# Equivalent on Windows or Linux
python harness.py test
```

Replace test with up, seed, logs, down or reset in either command.
Up starts a development project, seed also populates it, down retains volumes,
and reset drops that project's volumes. The ignored .state file selects the development
project. Use PROJECT_NAME=radarr-example to select a dedicated project explicitly.
Test normally creates a separate random project. KEEP_ON_FAILURE=1 retains it.
Use the printed project name with PROJECT_NAME and reset to dispose of it.
Inspect artifacts/<project>/ for runtime JSON, JUnit and filtered test logs.
Avoid sharing raw Docker logs or the exchange volume, which can contain credentials.

Compose clients use http://app:7878/api/v3/.
No browser URL or published host port is configured. Docker pulls and builds need
network access. Runtime services use an internal network. Keep local overrides trusted.
APP_IMAGE accepts a compatible image reference, including a preloaded local tag.
Use a new project for a different image. Runtime version mismatch aborts before seeding.

## Replace the extension

```sh
make test EXTENSION_RUNNER=alternate.py
make test EXTENSION_RUNNER=local/my_adapter.py ASSERTION_HOOK=local/check.py
make test EXTENSION_OVERRIDE=local/compose.yaml

```

PowerShell users can set $env:EXTENSION_RUNNER = 'alternate.py' before running Python.
A runner or assertion is a Python script mounted read-only into a one-shot extension container.
It can import client.api and client.manifest. The alternate adapter checks app identity
and then delegates to the reference. The assertion hook exits nonzero on failure.
An override replaces services.extension using an image or local build and command.
Keep the inherited exchange volume and internal network. Read APP_URL, APP_API_KEY_FILE
(send the file contents as X-Api-Key), FIXTURE_MANIFEST and OUTPUT_DIR.
The runner receives no config or library mounts. Do not write secrets into output.
The standard negative control runs the same effect predicate before launching the
reference and requires the effect to be absent. A custom assertion replaces only the positive check.

The sidecar preserves existing tags and adds missing only to the monitored movie without a file. The first movie retains its file.

## Fixture coverage

catalog.py writes fictional catalog rows offline into the schema initialized by this
exact image. This is a direct SQLite bootstrap specific to this release. It bypasses
provider lookup, refresh and normal add validation. Never run it against existing data.
The app generates its own config and API key. Root folders use the API and the harness
resolves app-created profiles and IDs. FFmpeg generates an eight-second video with audio. The app links it through a real rescan.

Connect Test delivers eventType and instanceName plus movie, release, remoteMovie and applicationUrl.
Run make test CONNECT_IMPORT=1 for a real ManualImport from /data/staging.
The short clip can be classified as a sample during automatic evaluation, so this
uses explicit manual selection. The receiver checks one Download event during the command
and verifies movie identity. Other fields include movieFile and remoteMovie, isUpgrade, release and customFormatInfo.

## References

[Self-host testkit](https://pkg.go.dev/github.com/ajnart/self-host/testkit) informed disposable provisioning. [LinuxServer image](https://docs.linuxserver.io/images/docker-radarr/).
All harness code is local. There is no sibling dependency or fake application.

## Local verification

Clean local clone, negative control, positive extension effect, alternate adapter, repeated seed, down and reset passed on Linux amd64 containers. GitHub Actions has not run. Only use trusted local code. Override configuration validation is a guardrail, not a sandbox.

## GitHub releases

Pushing a stable tag such as `v1.2.3` runs the release workflow. It builds the
Linux amd64 runner and extension image, tests it with the pinned server, then
publishes `ghcr.io/<owner>/<repository>:v1.2.3` using the workflow token.
The repository needs GitHub Actions package and release write access.
For private packages, sign in to GHCR with read access before running.

Extract **harness.zip** into an empty directory and run `python harness.py test`
with the prerequisites above. The included docker-compose.yml pins the published
image by digest. The same file is available separately for Compose users.
Compose alone starts services without orchestrating fixture setup and assertions.
No .env is required. Runtime credentials are generated in disposable volumes.
