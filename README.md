# Bibliographic Database | NoSQL & Big Data Analytics

Which topics did a conference cover? Which journal issues published the most articles? How do you update an author biography embedded in several papers?

This project models publications, researchers and publication venues in **Neo4j** and **MongoDB** and uses **PySpark** for data analysis. This repository presents examples adapted from the [original project report](docs/Documentation.pdf).

[Explore the data models](docs/models.md) · [Read the original project report](docs/Documentation.pdf)

## Query guide

| Technology | Questions and operations | PDF pages |
| --- | --- | --- |
| [Neo4j · Cypher](Neo4j/queries.cypher) | Find conference topics, rank journal topics by article count, identify editors without authored documents | 28, 33, 35 |
| [MongoDB · mongosh](MongoDB/queries.js) | Flag image-heavy articles, rank articles by paragraph count, update embedded author biographies | 60–61, 67–68, 72–73 |
| [PySpark · DataFrames](PySpark/analytics.py) | Rank journal issues, find frequent host countries, identify conference editions with two proceedings volumes | 88, 91, 95–96 |

## Example result

On the original graph of roughly 3,000 nodes, the query returned **two distinct editor names** for researchers with no outgoing `Writes` relationship to a document. The report records 2,519 database hits and 64 ms for that run (Figure 2.22, PDF p. 35).

```cypher
MATCH (r:Researcher)-[:Edits]->(:ConferenceEdition)
WHERE NOT EXISTS { MATCH (r)-[:Writes]->(:Document) }
RETURN DISTINCT r.name AS editor
ORDER BY editor;
```

## Team

Nicolò Caleffi, Davide Esposito, Simone Garbazio, Francesco Pastori and Gianluca Vigo. Group 18.
