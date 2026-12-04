"""One-shot, explicitly host-mediated native-subagent transport probe.

The Python process prints a request to stdout and waits for one JSON response
on stdin. The surrounding host must relay it to an actual native subagent;
this program has no access to the host's agent tools by itself.
"""
from __future__ import annotations

import argparse
import json
import secrets
import sys


def request(nonce: str) -> dict:
    return {'type': 'native_subagent_probe', 'nonce': nonce, 'question_range': [1, 1],
            'question': 'What is 17 + 25?'}


def validate(value: object, nonce: str) -> bool:
    return value == {'nonce': nonce, 'question_range': [1, 1], 'answer': 42}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--nonce', default=None, help='Test identifier; random by default')
    args = parser.parse_args(argv)
    nonce = args.nonce or secrets.token_hex(16)
    print(json.dumps(request(nonce)), flush=True)
    try:
        response = json.loads(sys.stdin.readline())
        accepted = validate(response, nonce)
    except (ValueError, EOFError):
        accepted = False
    print(json.dumps({'accepted': accepted, 'host_mediated': True}), flush=True)
    return 0 if accepted else 1


if __name__ == '__main__':
    raise SystemExit(main())
