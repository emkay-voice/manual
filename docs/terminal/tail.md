# tail

**tail** – the last lines (-f keeps following)

## SYNOPSIS

```
tail [-n lines] [-f] [file…]
```

## DESCRIPTION

Shows the last lines of a file. With -f it keeps showing new lines as they are added, which is how you follow a log. Ctrl+C stops it.

## OPTIONS

```
-n 20  how many lines
-f     keep following (Ctrl+C stops)
```

## EXAMPLES

```
tail -n 20 notes.txt
tail -f log.txt
```

## SEE ALSO

[head](head.md), [ologs](ologs.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man tail`
