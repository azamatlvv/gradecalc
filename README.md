# gradecalc

A tiny command line tool for students: what score do I need on the final exam?

## Setup
Requires Python 3.10 or newer. No other packages are needed to run it.

Until pull request #2 is merged, first select the branch `feature/calculator`.

1. Click **Code → Download ZIP** and unpack it (or `git clone` the repository).
2. Open a terminal in the project folder.

## Usage
    python gradecalc.py CURRENT WEIGHT TARGET

Example: your average so far is 80, the final is worth 20% and you want 82.

    $ python gradecalc.py 80 20 82
    You need 90.00 on the final.

If the target is impossible:

    $ python gradecalc.py 50 20 90
    Not reachable: you would need 250.00 on the final.

## Running the tests
    pip install pytest
    python -m pytest -v

## License
MIT
