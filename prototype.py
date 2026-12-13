import re,json,time
# Synthetic fixtures, not live advertisements. Extractive generation, no LLM.
JOBS=[('J1','QA engineer','Required: API testing using Postman. Required: SQL.'),('J2','Data analyst','Required: SQL and Python. No API testing required.'),('J3','Developer','Required: REST API development. Desirable: unit testing.'),('J4','Test analyst','Required: REST API testing. Desirable: Playwright.'),('J5','Support analyst','Required: customer support. Desirable: API testing.'),('J6','Automation engineer','Required: Playwright and UI automation.')]
def search(skill):
    start=time.perf_counter(); hits=[]
    for id,title,body in JOBS:
        for sentence in body.split('. '):
            if skill.lower() in sentence.lower() and sentence.startswith('Required:'):
                hits.append({'id':id,'title':title,'evidence':sentence.rstrip('.')})
    return {'matches':hits,'answer':'; '.join(h['title']+' — '+h['evidence']+' ['+h['id']+']' for h in hits) or 'No explicit requirement found in this dataset.','ms':round((time.perf_counter()-start)*1000,4)}
CASES=[('API testing',{'J1','J4'}),('SQL',{'J1','J2'}),('Playwright',{'J6'}),('Kubernetes',set()),('REST API testing',{'J4'}),('customer support',{'J5'}),('API automation',set()),('Python',{'J2'})]
def evaluate():
    rows=[]
    for q,expected in CASES:
        r=search(q); actual={h['id'] for h in r['matches']}; rows.append({'query':q,'expected':sorted(expected),'actual':sorted(actual),'pass':actual==expected,'ms':r['ms'],'answer':r['answer']})
    return rows
if __name__=='__main__':
    import sys
    print(json.dumps(search(' '.join(sys.argv[1:])) if len(sys.argv)>1 else evaluate(),indent=2))
