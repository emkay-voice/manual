# sort

**sort** – sort lines

## SYNOPSIS

```
sort [-r] [-n] [-u] [file…]
```

## DESCRIPTION

Puts lines in order, A to Z. -r turns it around, -n sorts by number.

## OPTIONS

```
-r  backwards
-n  by number
-u  each line once
```

## EXAMPLES

```
sort names.txt
ls | sort -r
sort -n numbers.txt
```

## SEE ALSO

[uniq](uniq.md), [cut](cut.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man sort`
