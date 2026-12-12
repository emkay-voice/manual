# grep

**grep** – lines with a word or pattern

## SYNOPSIS

```
grep [-ivncrlF] pattern [file…]
```

## DESCRIPTION

Finds the lines that contain a word, in one file or many. Very handy with a pipe: ologs | grep error shows only the lines about errors.

## OPTIONS

```
-i  ignore upper and lower case
-v  the lines that don't match
-c  only count them
-r  through folders too
-l  only the file names
-n  line numbers
-F  plain text, not a pattern
```

## EXAMPLES

```
grep hello *.dialog
grep -ri weather /opt/emkay/skills
ologs | grep -i error
```

## SEE ALSO

[find](find.md), [ologs](ologs.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man grep`
