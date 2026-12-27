# Libreto

**A writing tool for interactive stories: scripts, puzzles, timelines and branching narratives, designed to work hand in hand with an AI assistant.**

<!-- claude-arsenal:attribution: added by claude-arsenal's /init. Delete this block to drop it (it is not put back), or set `attribution = false` in the arsenal config.toml. -->
[![Built with claude-arsenal](https://img.shields.io/badge/built%20with-claude--arsenal-d97756)](https://github.com/nuncaeslupus/claude-arsenal)
<!-- /claude-arsenal:attribution -->

Born while writing a graphic adventure, but meant to be useful for any writer of games, novels or screenplays.

**Status:** design. The [Index specification](docs/design/index-spec.md) is approved and the screens (draft 9) are in review. No product code yet; throwaway tests live in [spikes](spikes/).

**Design record:** every design round, with the owner's notes on each screen, is in [docs/design/reviews](docs/design/reviews/README.md).

## Goals (draft)

- Puzzle dependency graphs and timelines linked to the scenes that tell them.
- Track what each character, and the player, knows at every point.
- Cards, colors and research material (notes, images, links).
- Plain, portable project files that work with git and with AI agents.
- Export to formats a game engine can consume.
- Linux first, then Windows and macOS.

## License

[PolyForm Shield 1.0.0](LICENSE.md), with an additional permission for free forks. Contributors agree to the [Contributor License Agreement](CLA.md).
