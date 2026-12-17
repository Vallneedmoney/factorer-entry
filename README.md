# Crack 128 Big Numbers: Fastest Python Factorer

[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/Vallneedmoney/factorer-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/Vallneedmoney/factorer-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Entry for the make.fun bounty `u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb`.

`main.py` reads the single file in `/input`, factors each integer (2 to
2^62 - 1) into sorted prime factors with multiplicity, and writes the
answers to the matching file in `/output`.

Method: small factors below 1000 are stripped with one gcd against their
primorial; perfect squares and cubes are caught with exact integer roots;
primality is decided by deterministic Miller-Rabin for numbers below 2^64
(the seven-base set, with smaller proven base sets below their thresholds);
remaining composites are split with Pollard-Brent using batched gcd.
Duplicate inputs are cached. The program is deterministic.
