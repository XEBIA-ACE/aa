import json,base64,time,subprocess,urllib.request,urllib.error,sys

def b64url(b): return base64.urlsafe_b64encode(b).rstrip(b'=').decode()

sas=json.load(open('/tmp/sas.json'))
print("SA count",len(sas))
for e in sas:
    sa=e['sa']; print("  SA:",sa['client_email'],sa['project_id'])

def get_token(sa):
    header={"alg":"RS256","typ":"JWT","kid":sa.get("private_key_id","")}
    now=int(time.time())
    payload={"iss":sa["client_email"],"scope":"https://www.googleapis.com/auth/cloud-platform","aud":sa["token_uri"],"iat":now,"exp":now+3600}
    si=(b64url(json.dumps(header).encode())+"."+b64url(json.dumps(payload).encode())).encode()
    open('/tmp/k.pem','w').write(sa["private_key"])
    sig=subprocess.run(["openssl","dgst","-sha256","-sign","/tmp/k.pem"],input=si,capture_output=True).stdout
    jwt=si.decode()+"."+b64url(sig)
    data=("grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer&assertion="+jwt).encode()
    req=urllib.request.Request(sa["token_uri"],data=data,headers={"Content-Type":"application/x-www-form-urlencoded"})
    try:
        r=urllib.request.urlopen(req,timeout=30); j=json.load(r); return j.get("access_token"),"OK"
    except urllib.error.HTTPError as ex:
        return None,"HTTP%d %s"%(ex.code,ex.read()[:160])
    except Exception as ex:
        return None,"ERR "+str(ex)[:120]

def call(tok, proj, loc, model):
    if loc=="global": host="aiplatform.googleapis.com"
    else: host=loc+"-aiplatform.googleapis.com"
    url="https://%s/v1/projects/%s/locations/%s/publishers/google/models/%s:generateContent"%(host,proj,loc,model)
    body=json.dumps({"contents":[{"role":"user","parts":[{"text":"hi"}]}]}).encode()
    req=urllib.request.Request(url,data=body,headers={"Authorization":"Bearer "+tok,"Content-Type":"application/json"})
    try:
        r=urllib.request.urlopen(req,timeout=40); txt=r.read().decode('utf-8','replace')
        return r.status, txt[:300]
    except urllib.error.HTTPError as ex:
        return ex.code, ex.read().decode('utf-8','replace')[:300]
    except Exception as ex:
        return -1, str(ex)[:200]

for e in sas:
    sa=e['sa']
    tok,st=get_token(sa)
    print("TOKEN",sa['client_email'],st,("len="+str(len(tok)) if tok else ""))
    if not tok: continue
    for loc in ["global","us-central1"]:
        for model in ["gemini-4-neon","gemini-2.5-flash"]:
            code,txt=call(tok,sa['project_id'],loc,model)
            print("VERTEX %s loc=%s model=%s code=%s :: %s"%(sa['client_email'],loc,model,code,txt[:220]))
