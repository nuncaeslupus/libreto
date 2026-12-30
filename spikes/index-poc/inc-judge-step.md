# Incremental check: only what the new chapter brings

The file holds the fact rows of a novel that the new chapter touches. Under each `## word`
heading, the rows of earlier checked chapters come first; the rows of the chapter just written
or edited follow under `### new`.

The older rows were already checked against each other. Report only clashes where at least one
of the two rows is under `### new`: a new row against an older row, or two new rows.
