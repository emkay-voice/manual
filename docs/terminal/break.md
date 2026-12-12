# break

**break** – leave a loop

## SYNOPSIS

```
break [n]
```

## DESCRIPTION

Leaves the for or while loop it is in. break 2 leaves two.

## EXAMPLES

```
for f in *; do [ -d "$f" ] && break; done
```

## SEE ALSO

[continue](continue.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man break`
