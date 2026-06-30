def build_prompt(question, vector_results, graph_entities, graph_context, rule_results, operational_result):
    vector_text='\n\n'.join([f"[{i['file_name']} | score={i['score']}]\n{i['text']}" for i in vector_results])
    graph_text='\n'.join(graph_context)
    rules_text='\n'.join([f"{r['error_code']}: {r['definition']} | Severity: {r['severity']} | Action: {r['recommended_action']}" for r in rule_results])
    ops_text='\n'.join(operational_result['summary'])
    return f"""You are a manufacturing maintenance and quality root-cause analyst.
Answer using only the evidence below.

Question:
{question}

Classic RAG evidence:
{vector_text}

GraphRAG entities:
{graph_entities}

GraphRAG relationship evidence:
{graph_text}

Error-code rule evidence:
{rules_text}

Operational evidence:
{ops_text}

Required format:
1. Short diagnosis
2. Evidence chain
3. Likely root cause drivers
4. Maintenance actions
5. Quality/supplier actions
"""
