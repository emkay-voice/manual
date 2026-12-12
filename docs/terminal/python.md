# python

**python** – a Python prompt in the OVOS that is running

Also: `python3`

## SYNOPSIS

```
python [-c "code" | file.py [args…]]
```

## DESCRIPTION

A Python prompt inside the assistant that is running. You can try a line of code and see the answer at once. bus, config and skills are ready to use.

## OPTIONS

```
python                    a prompt (Ctrl+D leaves)
python -c "print(1+1)"    run once
python script.py          run a file
Ready: bus, Message, config, skills, host.
```

## EXAMPLES

```
python
python -c "print(2 + 2)"
python my-script.py
```

## SEE ALSO

[bus](bus.md), [ovos-config](ovos-config.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man python`
