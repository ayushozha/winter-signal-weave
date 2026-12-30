import numpy as np
import csv,sys
from pathlib import Path
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

def classify(manifest):
    # Each row identifies a five-second window and its originating volunteer.
    with open(manifest,encoding='utf-8-sig',newline='') as f:
        rows=list(csv.DictReader(f))
    root=Path(manifest).resolve().parent
    X=[]
    current=path=None
    for r in rows:
        p=(root/r['file']).resolve()
        if root not in p.parents: raise ValueError('Input files must share the manifest directory')
        if path!=p:
            current=np.loadtxt(p,delimiter=',',skiprows=1,usecols=list(map(int,r['columns'].split())))
            path=p
        start=int(r['start'])
        clip=current[start:start+1250].T
        if start<0 or clip.shape!=(8,1250) or not np.isfinite(clip).all(): raise ValueError('Invalid cue window')
        X.append(features(clip))
    X=np.asarray(X)
    subjects=np.array([r['subject'] for r in rows])
    labels=np.array([r['label'] for r in rows])
    if set(labels)!={'rest','move',''}:raise ValueError('Expected rest, move, and blank test labels')
    test=labels==''
    answers=np.full(len(rows),'',dtype='<U4')
    if set(subjects[test]) & set(subjects[~test]):raise ValueError('Do not train on held-out participants')
    estimator=make_pipeline(StandardScaler(),LogisticRegression(C=.08,class_weight="balanced",max_iter=1000))
    estimator.fit(X[~test],labels[~test])
    answers[test]=estimator.predict(X[test])
    pairs=[(r['ID'],answers[i]) for i,r in enumerate(rows) if test[i]]
    if len({i for i,_ in pairs})!=len(pairs) or not all(i and v for i,v in pairs):raise ValueError('Check test IDs')
    return pairs

def features(clip):
    spectrum=np.fft.rfft(clip,axis=1)
    f=np.fft.rfftfreq(1250,1/250)
    result=[]
    for lo,hi in [(8,13),(13,30)]:
        x=np.fft.irfft(spectrum*((f>=lo)&(f<hi)),n=1250,axis=1)
        cov=x@x.T
        sd=np.sqrt(np.maximum(np.diag(cov),1e-10))
        corr=cov/np.outer(sd,sd)
        vals,vecs=np.linalg.eigh(.9*corr+.1*np.eye(8))
        logcov=(vecs*np.log(np.maximum(vals,1e-9)))@vecs.T
        result.extend(logcov[np.triu_indices(8)])
    return result

if __name__=='__main__':
    pairs=classify(sys.argv[1])
    with open('submission.csv','x',encoding='utf8',newline='') as f:
        w=csv.writer(f)
        w.writerow(['ID','TARGET'])
        w.writerows(pairs)
