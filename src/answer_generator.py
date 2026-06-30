def generate_local_answer(question, vector_results, graph_entities, graph_context, rule_results, operational_result):
    ans=[]
    ans.append('## 1. Short diagnosis')
    ans.append('The likely issue is a connected Line 1 turbo fitment and seal-quality problem. Evidence points to TFT-102 air pressure instability, seal seating variation, SUP-E seal kit involvement, and turbo-related fault codes such as 641-7 and P0299.')
    ans.append('\n## 2. Evidence chain')
    if graph_context:
        for line in graph_context[:12]: ans.append(f'- {line}')
    else: ans.append('- No graph relationship evidence found.')
    ans.append('\n## 3. Text evidence sources')
    for r in vector_results[:3]: ans.append(f"- {r['file_name']} (score {r['score']})")
    ans.append('\n## 4. Error-code evidence')
    if rule_results:
        for r in rule_results: ans.append(f"- {r['error_code']} means {r['definition']}. Recommended action: {r['recommended_action']}")
    else: ans.append('- No error-code rules matched.')
    ans.append('\n## 5. Operational evidence')
    for line in operational_result['summary']: ans.append(f'- {line}')
    ans.append('\n## 6. Recommended actions')
    ans.extend(['- Check TFT-102 air pressure stability and pneumatic regulator.','- Verify seal seating depth, torque sequence, and torque confirmation delay.','- Review supplier SUP-E seal kit quality and lot SL-8821.','- Compare failures by batch and shift, especially Line 1 night-shift events.','- Reopen corrective action if leakage repeated after previous closure.','- Inspect turbo actuator movement, linkage, and boost control system.'])
    return '\n'.join(ans)
