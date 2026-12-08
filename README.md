# HackerRank 3rd Semester Portfolio

Solutions to five mandatory HackerRank challenges for the third-semester
algorithmic problem-solving activity. Each folder contains a standalone Python
3 program that reads from standard input and writes to standard output.

## HackerRank profile and evidence

- **Public HackerRank profile:** Add your profile URL here.
- **Accepted submissions:** Add screenshots of the accepted submissions here.
- **Skill badge:** Add a screenshot of your earned 3-star (or higher) badge here.

Evidence is intentionally left for the student to provide; no profile, badge, or
accepted-submission claim is made by this repository.

## Solutions and complexity

| Problem | Time complexity | Auxiliary space |
|---|---:|---:|
| Diagonal Difference | O(n²) including matrix input; O(n) to sum diagonals | O(1) |
| Dynamic Array | O(N + Q) amortized | O(N) for the sequences |
| Time Conversion | O(1) | O(1) |
| Compare the Triplets | O(1) | O(1) |
| Sparse Arrays | O(N + Q) expected | O(U), where U is the number of unique strings |

For Diagonal Difference, matrix rows are read and processed one at a time, so
the program does not store the full matrix. Dynamic Array's sequence storage is
O(N) in total over appended elements. Sparse Arrays stores the frequency map
and reads each query as it is processed.

## Run a solution

From the repository root, for example:

```text
python Diagonal-Difference/solution.py
```

Provide input in the format specified by the corresponding HackerRank problem.
