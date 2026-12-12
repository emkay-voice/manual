# watch

**watch** – run a command again and again

## SYNOPSIS

```
watch [-n seconds] command…
```

## DESCRIPTION

Runs a command again and again, every 2 seconds, and shows the newest result – a way to keep an eye on something. Ctrl+C stops it.

## OPTIONS

```
-n 5  every how many seconds (2 if none)
Ctrl+C stops.
```

## EXAMPLES

```
watch -n 5 emkay status
```

## SEE ALSO

[sleep](sleep.md), [time](time.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man watch`
