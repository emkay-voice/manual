# seq

**seq** – count: seq 5, seq 2 10, seq 0 5 100

## SYNOPSIS

```
seq [first [step]] last
```

## DESCRIPTION

Writes numbers, one per line: seq 5 counts to 5, seq 2 10 from 2 to 10, seq 0 5 100 in steps of 5. Good in for loops.

## EXAMPLES

```
seq 5
for i in $(seq 1 3); do echo $i; done
```

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man seq`
