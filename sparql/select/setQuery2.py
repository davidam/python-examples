from SPARQLWrapper import SPARQLWrapper2, JSON

sparql = SPARQLWrapper2("http://dbpedia.org/sparql")

sparql.setReturnFormat(JSON)

sparql.setQuery("""
    PREFIX dbp:  <http://dbpedia.org/resource/>
    PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

    SELECT ?label
    WHERE {
        dbp:David rdfs:label ?label
    }
    LIMIT 10
    """)

for result in sparql.query().bindings:
    print(f"{result['label'].lang}, {result['label'].value}")
