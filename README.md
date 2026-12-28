# uzupy-songs

Live coding songs written in Python with [uzupy](https://github.com/tado/uzupy), an Uzu language in the family of [TidalCycles](https://tidalcycles.org/) and [Strudel](https://strudel.cc/). Python computes the patterns, and [SuperDirt](https://github.com/musikinformatik/SuperDirt) makes the sound.

Each `.py` file in this repository is one song.

## Setup

You need [uv](https://docs.astral.sh/uv/getting-started/installation/) and [Git](https://git-scm.com/). To hear the songs, you also need [SuperCollider and SuperDirt](https://tidalcycles.org/docs/getting-started/tidal_start/).

Run this in the project folder to install the dependencies.

```bash
uv sync
```

`uv sync` creates a virtual environment in `.venv` and installs the version of uzupy recorded in `uv.lock`. If you do not have Python 3.12, uv downloads it for you.

To play the songs, see [Playing](https://github.com/tado/uzupy#playing) in the uzupy README.
