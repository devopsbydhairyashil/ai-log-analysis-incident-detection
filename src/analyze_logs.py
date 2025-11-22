import sys, os, json, re
from collections import Counter
import numpy as np
import hashlib
os.makedirs('out', exist_ok=True)

def summarize(logpath):
    with open(logpath) as f:
        lines = f.readlines()
    err_lines = [l.strip() for l in lines if 'ERROR' in l or 'WARN' in l]
    # pick top N most frequent message patterns
    patterns = [re.sub(r'id=\d+','id=__', l) for l in err_lines]
    freq = Counter(patterns)
    top = freq.most_common(5)
    summary = [{'pattern':p,'count':c} for p,c in top]
    return summary, err_lines[:20]

def create_incident(summary, samples):
    h = hashlib.sha1(json.dumps(summary).encode()).hexdigest()[:8]
    incident = {
        'incident_id': f'INC-{h}',
        'title': summary[0]['pattern'] if summary else 'Multiple errors detected',
        'summary': summary,
        'samples': samples,
        'suggested_runbook': [
            'Restart service-a on nodes with errors',
            'Check upstream dependency timeouts',
            'Investigate recent deploys touching request path'
        ]
    }
    return incident

if __name__ == '__main__':
    path = sys.argv[1] if len(sys.argv)>1 else 'logs/sample.log'
    summary, samples = summarize(path)
    incident = create_incident(summary, samples)
    outpath = f"out/incident_{incident['incident_id']}.json"
    with open(outpath,'w') as fh:
        json.dump(incident, fh, indent=2)
    print('Wrote', outpath)
