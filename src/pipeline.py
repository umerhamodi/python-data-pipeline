import csv,re,json
def run(rows):
 seen=set();valid=[];bad=[]
 for r in rows:
  key=r['email'].strip().lower()
  if key in seen: bad.append({**r,'reason':'duplicate'})
  elif not re.match(r'^[^@]+@[^@]+\.[^@]+$',key): bad.append({**r,'reason':'invalid_email'})
  elif float(r['amount'])<=0: bad.append({**r,'reason':'bad_amount'})
  else: seen.add(key);valid.append(r)
 return {'quality_score':round(len(valid)/max(1,len(rows))*100),'valid':valid,'quarantine':bad,'cost_avoided_usd':len(bad)*100}
if __name__=='__main__':
 rows=list(csv.DictReader(open('data/sample.csv')));print(json.dumps(run(rows),indent=2))