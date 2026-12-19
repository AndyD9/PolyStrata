"""Make an optional Windows HIP delta from two full release archives."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from strata_control import poly_hip_delta


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("previous", type=Path)
    parser.add_argument("target", type=Path)
    parser.add_argument("--out-dir", type=Path, default=Path.cwd())
    args = parser.parse_args()
    output = args.out_dir / poly_hip_delta.asset_name(args.target.name)
    try:
        poly_hip_delta.make_delta(args.previous, args.target, output)
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f"{error}\n")
    print(f"{output} ({output.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
