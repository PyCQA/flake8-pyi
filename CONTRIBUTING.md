# Contributing to flake8-pyi

Welcome! flake8-pyi started off as a project to help lint typeshed stubs, but aims to
be a package that can be utilised by any user of Python stubs. Any PRs towards that
end will be warmly received.


## Guide to the codebase

The plugin consists of a single package: `flake8_pyi`. Most of the logic lives in the
`flake8_pyi/visitor.py` file. Tests are run using `pytest`, and can be found in the `tests`
folder.

PRs that make user-visible changes should generally add a short description of the change
to the `CHANGELOG.md` file in the repository root.


## Tests and formatting

When you make a pull request, [pre-commit.ci](https://pre-commit.ci/) bots will
automatically reformat your code using `black` and `isort`. GitHub Actions will
also run the full test suite on your proposed changes.

If you wish to (optionally) run the tests or format your code prior to submitting your PR,
however, we advise setting up a virtual environment first:

    $ python3 -m venv env
    $ source env/bin/activate
    $ pip install -e . --group=dev

To format your code with `isort` and `black`, run:

    $ isort flake8_pyi
    $ black flake8_pyi
    
To lint your code with `flake8`, run:

    $ flake8 flake8_pyi

If you want, you can also run locally the commands that GitHub Actions runs.
Look in `.github/workflows/` to find the commands.
For example, to run tests:

    $ python3 -m pytest -vv

To run the tests in a single test file, use the `-k` option. For example, to
run all tests in `tests/quotes.pyi`:

    $ python3 -m pytest -vv -k quotes.pyi


## Making a release

`flake8-pyi` uses calendar-based versioning. For example, the first
release in January 2022 should be called 22.1.0, followed by 22.1.1.

Releasing a new version is easy:

- Make a PR that updates the version header in `CHANGELOG.md`.
- Merge the PR and wait for tests to complete.
- Draft a release using the GitHub UI. The tag name should be
  identical to the version (e.g., `22.1.0`) and the release notes
  should be copied from `CHANGELOG.md`.
- A workflow will run and automatically upload the release to PyPI.
  If it doesn't work, check the Actions tab to see what went wrong.
