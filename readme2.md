# Wealth Management Portfolio Analysis and Recommendation System
2
## Deliverable 3 – Optimization and Performance Analysis
3
 
4
### Overview
5
 
6
This project expands the proof-of-concept implementation developed in Deliverable 2 by improving the performance, scalability, and memory efficiency of the system. Several optimizations were implemented and tested using larger datasets to evaluate how the application performs under increased workloads.
7
 
8
### Optimizations Implemented
9
 
10
- Replaced the Binary Search Tree (BST) with an AVL Tree
11
- Added caching for frequently accessed client records
12
- Replaced list-based portfolio storage with sets
13
- Implemented transaction retention limits for memory management
14
 
15
### Performance Testing
16
 
17
Scalability testing was performed using datasets containing up to 10,000 records.
18
 
19
#### Deliverable 2 Performance Results
20
 
21
| Dataset Size | Client Search (s) | BST Search (s) | Heap Retrieval (s) | Portfolio View (s) |
22
|-------------|------------------|---------------|-------------------|-------------------|
23
| 100 | 0.000031 | 0.000002 | 0.000002 | 0.000001 |
24
| 1,000 | 0.000429 | 0.000004 | 0.000005 | 0.000002 |
25
| 5,000 | 0.002242 | 0.000003 | 0.000005 | 0.000001 |
26
 
27
#### Deliverable 3 Performance Results
28
 
29
| Dataset Size | Client Search (s) | AVL Search (s) | Heap Retrieval (s) | Portfolio View (s) |
30
|-------------|------------------|---------------|-------------------|-------------------|
31
| 10,000 | 0.008964 | 0.000008 | 0.000005 | 0.000185 |
32
 
33
### Memory Management Results
34
 
35
```text
36
Transactions Added: 2000
37
Transactions Stored: 1000
38
Memory Limit: 1000
39
```
40
 
41
The memory test confirmed that transaction retention limits successfully controlled memory growth while preserving the most recent transaction records.
42
 
43
### How to Run
44
 
45
Run the Deliverable 2 implementation:
46
 
47
```bash
48
python wealthtool.py
49
```
50
 
51
Run the Deliverable 3 optimized implementation:
52
 
53
```bash
54
python wealthtool_v2.py
55
```
56
 
57
Run the Deliverable 2 performance tests:
58
 
59
```bash
60
python phase2_performance_test.py
61
```
62
 
63
Run the Deliverable 3 performance and scalability tests:
64
 
65
```bash
66
python performance_test.py
67
```
68
 
69
### Files
70
 
71
- `wealthtool.py` – Deliverable 2 proof-of-concept implementation
72
- `wealthtool_v2.py` – Optimized Deliverable 3 implementation
73
- `phase2_performance_test.py` – Performance testing for the Deliverable 2 implementation
74
- `performance_test.py` – Performance and scalability testing for the optimized implementation
75
- `performance_graph.png` – Graph generated from performance testing results
76
- `README.md` – Deliverable 2 documentation
77
- `README2.md` – Deliverable 3 documentation
78
 
79
### Summary
80
 
81
The optimized implementation successfully improved scalability, performance, and memory management compared to the original proof-of-concept version. Key improvements included replacing the Binary Search Tree with an AVL Tree, adding client caching, using sets for portfolio storage, and implementing transaction retention limits.
82
 
83
Performance testing demonstrated that the optimized system could efficiently process datasets containing up to 10,000 records. Additional testing confirmed that transaction retention limits successfully controlled memory growth, while comparison testing highlighted the scalability improvements achieved over the Deliverable 2 implementation.
