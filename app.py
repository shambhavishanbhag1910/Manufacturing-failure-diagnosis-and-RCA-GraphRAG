import streamlit as st
from src.hybrid_rag import run_hybrid_rag
st.set_page_config(page_title='Manufacturing GraphRAG RCA', layout='wide')
st.title('Manufacturing Failure Diagnosis using GraphRAG')
st.write('Ask maintenance/root-cause questions using dummy manuals, SOPs, technician logs, warranty notes, SAP-style logs, rules, and graph relationships.')
question=st.text_input('Question', value='Why are turbo seal failures increasing on Line 1?')
if st.button('Run Hybrid GraphRAG'):
    with st.spinner('Retrieving evidence and generating diagnosis...'):
        result=run_hybrid_rag(question)
    st.subheader('Final Answer'); st.markdown(result['answer'])
    with st.expander('Classic RAG Text Evidence'):
        for item in result['vector_results']:
            st.markdown(f"**{item['file_name']} | score={item['score']}**"); st.write(item['text'])
    with st.expander('GraphRAG Relationship Evidence'):
        st.write('Entities:', result['graph_entities'])
        for line in result['graph_context']: st.write(line)
    with st.expander('Rules Evidence'): st.json(result['rules'])
    with st.expander('Operational Evidence'): st.json(result['operational'])
    with st.expander('Generated LLM Prompt'): st.text(result['prompt'])
