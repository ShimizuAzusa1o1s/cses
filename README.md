# CSES solutions

My solutions and notes for the [CSES Problem Set](https://cses.fi/problemset/).
The notes also appear on my website at <https://shimizuazusa1o1s.github.io/notes/cses/>.

## Layout

```
<category-folder>/<NN>-<slug>/
├── problem.md     Problem statement. The first line is "# ... - <CSES task title>".
├── notes.md       Optional. My approach, shown as "Approach" on the website.
└── solution.py    Solution code. .py, .cpp, .cc, .c, .java, .rs, and .go work.
```

- The website finds the CSES task by the title after the last ` - ` in the first line of
  `problem.md`. So keep that title the same as on CSES.
- The website skips a problem folder until it has a non-empty `problem.md` and a
  `solution.*` file.
- Put display math between `$$` lines with blank lines around them. Otherwise the formula
  renders inline.

## Website sync

A push to `main` runs `.github/workflows/notify-site.yml`. The workflow sends a
`repository_dispatch` event, and the website repository then rebuilds and deploys.

The workflow needs the secret `SITE_DISPATCH_TOKEN`. It is a fine-grained personal access
token with **Contents: Read and write** on `ShimizuAzusa1o1s.github.io` only.

## Environment

`cses/` is a local Python virtual environment, and git ignores it.

```bash
# Create the environment
uv venv cses
# Run a solution with a sample input
cses/bin/python introductory-problem/01-weird-algorithm/solution.py <<< 3
```
