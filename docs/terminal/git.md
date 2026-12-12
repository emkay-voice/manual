# git

**git** – clone, pull, status and diff over GitHub's API

## SYNOPSIS

```
git clone <github.com/owner/repo> [folder] | status | diff [file] | pull | log [-n N] | remote -v | branch
```

## DESCRIPTION

Fetches a project from GitHub – a skill, say – into a folder, and later its changes. In a browser it works through GitHub's website, so clone, status, diff and pull work, but not push.

## OPTIONS

```
git clone github.com/owner/repo – the repo's files into a folder
git status / git diff – what you've changed
git pull – the newest from GitHub, your changes kept
git log – the latest commits
Then: emkay skills load ./repo, or pip install ./repo
```

## EXAMPLES

```
git clone github.com/emkay-voice/ovos-skill-hello-example
git status
git pull
```

## SEE ALSO

[pip](pip.md), [emkay](emkay.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man git`
