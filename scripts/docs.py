import sys,json,csv,hashlib,html
from pathlib import Path
from html import escape as esc
root=Path(__file__).resolve().parents[1]
def load(p):return json.loads(Path(p).read_text(encoding='utf8'))
def need(test,msg):
 if not test:raise ValueError(msg)
def write(p,s):p.write_text(s,encoding='utf8')
def table(p,rows):
 with p.open('w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows([["'"+x if str(x).startswith(('=','+','-','@')) else x for x in r] for r in rows])
def layout(title,lead,items,links={}):
 sty=(root/'assets/style.css').read_text()
 nav=''.join(f'<a href="#s{i}">{esc(k)}</a>' for i,(k,_) in enumerate(items))
 more=''.join(f'<a class="pill" href="{esc(v)}">{esc(k)}</a>' for k,v in links.items())
 body=''.join(f'<section id="s{i}"><h2>{esc(k)}</h2>{v}</section>' for i,(k,v) in enumerate(items))
 return f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)}</title><style>{sty}</style><main><header><small>APP / DOCUMENTATION</small><h1>{esc(title)}</h1><p>{esc(lead)}</p>{more}</header><div class="shell"><nav>{nav}</nav><article>{body}</article></div></main></html>'
def grid(rows):
 return '<div class="scroll"><table>'+''.join('<tr>'+''.join('<td>'+esc(str(z))+'</td>' for z in r)+'</tr>' for r in rows)+'</table></div>'
def build(src,out):
 d=load(src);o=Path(out);e=d['evidence'];pages=d['pages'];rules=d['rules'];cs=d['components']
 need(d['chapters'] and e and pages and rules,'empty core')
 for rows,n in [(pages,4),(rules,10),(cs,4)]:
  need(all(len(r)==n and all(str(x).strip() for x in r) for r in rows),'missing field')
  need(len({r[0] for r in rows})==len(rows),'duplicate ID')
 ids={r[0] for r in pages}
 need(all(r[3] in e for r in pages) and all(r[1] in ids for r in cs),'unknown page or evidence')
 need(all(r[5] in ids and r[6] in e for r in rules) and len({r[7] for r in rules})==len(rules),'invalid rule or test reference')
 for v in d.get('links',{}).values():need(':' not in v and '..' not in v and not v.startswith('/'),'local paths only')
 o.mkdir(parents=True,exist_ok=False)
 chapters=d['chapters']
 md=['# '+d['title'],d['intro']]+['## '+k+'\n\n'+s for k,s in chapters]
 items=[(k,''.join('<p>'+esc(x)+'</p>' for x in s.split('\n\n'))) for k,s in chapters]
 blocks=[('Acceptance','Rule Feature Trigger Success Failure Page Evidence Test Expected Status',rules),('Pages','ID Page Behavior Evidence',pages),('Components','ID Page Component Properties',cs),('Evidence','Evidence Locator',list(e.items()))]
 for k,h,rows in blocks:
  data=[h.split()]+rows;table(o/(k+'.csv'),data)
  items.append((k,grid(data)))
  md.append('## '+k+'\n\n'+'\n'.join(' · '.join(r)+'  ' for r in data))
 write(o/'Guide.md','\n\n'.join(md));write(o/'index.html',layout(d['title'],d['intro'],items,dict(d.get('links',{}),Markdown='Guide.md',Matrix='Acceptance.csv')))
 write(o/'source.json',json.dumps(d,ensure_ascii=False,indent=1))
def hashes(o):
 o=Path(o);need((o/'index.html').is_file(),'missing entry')
 for v in load(o/'source.json').get('links',{}).values():need((o/v).is_file(),'missing '+v)
 return {p.relative_to(o).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(o.rglob('*')) if p.is_file() and p.name!='.DS_Store'}
def freeze(o,target):
 p=Path(target);need(not p.exists() and Path(o).resolve() not in p.resolve().parents,'external new manifest required')
 write(p,json.dumps(hashes(o),ensure_ascii=False,indent=1))
def compare(o,snap,marks,out):
 need(hashes(o)==load(snap),'changed after freeze')
 with (root/'references/scoring.csv').open(encoding='utf8') as f:rub=list(csv.reader(f))[1:]
 data=load(marks);need(len(data)==len(rub),'missing review')
 sums=[0,0];weight=0;items=[];rows=[['Dimension','Weight','Criteria','Old','New','OldScore','NewScore','OldEvidence','NewEvidence']]
 for (name,w,*criteria),(k,a,b,x,y) in zip(rub,data):
  need(k==name and x.strip() and y.strip(),'missing reasons or misordered')
  if a==b=='NA':rows.append([k,w,', '.join(criteria),a,b,'—','—',x,y]);continue
  need(all(len(v)==4 and set(v)<=set('01') for v in (a,b)),'invalid mask')
  pts=[float(w)*v.count('1')/4 for v in (a,b)]
  weight+=float(w);sums=[i+j for i,j in zip(sums,pts)]
  items.append((f'{name} {pts[0]:g} → {pts[1]:g} / {w}',grid([['Criterion','Old','New']]+[[t,'✓' if i=='1' else '—','✓' if j=='1' else '—'] for t,i,j in zip(criteria,a,b)])+'<p><b>Original </b>'+esc(x)+'</p><p><b>Revision </b>'+esc(y)+'</p>'))
  rows.append([k,w,', '.join(criteria),a,b,*pts,x,y])
 need(weight>0,'no applicable rows')
 title='Comparison '+' → '.join(f'{v*100/weight:.1f}' for v in sums)
 out=Path(out);need(Path(o).resolve() not in out.resolve().parents,'external report required');out.mkdir(parents=True,exist_ok=False)
 table(out/'Scores.csv',rows);write(out/'index.html',layout(title,'Four equally weighted checks per dimension. ✓ supported, — insufficient evidence. Human ratings, calculated totals.',items,{'Details':'Scores.csv'}));print(title)
if __name__=='__main__':{'build':build,'compare':compare,'freeze':freeze}[sys.argv[1]](*sys.argv[2:])
