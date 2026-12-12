# Big Data – Exercise 2

**Q1: Is your change in the mapper or in the reducer?**

The change was made in the **Mapper**.

The Mapper was modified to:
- Convert all words to lowercase using `lower()`.
- Remove trailing commas and periods using `rstrip(',.')`.
- Count words in a case-insensitive manner.

The Reducer remains unchanged.

**Q2: Please provide your code on GitHub.**

The code is included in this repository:
- `mapper_ex2.py`
- `reducer_ex2.py`

**Testing:** The updated MapReduce job was executed successfully on Amazon EMR using Hadoop Streaming.
---

## Exercise 1 – Hadoop MapReduce

**Q1. How many files are there?**

There are 7 files in total: 6 output files (`part-00000` to `part-00005`) and one `_SUCCESS` file.

**Q2. Did the number of mappers change?**

No. The number of mapper tasks remained 5.

**Q3. Did the number of reducers change?**

Yes. The number of reducers increased from 1 to 6.

**Q4. Did the number of output files change? Why?**

Yes. The number of output data files increased from 1 to 6 because each reducer writes its own output partition.

**Q5. What does "Merged Map outputs" represent, and how is it calculated?**

It represents the map outputs merged by reducers during the shuffle phase.

In the first run: 5 map tasks × 1 reducer = 5 merged map outputs.

In the second run: 5 map tasks × 6 reducers = 30 merged map outputs.
