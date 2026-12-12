# tr

**tr** – swap or delete characters

## SYNOPSIS

```
tr [-d] [-s] set1 [set2]
```

## DESCRIPTION

Swaps characters for others, or deletes them: tr a-z A-Z turns small letters into capitals.

## OPTIONS

```
a-z A-Z  change a-z into A-Z
-d       delete these characters
-s       squeeze repeats into one
```

## EXAMPLES

```
echo hello | tr a-z A-Z
```

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man tr`
