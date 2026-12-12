# uname

**uname** – what it runs on (-a: everything)

## SYNOPSIS

```
uname [-asnrvmo]
```

## DESCRIPTION

Says what the assistant runs on – the system, the name of the machine and which kind of machine. uname -a says it all at once.

## OPTIONS

```
-a   everything
-s -n -r -v -m -o   the system, the name, its release, its version, the machine, the operating system
```

## EXAMPLES

```
uname
uname -a
cat /etc/os-release
```

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man uname`
