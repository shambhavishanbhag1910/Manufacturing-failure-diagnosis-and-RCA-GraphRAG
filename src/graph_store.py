import csv, networkx as nx
try:
    from pyvis.network import Network
except ImportError:
    Network = None
from src.config import GRAPH_TRIPLES_FILE, GRAPH_HTML_FILE
from src.entity_extraction import extract_entities

def build_graph():
    g=nx.DiGraph()
    with open(GRAPH_TRIPLES_FILE,'r',encoding='utf-8') as f:
        for row in csv.DictReader(f):
            s=row['source_entity']; t=row['target_entity']
            g.add_node(s, entity_type=row['source_type']); g.add_node(t, entity_type=row['target_type'])
            g.add_edge(s,t,relationship=row['relationship'],evidence_source=row['evidence_source'])
    return g

def graph_context_for_entity(g, entity, depth=4):
    if entity not in g: return []
    ctx=[]
    for target in g.nodes:
        if entity==target: continue
        try: path=nx.shortest_path(g, source=entity, target=target)
        except Exception: continue
        if len(path)<=depth+1:
            for i in range(len(path)-1):
                s=path[i]; n=path[i+1]; e=g.get_edge_data(s,n)
                ctx.append(f"{s} --{e['relationship']}--> {n} | evidence: {e['evidence_source']}")
    return list(dict.fromkeys(ctx))

def graph_search(question, depth=4):
    g=build_graph(); ents=extract_entities(question); ctx=[]
    for e in ents: ctx.extend(graph_context_for_entity(g,e,depth))
    return ents, list(dict.fromkeys(ctx))

def visualize_graph():
    g=build_graph(); GRAPH_HTML_FILE.parent.mkdir(parents=True, exist_ok=True)
    if Network is None:
        GRAPH_HTML_FILE.write_text('<html><body><h1>Manufacturing Knowledge Graph</h1><p>Install pyvis to get interactive graph visualization.</p></body></html>', encoding='utf-8')
        return GRAPH_HTML_FILE
    net=Network(height='750px', width='100%', directed=True, notebook=False)
    for node,data in g.nodes(data=True): net.add_node(node,label=node,title=f"Type: {data.get('entity_type','Unknown')}")
    for s,t,data in g.edges(data=True): net.add_edge(s,t,label=data.get('relationship',''),title=f"Evidence: {data.get('evidence_source','Unknown')}")
    net.write_html(str(GRAPH_HTML_FILE)); return GRAPH_HTML_FILE

if __name__=='__main__':
    g=build_graph(); print('Total entities:',g.number_of_nodes()); print('Total relationships:',g.number_of_edges()); print('Graph visualization:',visualize_graph())
