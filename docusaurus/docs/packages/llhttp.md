# llhttp Package

This package provides llhttp, the HTTP parser Slurm 26.11 and later prefer for slurmrestd and the other HTTP endpoints.

## Overview

[llhttp](https://llhttp.org/) is the maintained successor of http-parser, generated from a state machine description with llparse. Slurm ships two HTTP parser plugins, `http_parser/llhttp_parser` and `http_parser/libhttp_parser`. From 26.11 the daemons load the llhttp plugin first and only fall back to http-parser when it is missing.

The recipe is carried here because the Spack package set that Slurm Factory pins (`releases/v2025.07`, the default of Spack 1.0) does not include an `llhttp` package.

## Available Versions

| Version | Status |
|---------|--------|
| `9.4.4` | Latest; used by Slurm Factory |

Slurm needs llhttp 9 or newer. Its configure script rejects older major versions.

## Build Variants

| Variant | Default | Description |
|---------|---------|-------------|
| `shared` | `true` | Build `libllhttp.so` |
| `static` | `true` | Build `libllhttp.a` |

At least one of the two must be enabled. The build needs CMake 3.25 or newer.

## Installation

### With Slurm

Slurm 26.11 and later depend on llhttp; there is no variant to enable:

```bash
spack install slurm_factory.slurm@26-11-0-1
```

The Slurm package passes `--with-llhttp-parser` to configure for these versions. It still passes `--with-libhttp-parser`, so both plugins are built and the http-parser one remains as a fallback. Slurm 26.05 does not depend on llhttp and keeps using http-parser.

### Standalone Installation

```bash
spack install slurm_factory.llhttp
```

## Package Source

- **Homepage**: [https://llhttp.org/](https://llhttp.org/)
- **Source**: Release tarballs from [nodejs/llhttp](https://github.com/nodejs/llhttp) (`release/vX.Y.Z` tags, which hold the generated C sources)
- **Package Definition**: [`packages/llhttp/package.py`](https://github.com/vantagecompute/slurm-factory-spack-repo/blob/main/spack_repo/slurm_factory/packages/llhttp/package.py)

## License

llhttp is licensed under the MIT license.

## See Also

- [Slurm Package](./slurm.md): Depends on llhttp from 26.11
- [Getting Started](../getting-started.md): Installation guide
