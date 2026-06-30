ENTITY_KEYWORDS={
 'turbo':['Turbocharger Assembly','TFT-102','641-7','P0299'],
 'turbocharger':['Turbocharger Assembly','TFT-102'],
 'seal':['Seal Kit','Oil Seal Leakage','SUP-E'],
 'oil leakage':['Oil Seal Leakage'],
 'line 1':['Line 1','TFT-102'],
 'line 2':['Line 2','HP-201'],
 'supplier':['SUP-E'], 'sup-e':['SUP-E'],
 '641-7':['641-7'], 'p0299':['P0299'], 'p2563':['P2563'],
 'e-210':['E-210'], 'e-404':['E-404'],
 'air pressure':['E-210','Air Pressure Low','TFT-102'],
 'underboost':['P0299','Turbocharger Assembly'],
 'hydraulic':['HP-201','E-404'], 'pressure':['E-210','E-404']
}
def extract_entities(question):
    q=question.lower(); entities=[]
    for k, vals in ENTITY_KEYWORDS.items():
        if k in q: entities.extend(vals)
    return list(dict.fromkeys(entities))
