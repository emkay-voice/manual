# local

**local** – a variable in a function

## SYNOPSIS

```
local NAME=value
```

## DESCRIPTION

Sets a variable in a function: local name=value.

## EXAMPLES

```
greet() { local who=$1; echo "hi $who"; }
```

## SEE ALSO

[export](export.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man local`
