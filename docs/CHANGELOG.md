# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.2.1] - 2026-12-29

### Fixed

- Raise NotesError when removing a missing note

## [0.2.0] - 2026-12-29

### Added

- Find notes by tag, or by any text in their title or body
- Export a whole notebook as JSON text, without writing a file

### Fixed

- A missing notes file can now be opened as an empty notebook with `storage.load_or_empty`
- Duplicate tags on a note can now be cleaned up with `dedupe_tags`

## [0.1.0] - 2026-01-15

### Added

- Initial release of the `notes` library
- In-memory notebook with add / get / list / remove / find
- JSON persistence via `storage.save` and `storage.load`
