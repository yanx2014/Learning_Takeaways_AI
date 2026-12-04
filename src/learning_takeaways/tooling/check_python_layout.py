"""Check tracked Python paths without inspecting excluded course contents."""
from __future__ import annotations

import subprocess
import sys


def unexpected_paths(paths: list[str]) -> list[str]:
    # Course examples are separately owned material, not first-party runtime.
    return sorted(path for path in paths if not path.startswith(('src/', 'CCDV_F_Coourse/')))


def main() -> int:
    result = subprocess.run(['git', 'ls-files', '-z', '--cached', '--', '*.py'],
                            capture_output=True, check=True)
    paths = [path for path in result.stdout.decode('utf-8').split('\0') if path]
    unexpected = unexpected_paths(paths)
    if unexpected:
        print('Tracked first-party Python outside src/:', *unexpected, sep='\n', file=sys.stderr)
        return 1
    print(f'Checked {len(paths)} tracked Python paths; course examples are excluded.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
