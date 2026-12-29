import csv,json,sys,collections,pathlib
def run(inp,out):
 rows=list(csv.DictReader(open(inp)));seen=set();valid=[];bad=[]
 for i,row in enumerate(rows,2):
  try:
   oid=row["order_id"].strip();amount=float(row["amount"]);cat=row["category"].strip()
   if not oid or not cat or amount<0:raise ValueError("invalid field")
   if oid in seen:raise ValueError("duplicate order_id")
   seen.add(oid);valid.append((cat,amount))
  except Exception as e:bad.append({"line":i,"reason":str(e)})
 totals=collections.Counter();
 for c,a in valid:totals[c]+=a
 report={"rows":len(rows),"valid":len(valid),"quarantined":bad,"revenue_by_category":{k:round(v,2) for k,v in sorted(totals.items())},"total_revenue":round(sum(totals.values()),2)}
 pathlib.Path(out).parent.mkdir(parents=True,exist_ok=True);pathlib.Path(out).write_text(json.dumps(report,indent=2));return report
if __name__=="__main__":print(json.dumps(run(sys.argv[1],sys.argv[2]),indent=2))
