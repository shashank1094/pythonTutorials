# Pandas

https://www.geeksforgeeks.org/pandas/pandas-cheat-sheet/

---

# Apache Parquet

Apache Parquet is an open-source columnar storage format that addresses big data processing challenges. Unlike traditional row-based storage, it organizes data into columns. This structure allows you to read only the necessary columns, making data queries faster and reducing resource consumption.

For example, in Amazon S3, a typical workflow might involve using AWS Glue to catalog Parquet files and Amazon Athena to run SQL queries without loading data into a database.

https://www.datacamp.com/tutorial/apache-parquet

![img.png](img.png)

### Row groups

A row group contains multiple rows but stores data column-wise for efficient reading.
Example: A dataset with 1 million rows might be split into 10 groups of 100,000 rows each.

### Column chunks

Within each row group, data is separated by columns.
This design allows columnar pruning, where we can read only the relevant columns instead of scanning the entire file.

### Pages

Each column chunk is further split into pages to optimize memory usage.
Pages are typically compressed, reducing storage costs.

### Footer (metadata)

The footer at the end of a Parquet file stores index information:
Schema: Defines data types and column names.
Row group offsets: Helps locate specific data quickly.
Statistics: Min/max values to enable predicate pushdown (filtering at the storage level).


