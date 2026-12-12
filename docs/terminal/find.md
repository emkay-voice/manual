# find

**find** – find files by name

## SYNOPSIS

```
find [path…] [-name pattern] [-type f|d]
```

## DESCRIPTION

Looks for files and folders by name, through all the folders below where you start. * stands for anything, so '*.dialog' finds every .dialog file.

## OPTIONS

```
-name '*.py'  names like this
-type f|d     f files, d folders
```

## EXAMPLES

```
find . -name '*.dialog'
find /opt/emkay/skills -type d -name locale
```

## SEE ALSO

[grep](grep.md), [ls](ls.md), [tree](tree.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man find`
