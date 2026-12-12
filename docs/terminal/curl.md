# curl

**curl** – fetch a web address

## SYNOPSIS

```
curl [-I] [-s] [-o file] [-O] url
```

## DESCRIPTION

Fetches a web address and shows what comes back. -I shows only the headers, -o saves it in a file.

## OPTIONS

```
-I            only the headers
-o file / -O  save to a file (-O: the name from the address)
-s            quiet
In Emkay the browser fetches it, so sites that don't allow that (CORS) can't be fetched.
```

## EXAMPLES

```
curl -I https://emkay.ai
curl -o page.html https://emkay.ai
```

## SEE ALSO

[wget](wget.md), [open](open.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man curl`
