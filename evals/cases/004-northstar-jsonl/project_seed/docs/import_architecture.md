# Import Architecture Notes

The supported import boundary is `ImportCoordinator`.

Reasons:

- normalization is shared across sources
- duplicate IDs are skipped consistently
- the complete file is validated before the store changes
- source-specific parsers should only produce `SourceRow`

New source formats should normally plug in before the coordinator rather than
write directly to `QuoteStore`.
