from pathlib import Path

from pyshacl import validate
from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import RDF, SH

root = Path(__file__).resolve().parent
ex = Namespace("https://example.org/supply-chain/")


def main():
    data = Graph().parse(root / "ontology.ttl")
    shapes = Graph().parse(root / "shapes.ttl")
    query = (root / "shortages.rq").read_text()

    conforms, _, report = validate(data, shacl_graph=shapes)
    assert conforms, report

    for tenant, order, expected in [
        ("north", ex.northOrder100, 12),
        ("south", ex.southOrder100, 10),
    ]:
        rows = data.query(query, initBindings={"tenant": Literal(tenant)})
        observed = [(URIRef(row.order), int(row.shortage)) for row in rows]
        assert observed == [(order, expected)], observed
        print(f"{tenant}: {expected}")

    data.remove((ex.northOrder100, ex.observation, None))
    conforms, report_graph, report = validate(data, shacl_graph=shapes)
    assert not conforms, report
    assert any(
        (result, SH.focusNode, ex.northOrder100) in report_graph
        and (result, SH.resultPath, ex.observation) in report_graph
        for result in report_graph.subjects(RDF.type, SH.ValidationResult)
    ), report
    print("Missing observation: rejected by SHACL")


if __name__ == "__main__":
    main()
