# Other input methods

- For a shell that needs a named subset, put only variable names in `names.txt` and use `source <(secrets export --file names.txt)`.
- For a client that accepts only stdin, pipe directly: `secrets get NAME | <cmd> --token-stdin`.

Keep values out of command arguments, transcripts and files. Never echo an export or redirect it to disk. Check the client's input option before sending a value.
