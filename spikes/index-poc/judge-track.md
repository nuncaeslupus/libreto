# Judge, running-sheet pass (replaces detail-judge-groups.md)

> Written after seeing dev misses (generic examples only). Tested on dev: no gain (36 vs 39 judged), not adopted.

Work through the file one `##` section at a time, rows in chapter order. For each section keep a
running sheet in a scratch file: one line per person or thing and what the rows have said about
it so far (each item with its paragraph id). For every new row, before adding it to the sheet,
check it against what the sheet already holds: could both be true of the same person or thing at
the same time, without an explanation in the rows? If not, flag the pair (the sheet's paragraph
and the new one). Check every row, also small details (a gate of iron and later of wood, a man who
never reads and later reads every night, a count that changes, an age that does not add up). Then
add the row to the sheet and go on. Add `"group": "<heading>"` to each flag. Do not output the
sheet, only the flags.
