# cut

**cut** – pick columns

## SYNOPSIS

```
cut -d sep -f fields | -c chars [file…]
```

## DESCRIPTION

Takes out a part of each line – say the first column of a file where the values are separated by commas.

## OPTIONS

```
-d ,             the separator (tab if none)
-f 1,3 / -f 2-4  which fields
-c 1-5           which characters
```

## EXAMPLES

```
cut -d , -f 1 people.csv
```

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man cut`
