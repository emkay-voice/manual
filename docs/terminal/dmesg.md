# dmesg

**dmesg** – how the machine started (-w keeps following)

## SYNOPSIS

```
dmesg [-w] [-n lines]
```

## DESCRIPTION

Shows how the machine started. In Emkay that is Python, the bundle and the skills loading, and how long each took. -w keeps following the log after it.

## OPTIONS

```
-w   keep following (Ctrl+C stops)
-n   only the last lines
```

## EXAMPLES

```
dmesg
dmesg | grep -i skill
dmesg -w
```

## SEE ALSO

[journalctl](journalctl.md), [ologs](ologs.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man dmesg`
