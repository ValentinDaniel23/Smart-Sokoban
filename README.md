# Sokoban Solvers – LRTA\* & Simulated Annealing

This project explores solving Sokoban puzzles using two AI approaches: **LRTA\*** (Learning Real-Time A\*) and **Simulated Annealing**.

⚠️ **Notes**  
The implementation contains several mistakes and inconsistencies caused by inattention. However, the **PDF documentation, explanations, and theoretical approach are correct**.  
Most likely I will not rewrite or fix the code into a fully correct version.  
Surprisingly, with the current implementation, the metrics are still **excellent and correct**.

---

## Results

### LRTA\*

#### `repeat_limit == 1`

| Test file       | Steps | Execution time |
| --------------- | ----- | -------------- |
| easy_map1       | 73    | 0.01 s         |
| easy_map2       | 9     | 0.00 s         |
| hard_map1       | 140   | 0.59 s         |
| hard_map2       | 51    | 0.66 s         |
| large_map1      | 85    | 0.15 s         |
| large_map2      | 148   | 9.03 s         |
| medium_map1     | 78    | 0.10 s         |
| medium_map2     | 68    | 1.31 s         |
| super_hard_map1 | 135   | 12.32 s        |

#### `repeat_limit == 5000`

| Test file       | Steps | Execution time |
| --------------- | ----- | -------------- |
| easy_map1       | 19    | 5.09 s         |
| easy_map2       | 9     | 3.63 s         |
| hard_map1       | 31    | 18.04 s        |
| hard_map2       | 38    | 19.61 s        |
| large_map1      | 29    | 14.91 s        |
| large_map2      | 40    | 104.71 s       |
| medium_map1     | 21    | 10.50 s        |
| medium_map2     | 32    | 19.33 s        |
| super_hard_map1 | 53    | 191.39 s       |

---

### Simulated Annealing

| Test file       | Steps | Execution time |
| --------------- | ----- | -------------- |
| easy_map1       | 19    | 0.01 s         |
| easy_map2       | 11    | 0.01 s         |
| hard_map1       | 44    | 0.10 s         |
| hard_map2       | 39    | 0.03 s         |
| large_map1      | 49    | 1.03 s         |
| large_map2      | 134   | 2.84 s         |
| medium_map1     | 42    | 0.23 s         |
| medium_map2     | 77    | 0.54 s         |
| super_hard_map1 | 82    | 0.81 s         |
