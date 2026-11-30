# `notes list` crashes when a note file is empty

Status: ready-for-agent
Created: 2026-09-01

An empty `.md` file in `~/.notes` makes `notes list` raise `IndexError` while it reads the first line as the title.
