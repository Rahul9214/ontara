"""Calculate potential supplier exposure locally, without cloud credentials."""

import argparse
from dataclasses import asdict
from json import dumps

from ontara_app.impact import supplier_exposure
from scripts.generate_synthetic_data import build_dataset


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("supplier_id", help="Synthetic supplier identifier, e.g. SUP-003")
    args = parser.parse_args()
    try:
        exposure = supplier_exposure(build_dataset(), args.supplier_id.upper())
    except ValueError as exc:
        parser.error(str(exc))
    print(dumps(asdict(exposure), indent=2, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
