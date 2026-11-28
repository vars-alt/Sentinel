import argparse
from pathlib import Path
import numpy as np, pandas as pd
ENDPOINTS=["/health","/predict","/embed","/metadata","/admin"]
def generate(rows=5000,seed=42):
    r=np.random.default_rng(seed); y=r.binomial(1,.22,rows); endpoint=r.choice(ENDPOINTS,rows,p=[.10,.48,.20,.17,.05])
    rate=r.gamma(2.4,18,rows)+y*r.gamma(2.5,38,rows)
    status=np.where(y==1,r.choice([401,403,429,500],rows,p=[.25,.25,.35,.15]),r.choice([200,201,204,400],rows,p=[.78,.08,.10,.04]))
    ent=np.clip(r.normal(4.4+y*.75,.85,rows),0,8); latency=np.clip(r.lognormal(4.1+y*.35,.65,rows),5,5000)
    size=np.clip(r.lognormal(7+y*.6,1,rows),40,100000).astype(int); fails=np.clip(r.poisson(.4+y*4,rows),0,100); tokens=np.clip(r.poisson(8+y*20,rows),0,200)
    technique=np.where(y==1,r.choice(["enumeration","burst","abnormal_payload","auth_pressure"],rows),"benign"); framework=np.where(y==1,r.choice(["range_sim","synthetic"],rows),"none")
    return pd.DataFrame({"request_rate_1m":np.round(rate,2),"endpoint":endpoint,"http_status":status,"payload_entropy":np.round(ent,3),"latency_ms":np.round(latency,2),"payload_bytes":size,"auth_failures_5m":fails,"unique_tokens_1m":tokens,"technique":technique,"framework_id":framework,"label":y})
def main():
    p=argparse.ArgumentParser(); p.add_argument("--output",default="data/telemetry.csv"); p.add_argument("--rows",type=int,default=5000); p.add_argument("--seed",type=int,default=42); a=p.parse_args()
    if a.rows<100: p.error("rows must be >=100")
    out=Path(a.output); out.parent.mkdir(parents=True,exist_ok=True); generate(a.rows,a.seed).to_csv(out,index=False); print(f"Wrote {a.rows} rows to {out}")
if __name__=="__main__": main()
