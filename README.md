# Bibliographic Database · NoSQL & Big Data Analytics

Which topics did a conference cover? Which journal issues published the most articles? How do you update an author biography embedded in several papers?

Our five-person team modeled publications, researchers and venues using **Neo4j**, **MongoDB** and **PySpark**. This repository presents nine examples adapted from the [original project report](docs/Documentation.pdf) for *Systems and Methods for Big and Unstructured Data* (2022–2023).

[Explore the data models](docs/models.md) · [Read the 108-page report](docs/Documentation.pdf)

## Query guide

| Technology | Questions and operations | PDF pages |
| --- | --- | --- |
| [Neo4j · Cypher](Neo4j/queries.cypher) | Find conference topics, rank journal topics by article count, identify editors without authored documents | 28, 33, 35 |
| [MongoDB · mongosh](MongoDB/queries.js) | Flag image-heavy articles, rank articles by paragraph count, update embedded author biographies | 60–61, 67–68, 72–73 |
| [PySpark · DataFrames](PySpark/analytics.py) | Rank journal issues, find frequent host countries, identify conference editions with two proceedings volumes | 88, 91, 95–96 |

## Example result

On the original graph of roughly 3,000 nodes, the team found **two distinct editor names** with no outgoing `Writes` relationship to a document. The report records 2,519 database hits and 64 ms for that run (Figure 2.22, PDF p. 35).

```cypher
MATCH (r:Researcher)-[:Edits]->(:ConferenceEdition)
WHERE NOT EXISTS { MATCH (r)-[:Writes]->(:Document) }
RETURN DISTINCT r.name AS editor
ORDER BY editor;
```

The original MongoDB image-count pipeline took 6 ms according to executionStats (PDF p. 61). These measurements describe separate workloads on the course dataset. They are historical observations, not a comparison of database speeds.

## Try the examples

- **PySpark** · With Spark and a compatible Java runtime installed, run `spark-submit --master "local[2]" PySpark/analytics.py` from the repository root. Three assertions check synthetic data. Expected results include issue A with two articles, Italy with four editions and edition 1 with two volumes.
- **Neo4j 5** · Run one statement at a time in Neo4j Browser against a graph matching the [documented model](docs/models.md). Edition IDs are strings.
- **MongoDB** · In mongosh, select a test database matching the article schema and run `load("MongoDB/queries.js")`. This prints two query results. The biography update runs only when explicitly called.

The original dataset is not included. The [model notes](docs/models.md) explain the changes from the report, including date boundaries and ranking order.

## Team

Nicolò Caleffi, Davide Esposito, Simone Garbazio, Francesco Pastori and Gianluca Vigo. Group 18.
