"""Code generation and the attempt/expiry rules; no Discord or SMTP connection needed."""

import xaegis


def new_entry(code="123456", sent_at=1000.0):
    return {"code": code, "email": "a@example.edu", "sent_at": sent_at, "attempts": 0}


def test_codes_are_six_digits():
    code = xaegis.generate_code()
    assert len(code) == 6 and code.isdigit()


def test_right_code_passes_and_wrong_code_counts():
    entry = new_entry()
    assert xaegis.check_code(entry, "000000", 1001.0) == "wrong"
    assert entry["attempts"] == 1
    assert xaegis.check_code(entry, "123456", 1002.0) == "ok"


def test_locks_after_max_attempts():
    entry = new_entry()
    results = [xaegis.check_code(entry, "000000", 1001.0) for _ in range(xaegis.MAX_ATTEMPTS)]
    assert results[-1] == "locked"


def test_codes_expire():
    entry = new_entry(sent_at=0.0)
    assert xaegis.check_code(entry, "123456", xaegis.CODE_TTL_SECONDS + 1.0) == "expired"
