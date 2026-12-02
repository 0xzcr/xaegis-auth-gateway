# xaegis-auth-gateway

A Discord bot (discord.py) that gates a server role behind email verification: a member proves they own an address on an allowed domain (for example a college domain) and the bot assigns the role. It was built for the GDG On Campus VIT-AP server.

## How it works

1. A member types `!verify` in the server; the bot continues in DMs.
2. They send an email address. The bot checks the domain against `ALLOWED_DOMAIN` and emails a 6-digit code over SMTP (sent off the event loop).
3. They reply with the code. On a match, the bot assigns `ROLE_NAME` in `GUILD_ID`.

Codes come from `secrets`, are compared in constant time, expire after 10 minutes and lock after 5 wrong attempts, so a code can't be brute-forced over DMs.

## Run it

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt pytest
cp .env.example .env            # fill in the values below
.venv/bin/python xaegis.py
.venv/bin/python -m pytest -q   # code generation, attempts and expiry; no Discord needed
.venv/bin/python send_test_email.py   # checks the SMTP settings (sends to TEST_TO)
```

| Variable | Meaning |
|---|---|
| `DISCORD_TOKEN` | bot token (enable the Members and Message Content intents) |
| `ALLOWED_DOMAIN` | e.g. `vitapstudent.ac.in` |
| `GUILD_ID` | numeric server id |
| `ROLE_NAME` | role to assign; must exist and sit below the bot's role |
| `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS`, `FROM_EMAIL` | outgoing mail (STARTTLS) |
| `TEST_TO` | optional; recipient for `send_test_email.py` |

Pending codes live in memory, so a restart clears them and members re-send their email.
