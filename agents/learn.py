
import json, os

LEDGER="ledger/ledger.json"
def write_ledger(hashval, verdict, confidence):
    entry={"hash":hashval,"verdict":verdict,"confidence":confidence}
    if not os.path.exists(LEDGER):
        open(LEDGER,"w").write("[]")
    data=json.load(open(LEDGER))
    data.append(entry)
    json.dump(data,open(LEDGER,"w"),indent=2)
