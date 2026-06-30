from src.graph_store import build_graph

def test_graph_builds():
    graph=build_graph()
    assert graph.number_of_nodes()>0
    assert graph.number_of_edges()>0
    assert 'TFT-102' in graph
