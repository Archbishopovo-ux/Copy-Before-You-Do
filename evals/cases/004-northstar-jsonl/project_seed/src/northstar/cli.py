from __future__ import annotations

import argparse
from pathlib import Path

from .errors import ImportFailure
from .importer import ImportCoordinator
from .sources.csv_source import iter_csv_rows
from .store import QuoteStore


def run_import(input_path: str | Path, store_path: str | Path) -> str:
    input_path = Path(input_path)
    if input_path.suffix.lower() != ".csv":
        raise ImportFailure(f"unsupported input type: {input_path.suffix or '<none>'}")

    coordinator = ImportCoordinator(QuoteStore(store_path))
    summary = coordinator.import_rows(iter_csv_rows(input_path), source_name=input_path.name)
    return f"imported={summary.imported} skipped={summary.skipped}"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="northstar")
    subcommands = parser.add_subparsers(dest="command", required=True)

    import_parser = subcommands.add_parser("import")
    import_parser.add_argument("input_path")
    import_parser.add_argument("--store", required=True)

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "import":
            print(run_import(args.input_path, args.store))
            return 0
    except ImportFailure as exc:
        print(f"error: {exc}")
        return 2
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
