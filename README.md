# Score Pulse Viz

A small Python script that fetches student test score data from a REST API, calculates the class average, and plots a bar chart using Matplotlib.

## Setup

Install `matplotlib`:

```bash
pip install -r requirements.txt
```

## How to Run

Display the chart window directly:

```bash
python main.py
```

Or export the chart straight to an image file:

```bash
python main.py --save scores_report.png
```

## Sample Output

```text
Records Fetched : 8
Average Score   : 82.12
Highest Score   : Liam (97)
```
