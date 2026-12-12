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
---

## Exercise 3 – Top 3 Most Frequent Words

**Q1. Is your change in the mapper or in the reducer?**

The change was made in the **Reducer**.

The Reducer calculates the total count for each word, sorts the results by frequency in descending order, and outputs only the three most frequent words.

The Hadoop job was executed with **one reducer** (`-numReduceTasks 1`) to obtain the global top three words.

**Q2. Please provide your code on GitHub.**

The code is available in this repository:

- `mapper_ex2.py`
- `reducer_ex3.py`

**Q3. Print the MapReduce output and upload a screenshot.**

The Hadoop MapReduce job completed successfully.

Results:

| Word | Count |
|---|---:|
| the | 74279 |
| and | 42724 |
| of | 34526 |

The screenshot `exercise3_hadoop_output.png` includes the HDFS output directory listing (`hadoop fs -ls`) and the actual MapReduce results (`hadoop fs -cat`).

The sorting and selection of the top three words were implemented inside the Python Reducer, without using external sorting or filtering commands.
