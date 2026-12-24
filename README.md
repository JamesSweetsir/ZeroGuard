# ZeroGuard

A spreadsheet corruption detector.

Spreadsheet imports can silently change IDs, dates and long numbers. ZeroGuard compares an original CSV with a converted one and flags the changes before the dataset is damaged.

> **Status:** in development. The features below are the goals.

## Features

- [ ] Upload an original and a converted CSV
- [ ] Choose which columns hold identifiers
- [ ] Flag removed leading zeros
- [ ] Flag changed long numbers
- [ ] Flag unintended date conversions
- [ ] Show original and converted values side by side, with row numbers
- [ ] Export a text-preserving CSV
- [ ] Demonstrate at least ten synthetic failure cases

## Setup

Requires Python 3.

```
git clone <your-repo-url>
cd zeroguard
pip install -r requirements.txt
```

## Run

```
streamlit run app.py
```

## Test

```
pytest
```

## Commands

Run these from the `zeroguard` folder.

| Command                           | What it does                   |
| --------------------------------- | ------------------------------ |
| `pip install -r requirements.txt` | Installs the required packages |
| `streamlit run app.py`            | Starts the app in your browser |
| `pytest`                          | Runs the tests                 |

Press `Ctrl+C` in the terminal to stop the app.

## Live demo

Link: _to be added_

**Use fake data only on the live demo.** Uploaded files are sent to the hosting server. To work with real data, run ZeroGuard on your own computer.

## Failure cases

| #   | Original           | Converted          | Problem                             |
| --- | ------------------ | ------------------ | ----------------------------------- |
| 1   | `00123`            | `123`              | Leading zeros removed               |
| 2   | `02134`            | `2134`             | ZIP code loses its zero             |
| 3   | `000000`           | `0`                | All-zero ID collapsed               |
| 4   | `-0042`            | `-42`              | Zeros removed from a negative value |
| 5   | `1234567890123456` | `1234567890123450` | Digits lost after the 15th          |
| 6   | `123456789012`     | `1.23457E+11`      | Scientific notation                 |
| 7   | `12E5`             | `1.20E+06`         | Code read as a number               |
| 8   | `3-4`              | `4-Mar`            | Code turned into a date             |
| 9   | `MARCH1`           | `1-Mar`            | Name turned into a date             |
| 10  | `1/2`              | `2-Jan`            | Fraction turned into a date         |

These are synthetic examples. Exact results depend on the spreadsheet program and its regional settings.

## Limitations

- Assumes both files have the same rows and columns in the same order.
- A CSV file cannot mark a column as text. Excel may convert values again when it opens an exported file, so import those columns as Text.
- Cannot recover lost data from the converted file alone. The original is needed.

## Sources

- [Keeping leading zeros and large numbers (Microsoft Support)](https://support.microsoft.com/en-gb/excel/keeping-leading-zeros-and-large-numbers)

## Team

| Name           | Contribution  |
| -------------- | ------------- |
| James Sweetsir | _to be added_ |
