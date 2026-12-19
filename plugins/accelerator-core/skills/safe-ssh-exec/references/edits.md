# Guarded remote file edits

Use the skill's `SSH` array, quoting helper and per-write approval rules. Require GNU file utilities on the host.
Do not pull secret files into chat or overwrite them from a local copy. Reject paths containing a single quote or newline.

Resolve symlinks before editing. Use a private temporary directory and stop on any failure.

```bash
p='<path>'; L=$(mktemp -d)
p=$("${SSH[@]}" -- <host> "readlink -f -- $(q "$p")")
"${SSH[@]}" -- <host> "cat -- $(q "$p")" >"$L/f"; before=$(sha256sum <"$L/f" | cut -d' ' -f1)
```

Edit the local copy and show the diff. Confirm each remote write separately before running it.
Use a random temporary name beside the target to avoid planted symlinks.

```bash
t=$("${SSH[@]}" -- <host> "mktemp -- $(q "$p").XXXXXX")
"${SSH[@]}" -- <host> "cat >$(q "$t")" <"$L/f"
{ printf 'p=%q t=%q b=%q\n' "$p" "$t" "$before"; cat <<'EOF'; } | "${SSH[@]}" -- <host> 'bash -l -s'
[ "${#b}" = 64 ] && [ -s "$t" ] || { rm -f -- "$t"; exit 4; }
[ "$(sha256sum -- "$p" | cut -d' ' -f1)" = "$b" ] || { rm -f -- "$t"; echo "changed since the pull" >&2; exit 3; }
cp -a -- "$p" "$t.bak" && chmod --reference="$p" -- "$t" && chown --reference="$p" -- "$t" && mv -f -- "$t" "$p" || { rm -f -- "$t" "$t.bak"; exit 5; }
echo "backup: $t.bak"
EOF
```

The checksum narrows the race; it is not a lock. The rename preserves mode and owner, not hard links, ACLs or xattrs. If those matter, stop and agree on an in-place edit instead.
Verify the change before requesting a restart. Clean up only the private files created for this edit.
