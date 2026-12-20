# Contributing

Use a feature branch and a pull request. Run `python3 -m unittest discover -s tests -v`. Use fictional examples. For new workflows include a valid object contract, meaningful safeguards, failure cases and verified provenance. Preserve all licenses and notices, and do not bundle upstream material without review. Do not label a module verified solely because its prompt compiles.

## Native distribution changes

Review every changed Skill reference before adding it. Update the reviewed native
resource lock as a separate, inspectable change: it maps each allowed path to the
SHA-256 of exact UTF-8 bytes. Exclude scratch notes, fixtures, unknown rights,
connector URLs and secrets. Verify both whole and selected archives, the local
SDK smoke, and the synthetic test matrix. Do not equate packaging with installation.
