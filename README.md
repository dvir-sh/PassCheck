# PassCheck

[![CI/CD](https://github.com/dvir-sh/PassCheck/actions/workflows/ci-cd.yml/badge.svg?branch=main)](https://github.com/dvir-sh/PassCheck/actions/workflows/ci-cd.yml)

A small Python project that checks a password's strength using zxcvbn.
It gives the user a strength score, estimated cracking time and suggestions for improving the password.

## Setup and usage

Requires Python 3.12.

    pip install -r requirements.txt
    python -m app.main

## Tests

    pip install -r requirements.txt -r requirements-dev.txt
    python -m pytest

## CI

The pipeline runs for every push to main and has dependency installation, linting with Ruff and unit tests with code coverage.