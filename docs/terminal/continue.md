# continue

**continue** – on to the loop's next turn

## SYNOPSIS

```
continue [n]
```

## DESCRIPTION

Skips the rest of this turn of a loop and goes on with the next.

## EXAMPLES

```
for i in $(seq 5); do [ $i = 3 ] && continue; echo $i; done
```

## SEE ALSO

[break](break.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man continue`
