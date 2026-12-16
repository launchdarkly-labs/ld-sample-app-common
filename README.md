# ToggleWear Mini: shared files

ToggleWear Mini is a small swag store that shows LaunchDarkly feature flags
and targeting. There is a sample of it for many languages and platforms.
This repo holds the files that are the same in every sample.

Each sample has its own copy of these files, so you can clone one sample
and have everything you need. This repo is where the copies come from.

## What is here

| Path | What it is |
| --- | --- |
| [`traffic/`](traffic) | A traffic generator for a guarded rollout. Read [its README](traffic/README.md) to use it. |
| [`sync.py`](sync.py) | Copies `traffic/` into every sample. |

## The samples

| Server | Browser | Mobile |
| --- | --- | --- |
| [C++](https://github.com/launchdarkly-labs/ld-sample-app-cpp) | [JavaScript](https://github.com/launchdarkly-labs/ld-sample-app-javascript) | [Android](https://github.com/launchdarkly-labs/ld-sample-app-android) |
| [.NET](https://github.com/launchdarkly-labs/ld-sample-app-dotnet) | [React](https://github.com/launchdarkly-labs/ld-sample-app-react) | [Flutter](https://github.com/launchdarkly-labs/ld-sample-app-flutter) |
| [Go](https://github.com/launchdarkly-labs/ld-sample-app-go) | | [iOS](https://github.com/launchdarkly-labs/ld-sample-app-ios) |
| [Java](https://github.com/launchdarkly-labs/ld-sample-app-java) | | [React Native](https://github.com/launchdarkly-labs/ld-sample-app-react-native) |
| [Node.js](https://github.com/launchdarkly-labs/ld-sample-app-node) | | |
| [PHP](https://github.com/launchdarkly-labs/ld-sample-app-php) | | |
| [Python](https://github.com/launchdarkly-labs/ld-sample-app-python) | | |
| [Ruby](https://github.com/launchdarkly-labs/ld-sample-app-ruby) | | |
| [Rust](https://github.com/launchdarkly-labs/ld-sample-app-rust) | | |

## Change a shared file

1. Change the file here, and merge the change to `main`.
2. Clone the samples next to this repo, so that the folders are side by
   side:

   ```
   ld-sample-app-common/
   ld-sample-app-node/
   ld-sample-app-python/
   ...
   ```

3. Copy the files into the samples:

   ```sh
   python3 sync.py
   ```

4. Commit the change in each sample.

To see which samples differ without a change to any of them:

```sh
python3 sync.py --check
```

## The drift check

The CI of every sample compares its `traffic` folder with the one on the
`main` branch of this repo. It fails when they differ. That happens in two
cases:

- Someone changed the copy in a sample. Make the change here instead.
- The folder changed here and the sample does not have the change yet.
  Run `python3 sync.py`.

Because of the second case, merge a change here first, then sync the
samples soon after.

## Try the generator here

```sh
python3 -m venv traffic/.venv
traffic/.venv/bin/pip install --requirement traffic/requirements.txt
traffic/.venv/bin/python traffic/generate.py --dry-run --visits 200 --rate 100
```

`--dry-run` does not connect to LaunchDarkly, so you need no key.
