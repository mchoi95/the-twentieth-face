import glob,os,json,build_voice as b
L=b.lines(); M={}
for f in glob.glob(b.OUT+'/*.len'):
    h=os.path.basename(f)[:-4]
    if h in L: M[h]=float(open(f).read())
    else: [os.remove(b.OUT+'/'+h+e) for e in('.len','.m4a') if os.path.exists(b.OUT+'/'+h+e)]
json.dump(M,open(b.OUT+'/index.json','w'),separators=(',',':')); print(len(M),'of',len(L),'lines voiced; total',round(sum(M.values())/60,1),'min')
