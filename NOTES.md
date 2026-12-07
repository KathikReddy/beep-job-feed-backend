
# Development Notes

- City aliases were case-sensitive; fixed using lowercase normalization.
- Experience parsing used the last number instead of the minimum.
- Duplicate detection now ignores case and normalizes cities.
- Added search with city, role and fresher filters.
- Added newest-first sorting and a FastAPI GET /jobs endpoint.
- Discarded duplicate listings, retaining the first occurrence.
- All three original tests pass without modification.
- Used ChatGPT for coding assistance and debugging.
