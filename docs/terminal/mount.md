# mount

**mount** – what is mounted; -p mounts a folder from this device

## SYNOPSIS

```
mount [-p]
```

## DESCRIPTION

Lists what is mounted, as on Linux: in Emkay your settings and data (kept in the browser), /tmp (in memory) and folders from your computer. mount -p lets you choose a real folder on your computer and shows it under /mnt – what you change there is changed in the real folder too.

## OPTIONS

```
-p, --pick   choose a folder on this device and mount it under /mnt
```

## EXAMPLES

```
mount
mount -p
ls /mnt
```

## SEE ALSO

[umount](umount.md), [myfolder](myfolder.md), [df](df.md)

---

[← The terminal's chapter](../15-terminal.md) · in the terminal: `man mount`
