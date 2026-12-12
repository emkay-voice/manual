# ovos-config

**ovos-config** – show, get, set or check the settings

## SYNOPSIS

```
ovos-config show [--section name] | get key | set key value | check [file …]
```

## DESCRIPTION

Reads and changes OVOS' settings. get shows one, set changes one – in your own settings, so it can always be undone. check finds a missing comma or quote, and says where.

## OPTIONS

```
show            all settings (--section for one part)
get lang        one setting
set lang da-dk  change a setting (in your own settings)
check           are the settings files valid? (or: check <file>)
```

## EXAMPLES

```
ovos-config show
ovos-config get lang
ovos-config set lang da-dk
```

## SEE ALSO

[jq](jq.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man ovos-config`
