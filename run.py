import csv, json, urllib.request, urllib.error, os, subprocess, sys, time
base="http://localhost:8080/api/v1/applications"
if os.path.exists("db/dummy.db"): os.remove("db/dummy.db")
p=subprocess.Popen([sys.executable,"mock/mock_api.py"],stdout=subprocess.DEVNULL); time.sleep(1)
def call(body=None,url=base,auth=True):
    h={"Content-Type":"application/json"}
    if auth: h["Authorization"]="Bearer dummy-token"
    r=urllib.request.Request(url,data=json.dumps(body).encode() if body else None,headers=h)
    try:
        with urllib.request.urlopen(r) as x: return x.status,json.load(x)
    except urllib.error.HTTPError as e: return e.code,json.load(e)
ok={"nik":"3600000000000001","name":"Nasabah Dummy","age":30,"income":8000000}
res=[]
def t(i,exp,got): res.append((i,exp,got,"PASS" if exp==got else "FAIL"))
s,b=call(ok); t("TC01",201,s)
t("TC02",400,call({**ok,"nik":"360000000000002"})[0])
t("TC03",422,call({**ok,"nik":"3600000000000003","age":20})[0])
t("TC04",422,call({**ok,"nik":"3600000000000004","income":2999999})[0])
t("TC05",409,call(ok)[0])
t("TC06",401,call(ok,auth=False)[0])
t("TC07",400,call({"nik":"3600000000000007"})[0])
t("TC08",200,call(url=f"{base}/{b['applicationId']}")[0])
p.kill(); os.remove("db/dummy.db")
with open("results/api_results.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["test_case","expected_http","actual_http","result"]); w.writerows(res)
for r in res: print(*r)
