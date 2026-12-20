# Radarr Test Harness

Tag the monitored movie without a file in Radarr using an isolated Docker project.

## Key features

- Exercise Radarr 7.0.3.10918 against two movies and one generated video.
- Run your own adapter with the same disposable credentials and fixture manifest.
- Inspect the result after Docker removes the test volumes.

## Quick start

Use Python 3.12 and Docker with Linux containers and the Compose v2 command interface. From a [checkout or extracted release](installation.md), run the baseline.

```sh
python harness.py test
```

Amber Valley gains the `missing` tag and retains `original`. Quartz Meadow keeps its video and has no tags.

## Where to next

- [Follow the first run](getting-started.md) to locate the result.
- [Replace the reference extension](api.md) to test your integration.
- [Investigate a failure](troubleshooting.md) before resetting the project.

## Support

[File an issue](https://github.com/willtheorangeguy/radarr-test-harness/issues/new) with the runtime version and a redacted error.
