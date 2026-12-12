# return

**return** – leave a function

## SYNOPSIS

```
return [status]
```

## DESCRIPTION

Leaves a function (or a sourced script), with an exit status if you give one.

## EXAMPLES

```
is_big() { [ $1 -gt 10 ]; return; }
```

## SEE ALSO

[exit](exit.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man return`
