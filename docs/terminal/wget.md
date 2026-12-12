# wget

**wget** – download a file

## SYNOPSIS

```
wget [-O file] [-q] url
```

## DESCRIPTION

Downloads a file from a web address into the folder you are in.

## OPTIONS

```
-O file  save as (- writes it out)
-q       quiet
In Emkay the browser fetches it, so sites that don't allow that (CORS) can't be fetched.
```

## EXAMPLES

```
wget https://emkay.ai/icon.png
```

## SEE ALSO

[curl](curl.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man wget`
