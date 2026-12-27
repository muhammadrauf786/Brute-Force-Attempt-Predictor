# Brute Force Attempt Predictor: Failed Login Counter, Honest Limits

A small Python counter that reads an authentication log, counts failed logins per IPv4 address, and optionally asks a model to label addresses over a threshold as user error or brute force. It is a teaching example, not production brute force protection: it does not predict, ban, throttle, or alert.

Full write-up: https://muhammadrauf.com/brute-force-detector-python-failed-login-analysis/

## Honest scope, read first

Checked on 2026-12-27 with synthetic logs, a captured prompt, and fake model replies, no live model call. Timestamps and usernames are never parsed, so there is no time window: six failures across six days cross the threshold exactly like six in one minute. Successful logins are invisible, so a failure burst ending in a login is never highlighted. One hundred addresses with four failures each produce an empty report, so distributed guessing and password spraying are invisible. Lowercase failed wording and IPv6 sources never match, and an invalid address such as 999.999.999.999 is counted. The mask option masks the prompt heading and report, but the first fifteen raw log lines in the prompt still contain the full address and username, and the console prints the unmasked address. The model reply schema is unvalidated, banners print before JSON, and findings exit with code zero.

## Features

- Failed login counting per IPv4 address from sshd style logs
- Configurable threshold, five by default
- Optional model label, user error or brute force, graceful fallback without library or key
- Optional address masking in the report, see the honest scope above
- JSON report after console banners
- One unit test covering address masking

## Installation

```bash
git clone https://github.com/muhammadrauf786/Brute-Force-Attempt-Predictor.git
cd Brute-Force-Attempt-Predictor
pip install -r requirements.txt
python src/brute_force_predictor.py --log auth.log --threshold 5
```

Python 3.9 or newer. Log lines must contain Failed or failure and a from address in dotted IPv4 form. Set OPENAI_API_KEY only if you want the model label.

## What real protection looks like

1. Check for unknown successful logins first, before tuning detection.
2. Key only SSH with password authentication disabled, so guessing has no surface.
3. Fail2ban or equivalent: retry count inside a find time window, temporary ban, ignore list for your own addresses.
4. Application rate limits per address and per account, progressive delays, temporary lockouts that cannot lock out legitimate users permanently.
5. MFA for administrators first, passkeys where supported.
6. Population monitoring: failure volume against baseline, distinct usernames per source, failures per account across sources, success after failure.

## Testing

```bash
python -m unittest discover -s tests -v
```

One test passes. Needed coverage: window boundaries, distributed sources, spraying, IPv6, invalid addresses, masking redaction of raw lines, success after failure, and model failure replies.

## Limitations

- No timestamps, window, cadence, baseline, or per account counting
- Distributed guessing and password spraying invisible
- Masking does not redact raw log lines sent to the model or console output
- No ban, throttle, alert, risk score, or prediction of any kind
- Findings exit zero, banners break JSON parsing, model reply schema unvalidated, hardcoded model, unpinned dependency

## Contributing

See CONTRIBUTING.md. Windows, redaction, and response come before new labels.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
