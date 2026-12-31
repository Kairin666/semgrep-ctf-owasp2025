"""Minimal regression fixture covering OWASP 2025 Python rules."""

import hashlib
import os
import pickle
import random
import subprocess
import yaml


def bad_examples(request, cur, raw_yaml, token_bytes, host, name):
    # ruleid: owasp2025-a05-py-sqli-format
    cur.execute(f"SELECT * FROM users WHERE name = '{name}'")

    # ruleid: owasp2025-a05-py-cmdi-shell-true
    subprocess.run(f"ping -c 1 {host}", shell=True)

    # ruleid: owasp2025-a08-py-pickle-load
    pickle.loads(token_bytes)

    # ruleid: owasp2025-a08-py-yaml-unsafe-load
    yaml.load(raw_yaml, Loader=yaml.Loader)

    # ruleid: owasp2025-a04-py-weak-hash
    hashlib.md5(name.encode())

    # ruleid: owasp2025-a04-py-insecure-random
    random.randint(100000, 999999)

    # ruleid: owasp2025-a05-py-cmdi-shell-true
    os.system(f"echo {host}")


def good_examples(cur, raw_yaml, host, name):
    import json
    import secrets

    # ok: owasp2025-a05-py-sqli-format
    cur.execute("SELECT * FROM users WHERE name = %s", (name,))

    # ok: owasp2025-a05-py-cmdi-shell-true
    subprocess.run(["ping", "-c", "1", "--", host], shell=False, check=True)

    # ok: owasp2025-a08-py-pickle-load
    json.loads('{"safe": true}')

    # ok: owasp2025-a08-py-yaml-unsafe-load
    yaml.safe_load(raw_yaml)

    # ok: owasp2025-a04-py-weak-hash
    hashlib.sha256(name.encode())

    # ok: owasp2025-a04-py-insecure-random
    secrets.token_urlsafe(32)
