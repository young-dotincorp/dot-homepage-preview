# solutions 영어 열쇠 채우기(12/17) — sol-rework 뒤 sync-all 다음에. 새 구역은 영어 판(../sol-en.html)에서, 나머지는 옛 한·영 짝으로
import json,re,sys,subprocess,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
sys.path.insert(0,'work');import i18n_extract as X
H=re.compile('[가-힣]')
def keys(s):
    t=X.Tree(s);segs=X.collect(t,s);ks=X.keys_for(segs)
    return {k:s[a:b] for (a,b,kind,part,an),k in zip(segs,ks) if not part}
en_r=keys(open('../sol-en.html').read())
ko=json.load(open('content/ko/solutions.json'));en=json.load(open('content/en/solutions.json'))
old_ko=json.loads(subprocess.run(['git','show','HEAD:content/ko/solutions.json'],capture_output=True,text=True).stdout)
old_en=json.loads(subprocess.run(['git','show','HEAD:content/en/solutions.json'],capture_output=True,text=True).stdout)
m={old_ko[k]:old_en[k] for k in old_ko if k in old_en}
lab=json.load(open('content/en/lab.json'));out={};miss=[]
for k,v in ko.items():
    if k in ('page.1','page@aria-label.1'): out[k]=lab[k]; continue
    if k in en_r and k.startswith(('approach','cases','apTitle','scTitle','stTitle','sc-','main','case-')) and not H.search(en_r[k]) and H.search(v): out[k]=en_r[k]
    elif v in m: out[k]=m[v]
    elif not H.search(v): out[k]=v
    else: out[k]=en.get(k,v); miss.append(k)
for k in out:
    if 'endTitle' in k: out[k]=re.sub(r'\s*<br>\s*',' ',out[k])
json.dump(out,open('content/en/solutions.json','w'),ensure_ascii=False,indent=1);open('content/en/solutions.json','a').write('\n')
print('solutions en',len(ko),'miss',miss,'hangul',[k for k,v in out.items() if H.search(v)])
