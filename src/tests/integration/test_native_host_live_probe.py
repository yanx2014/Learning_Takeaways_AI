"""Fixture checks for the live probe; no real subagent is called by pytest."""
import json
import subprocess
import sys
from pathlib import Path


SCRIPT = Path(__file__).with_name('native_host_live_probe.py')


def test_probe_accepts_only_matching_response():
    response = {'nonce': 'fixture', 'question_range': [1, 1], 'answer': 42}
    run = subprocess.run([sys.executable, str(SCRIPT), '--nonce', 'fixture'],
                         input=json.dumps(response) + '\n', capture_output=True, text=True)
    assert run.returncode == 0
    request, result = map(json.loads, run.stdout.splitlines())
    assert request['nonce'] == 'fixture'
    assert result == {'accepted': True, 'host_mediated': True}


def test_probe_rejects_wrong_nonce():
    response = {'nonce': 'wrong', 'question_range': [1, 1], 'answer': 42}
    run = subprocess.run([sys.executable, str(SCRIPT), '--nonce', 'fixture'],
                         input=json.dumps(response) + '\n', capture_output=True, text=True)
    assert run.returncode == 1
    assert json.loads(run.stdout.splitlines()[-1])['accepted'] is False
