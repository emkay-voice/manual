# uniq

**uniq** – drop repeated lines (-c counts)

## SYNOPSIS

```
uniq [-c] [-d] [file]
```

## DESCRIPTION

Removes lines that repeat right after each other. With -c it counts them. Sort first, so the same lines end up together.

## OPTIONS

```
-c  count them
-d  only the repeated ones
Only lines next to each other count – sort first.
```

## EXAMPLES

```
sort words.txt | uniq -c
```

## SEE ALSO

[sort](sort.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man uniq`
