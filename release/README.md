# Portable kits

Download or copy your platform's ZIP. Unzip it first; not every assistant reads ZIP files.

- [Grok Bot](openfounderschool-grok-bot.zip)
- [Claude Project](openfounderschool-claude-project.zip)
- [ChatGPT Work](openfounderschool-chatgpt-work.zip)
- [Pi](openfounderschool-pi.zip)
- [Hermes](openfounderschool-hermes.zip)

Each kit includes `SETUP.md`, a combined-text `STARTER.md`, the full curriculum, guides, templates, and local tools. First load SETUP and STARTER; then add the current week and checkpoint. You do not need to upload everything at once.

`MANIFEST.json` contains file SHA-256 hashes. [SHA256SUMS](SHA256SUMS) contains ZIP hashes. Regenerate with `python3 scripts/ofs.py pack`. Kits are created locally without network calls or provider charges.


## Verify a single download

Download the ZIP and [SHA256SUMS](SHA256SUMS) from the same repository
revision. In the download directory, run the command for your system with
the name of the ZIP you chose. Keep both files under their original names.

```sh
# macOS
shasum -a 256 openfounderschool-pi.zip

# Linux
sha256sum openfounderschool-pi.zip
```

Compare the full 64-character digest with the line for that exact filename
in SHA256SUMS. If they differ, replace the files from the same revision
before unzipping. You can verify one kit without downloading the other four.
A matching digest checks that the download matches the published checksum;
get that checksum from the project revision you intended to use.

These are manual context adaptations, not official importers, plugins, or account installations. They include no student data, passwords, books, videos, or complete transcripts. If the assistant cannot access files, paste STARTER.md and the current lesson.
