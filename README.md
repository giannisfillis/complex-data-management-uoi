# Complex Data Management - Academic Year 2025-2026

[![Course](https://img.shields.io/badge/Course-Complex_Data_Management-blue.svg)]()
[![Institution](https://img.shields.io/badge/Institution-University_of_Ioannina-red.svg)]()
[![Language](https://img.shields.io/badge/Language-Python-orange.svg)]()

This repository contains the programming assignments and final reports for the Complex Data Management (ΜΥΕ041 - ΠΛΕ081) course at the University of Ioannina, Department of Computer Engineering & Informatics. 

The algorithms and data structures were implemented natively in **Python**.

**Team Member:**
* Ioannis Fillis, AM: 5380

---

## 📖 Table of Contents
1. [Project 1: Histograms and Join Evaluation Algorithms](#project-1-histograms-and-join-evaluation-algorithms)
2. [Project 2: Spatial Data Indexing (R-Trees)](#project-2-spatial-data-indexing-r-trees)
3. [Project 3: Similarity Search for Multidimensional Vectors](#project-3-similarity-search-for-multidimensional-vectors)
4. [Compilation and Execution](#compilation-and-execution)

---

## 📊 Project 1: Histograms and Join Evaluation Algorithms

### Overview
The first assignment involves creating histograms for approximate query evaluation and implementing algorithms for evaluating complex queries involving joins.

### Dataset
* **Histograms:** Internet usage dataset containing an `Age` attribute.
* **Joins:** Airports (`airports.dat`) and routes (`routes.dat`) datasets.

### Implementation Details
* **Histograms:** Constructed equi-width and equi-depth histograms with 10 bins to estimate the number of tuples falling within specific age intervals.
* **Join Operators:** Implemented `Semijoin` and `Anti-semijoin` relational algebra operators using both Sorting (Sort-Merge) and Hashing methods.
* **Advanced Joins:** Developed a pipelined merge join to avoid storing intermediate results, as well as a concurrent 3-way sort-merge join.

### Key Findings
* The equi-width histogram generally outperformed the equi-depth histogram in terms of average estimation error.
* Equi-depth histograms performed better in high-density intervals (e.g., ages 19-22) but suffered significant errors in sparse upper-bound intervals due to the underlying uniform distribution assumption.

---

## 🌍 Project 2: Spatial Data Indexing (R-Trees)

### Overview
The second assignment focuses on developing indexing and search techniques for spatial data using R-trees stored in main memory.

### Dataset
* A real-world dataset containing the 2D coordinates of 51,970 restaurants in Beijing.

### Implementation Details
* **Tree Construction:** Implemented the Sort-Tile-Recursive (STR) algorithm to perform bottom-up bulk loading of the R-tree.
* Nodes have a maximum capacity of 1024 bytes, allowing up to 51 records per leaf node and 28 records per internal node, while maintaining a minimum fill factor of 40%.
* **Spatial Queries:** 
  * Evaluated Window Range Queries and Distance Range Queries.
  * Implemented k-Nearest Neighbors (kNN) queries using a Best-First Search algorithm with a priority queue, utilizing Euclidean distance as the primary metric.

---

## 🔍 Project 3: Similarity Search for Multidimensional Vectors

### Overview
The final project involves implementing and evaluating methods for similarity search on dense multidimensional data.

### Dataset
* A synthetic dataset containing 10,000 vectors, each with 10 dimensions.

### Implementation Details
* **Pivots & iDistance:** Selected reference points (pivots) and mapped the multidimensional data to a 1D space using the iDistance technique.
* **Query Evaluation:** Implemented three distinct approaches for both Range Similarity Queries and kNN Queries:
  1. Naive (Linear Scan).
  2. Pivot-based approach utilizing the triangular inequality for pruning.
  3. iDistance-based approach using binary search.

### Key Findings
* **Range Queries:** For small search radii, the Pivot-based and iDistance methods showed excellent performance as their filters aggressively pruned the dataset, significantly reducing computation time compared to the Naive approach.
* **kNN Queries:** The Pivot-based method resulted in the fewest distance computations but occasionally required more total execution time than iDistance due to the overhead of evaluating triangular inequalities across multiple pivots.

---

## 🚀 Compilation and Execution

The programs are written in Python and can be executed directly via the terminal. No external high-level data libraries (like pandas) are required.

### Project 1: Histograms and Join Evaluation Algorithms
```bash
# Part 1.2: Estimate histogram queries (e.g., range 20 to 38)
python3 estimate_hist.py 20 38

# Part 2.1: Run Semijoin and Anti-semijoin evaluations
python3 part2_1.py

# Part 2.2: Run join evaluation with filtering (e.g., aircraft type 737)
python3 part2_2.py 737

# Part 2.3: Run Pipelined Merge Join and Three-Way Merge Join
python3 part2_3.py
```

### Project 2: Spatial Data Indexing (R-Trees)
```bash
# Part 1: Build the R-tree (e.g., using Beijing_restaurants.txt)
python3 rtree_builder.py <input_file> <output_file>

# Part 2: Run spatial queries (query types: window, distance, knn)
python3 part2.py <query_type> <rtree.csv> <queries.txt> [k]
```

### Project 3: Similarity Search for Multidimensional Vectors
```bash
# Part 1: Load data and calculate pivots
python3 meros1.py

# Part 2: Calculate iDistance arrays
python3 meros2.py

# Part 3: Evaluate range queries (e.g., 10 pivots, epsilon = 0.2)
python3 meros3.py 10 0.2

# Part 4: Evaluate kNN queries (e.g., 10 pivots, k = 5)
python3 meros4.py 10 5
```
