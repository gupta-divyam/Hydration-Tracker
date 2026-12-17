# Hydration Tracker

A terminal program for logging daily water intake in millilitres and reviewing the last seven days.

```sh
python3 hydration_report.py
```

Set a daily target, log drinks and check daily totals with progress bars. The weekly report shows average intake, days on target and the longest goal streak when applicable.

Data is saved in `hydration_history.json`. Missing days count as zero, and the current target applies to the entire report. The initial 2,000 ml target is a configurable default, not a medical recommendation.

Python 3 standard library only. Developed with AI assistance.
