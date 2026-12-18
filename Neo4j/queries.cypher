// Neo4j 5. Run statements individually. Containss is the imported edge type.
// Q4 (PDF p. 28) | Topics covered by conference edition 20
MATCH (:ConferenceEdition {id: '20'})-[:Releases]->(:ConferenceBook)
      -[:Containss]->(:Article)<-[:Characterizes]-(t:Tag)
RETURN collect(DISTINCT t.name) AS topics;

// Q8 (PDF p. 33) | Most common topic across journal issues, inclusive years
MATCH (j:JournalNumber)-[:Containss]->(a:Article)<-[:Characterizes]-(t:Tag)
WHERE j.publication_date >= date('1998-01-01')
  AND j.publication_date < date('2000-01-01')
RETURN t.name AS topic, count(DISTINCT a) AS articles,
       collect(DISTINCT j.title) AS journals
ORDER BY articles DESC, topic
LIMIT 1;

// Q10 (PDF p. 35) | Editors with no authored documents
MATCH (r:Researcher)-[:Edits]->(:ConferenceEdition)
WHERE NOT EXISTS { MATCH (r)-[:Writes]->(:Document) }
RETURN DISTINCT r.name AS editor
ORDER BY editor;
