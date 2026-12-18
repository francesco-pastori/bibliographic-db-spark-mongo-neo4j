"""Adapted from report section 2.4.3. Run with spark-submit analytics.py."""
from pyspark.sql import SparkSession, functions as F


def largest_issues(articles, issues):
    """Q4, PDF p. 88. Rank the largest issues first."""
    return (articles.groupBy("JournalNumber_ID").count()
            .join(issues.select("JournalNumber_ID", "Title"), "JournalNumber_ID")
            .orderBy(F.desc("count"), "JournalNumber_ID").limit(10))


def frequent_hosts(editions):
    """Q6, PDF p. 91. Count editions entirely inside the date window."""
    return (editions.filter((F.col("Start_date") >= "2010-01-01") &
                            (F.col("End_date") <= "2020-12-31"))
            .groupBy("Country").count().filter(F.col("count") >= 4)
            .orderBy(F.desc("count"), "Country"))


def two_proceedings(editions, books):
    """Q9, PDF p. 95. Each book row represents one proceedings volume."""
    selected = editions.filter(F.col("Start_date").between("1999-01-01", "2010-12-31"))
    return (selected.join(books, selected.Conference_ID == books.ConferenceEdition_ID)
            .groupBy("Conference_ID", "Name", "Start_date", "End_date")
            .count().filter(F.col("count") == 2).orderBy("Conference_ID"))


if __name__ == "__main__":
    spark = SparkSession.builder.appName("Bibliographic examples").getOrCreate()
    try:
        # Synthetic rows for a local smoke test, separate from the report dataset.
        articles = spark.createDataFrame([(1,), (1,), (2,)], ["JournalNumber_ID"])
        issues = spark.createDataFrame([(1, "A"), (2, "B")], ["JournalNumber_ID", "Title"])
        editions = spark.createDataFrame(
            [(i, f"Conf {i}", "2010-05-01", "2010-05-03", "Italy") for i in range(1, 5)],
            ["Conference_ID", "Name", "Start_date", "End_date", "Country"])
        books = spark.createDataFrame([(1,), (1,), (2,)], ["ConferenceEdition_ID"])
        assert [(r.Title, r["count"]) for r in largest_issues(articles, issues).collect()] == [
            ("A", 2), ("B", 1)]
        assert [(r.Country, r["count"]) for r in frequent_hosts(editions).collect()] == [
            ("Italy", 4)]
        assert [r.Conference_ID for r in two_proceedings(editions, books).collect()] == [1]
        print("All three synthetic examples passed.")
    finally:
        spark.stop()
