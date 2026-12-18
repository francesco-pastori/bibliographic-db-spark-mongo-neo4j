# Three views of a bibliography

These diagrams show the subset of the original models used in the examples. Page numbers refer to the [PDF](Documentation.pdf) viewer.

## Neo4j · paths between records

```mermaid
flowchart LR
  R[Researcher] -->|Edits| E[ConferenceEdition]
  R -->|Writes| D[Document]
  E -->|Releases| B[ConferenceBook]
  B -->|Containss| A[Article]
  J[JournalNumber] -->|Containss| A
  T[Tag] -->|Characterizes| A
```

The import on PDF p. 20 spells the relationship `Containss`. Q4 follows the conference path to tags. Q8 starts from dated journal issues instead. The adaptation counts distinct articles and uses a half-open date interval for two complete calendar years.

## MongoDB · one document per article

```text
articles
  _id, title
  journal
    start_page, last_page
  researchers[]
    name, surname, bio
  sections[]
    images[]
    paragraphs[]
    subsections[]
      paragraphs[]
```

Q5 expands images before counting. Q9 sums nested arrays within each section before grouping by article ID, so two articles with the same title remain distinct. C2 updates matching embedded authors across documents. In production, use a stable author ID to distinguish namesakes.

## Spark · joins and aggregation

```mermaid
flowchart LR
  A[Article] -->|JournalNumber_ID| J[JournalNumber]
  B[ConferenceBook] -->|ConferenceEdition_ID to Conference_ID| E[ConferenceEdition]
```

Q4 groups articles before joining issue titles. The report asks for the largest issues but sorts ascending on PDF p. 88. The example uses descending counts. Q6 filters dates before grouping countries, then filters group counts. Q9 joins volumes to editions before testing for exactly two volumes.
