# ologs

**ologs** – the logs (-f keeps following)

Also: `ovos-logs`

## SYNOPSIS

```
ologs [-f] [-n lines] [-l level] [word]
```

## DESCRIPTION

Shows the log: what OVOS writes about what it does, and what went wrong. -l error shows only errors, -f keeps following, and a word shows only the lines with it.

## OPTIONS

```
ologs intent – lines with a word
ologs -l error – only one level
ologs -f – keep following (Ctrl+C stops)
ologs -n 50 – how many lines
```

## EXAMPLES

```
ologs
ologs -l error
ologs -f
```

## SEE ALSO

[grep](grep.md), [tail](tail.md), [emkay](emkay.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man ologs`
