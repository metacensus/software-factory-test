# software-factory-test

A small codebase and one open issue, for testing a coding agent end to end: the agent takes the issue, changes the code, and leaves the tests passing.

`tally.py` counts the words in a text and prints the most common:

```console
$ echo "a rose is a rose" | python3 tally.py 2
a 2
rose 2
```

`make test` runs the tests with Python 3 alone. One fails until the open issue is done.

## License

Copyright MetaCensus. [AGPL-3.0-only](LICENSE).
