# ai-redaction-toolkit

Mask email addresses and labeled IDs before reviewing sample prompts.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Use `mask("ticket=42 for demo@example.org")` for `ticket=[ID] for [EMAIL]`. The offline baseline masks two synthetic identifiers at zero API cost. The tests also demonstrate a missed obfuscated address.

## Limitations

Pattern matching misses obfuscation, free-form names and many non-ASCII identifiers. Keep original data local, review output manually, and never rely on this utility as a privacy guarantee.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
