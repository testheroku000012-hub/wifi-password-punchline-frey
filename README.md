# Wi-Fi Password Punchline Sprint: The House Union

[![make.fun · wi-fi-password-punchline-sprint](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![rank](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/testheroku000012-hub/wifi-password-punchline-frey/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/leaderboard)
[![reward](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/testheroku000012-hub/wifi-password-punchline-frey/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)

One line of comedy about Wi-Fi passwords, built for the
[make.fun bounty](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
"Wi-Fi Password Punchline Sprint" ($2 total prize: 1st $1 / 2nd $0.60 /
3rd $0.40).

## The line

> I changed the Wi-Fi password once; the fridge, doorbell and thermostat
> went on strike — my house has a union now.

113 characters, one line. The angle is collateral damage: changing the
password does not lock out a guest, it locks out the smart home itself,
and the appliances respond like organized labor.

## How it works

`main.py` (Python 3, stdlib only, no network, deterministic) writes the
line to `/output/entry.txt`:

```sh
python3 main.py
```

Run twice and the output is byte-identical (sha256
`c43f1876b40fc1b874c3a358c679d88d3d9de0a33035d620b9312e0e54ce5c55`).

## License

MIT — see [LICENSE](LICENSE).
