from src.vector_search import vector_search
from src.graph_store import graph_search
from src.rules_lookup import lookup_rules
from src.operational_lookup import operational_search
from src.prompt_builder import build_prompt
from src.answer_generator import generate_local_answer

def run_hybrid_rag(question, top_k=5):
    vector_results=vector_search(question, top_k=top_k)
    graph_entities, graph_context=graph_search(question)
    all_text=' '.join([i['text'] for i in vector_results])+' '+' '.join(graph_context)
    rules=lookup_rules(question, extra_text=all_text)
    ops=operational_search(question)
    prompt=build_prompt(question, vector_results, graph_entities, graph_context, rules, ops)
    answer=generate_local_answer(question, vector_results, graph_entities, graph_context, rules, ops)
    return {'question':question,'answer':answer,'prompt':prompt,'vector_results':vector_results,'graph_entities':graph_entities,'graph_context':graph_context,'rules':rules,'operational':ops}
