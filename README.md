# fd-benchmarks

This repository contains a few scripts to run benchmarks, comparing
[`fd`](https://github.com/sharkdp/fd) with `find`.

To run these benchmarks:

1. Install [hyperfine](https://github.com/sharkdp/hyperfine).
2. Adapt the `SEARCH_ROOT` in `config.sh`.
3. Run any of the `warm-cache-*.sh` or `cold-cache-*.sh` scripts.

## Reproducible dataset

Use Python 3 to create the same directory tree on each machine:

```sh
python3 generate-dataset.py /tmp/fd-benchmark-data
```

Choose a path that does not exist yet, then set `SEARCH_ROOT` in `config.sh`
to that path. The tree includes photo albums of different sizes, nested source
directories, hidden files, build artifacts, text files, and symbolic links.
Photo names are used for path matching; the files do not contain image data.

## Regression testing

To test two different versions of `fd`, see readme in the `regression.sh` script.
