# Python_DataStructure_Assignment
Project Overview
This project consists of a series of Python exercises focused on mastering core data structures: Lists, Sets, Dictionaries, and Tuples. Each script is designed to demonstrate efficiency in data manipulation, including slicing, filtering, mapping, and utilizing built-in Python functions like zip(), pop(), and set theory operations.

Key Features
The assignment covers 10 common data manipulation scenarios:

Selective Merging: Extracting elements based on index parity (odd/even) from multiple lists.

Dynamic List Modification: Removing specific elements and re-inserting them at multiple locations.

Chunking and Reversing: Segmenting data into equal parts and reversing subsets.

Frequency Analysis: Building occurrence maps (dictionaries) from raw lists.

Data Pairing: Using zip() to create relational pairs in a set.

Set Theory Applications: Finding intersections and calculating differences between datasets.

Hierarchy Validation: Determining subset and superset relationships.

Cross-Structure Filtering: Validating list elements against dictionary values.

Deduplication: Extracting unique values from complex dictionaries.

Statistical Analysis: Finding minimum and maximum values within unique tuples.

Technical Implementation
Core Methods Used
List Slicing: list[start:stop:step] for efficient data extraction.

Set Methods: .intersection(), .issubset(), and .difference_update().

Dictionary Operations: .values() and iterative frequency counting.

List Comprehensions: For concise and readable filtering.

Code Samples
Advanced Slicing:

Python

# Merging odd items of l1 and even items of l2
result = l1[1::2] + l2[0::2]
Set Intersection & Difference:

Python

# Removing common elements from the original set
common = first_set & second_set
result = first_set - common
How to Run the Assignment
Ensure you have Python 3.x installed.

Clone this repository or copy the source code.

Run the script using a terminal or IDE:

Bash

python assignment_name.py
Requirements
No external libraries required (uses Python Standard Library).

Compatible with Python 3.6 and above.

Conclusion
This assignment demonstrates a solid understanding of how to choose the right data structure for specific computational problems, prioritizing both code readability and performance.
