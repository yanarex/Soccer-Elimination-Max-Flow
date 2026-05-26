# Soccer Elimination Using Max Flow

A Python implementation of a soccer elimination algorithm using the **Ford-Fulkerson max flow algorithm**.

This project determines which teams are still mathematically able to win and which teams have already been eliminated based on their current scores and remaining matches.

---

## Project Overview

This program analyzes a soccer league table and a list of remaining matches. For each team, the program checks whether it is still possible for that team to finish with enough points to stay in championship contention.

The project uses two elimination checks:

1. A simple score-based check to see if a team can still catch the current highest score.
2. A max flow network to determine whether the remaining matches can be assigned in a way that keeps the team alive.

If the max flow cannot satisfy all remaining match outcomes, the team is marked as eliminated.

---

## Features

- Reads team names and current scores from an input file
- Reads remaining matches between teams
- Calculates each team's maximum possible final score
- Quickly eliminates teams that cannot catch the current leader
- Builds a flow network for each remaining team
- Uses the Ford-Fulkerson algorithm to compute max flow
- Separates teams into:
  - teams still challenging
  - teams that have been eliminated
- Outputs results sorted by current score

---

## Technologies Used

- Python 3
- Ford-Fulkerson Algorithm
- Max Flow
- Graph Algorithms
- Depth-First Search
- File Input/Output
- Algorithmic Problem Solving

---

## Files

| File | Description |
|---|---|
| `soccer-elimination.py` | Main Python program that performs soccer elimination analysis |
| `matches300.in` | Input file containing teams, scores, and remaining matches |
| `matches300.out` | Expected output file for the provided input |
| `README.md` | Project documentation |
| `.gitignore` | Files and folders ignored by Git |

---

## Input Format

The input file starts with the number of teams.

Each team is then listed with:

```text
Team Name
Current Score