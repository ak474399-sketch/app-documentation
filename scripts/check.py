from docs import *
import tempfile
with tempfile.TemporaryDirectory() as t:
 d=Path(t);src=root/'assets/example.json';o=d/'guide';b=d/'snapshot.json'
 build(src,o);freeze(o,b)
 def reject(fn):
  try:fn()
  except ValueError:return
  raise AssertionError('expected rejection')
 broken=load(src);broken['rules'][0][5]='P404';write(d/'bad',json.dumps(broken))
 reject(lambda:build(d/'bad',d/'fail'))
 with (root/'references/scoring.csv').open() as f:rub=list(csv.reader(f))[1:]
 assert sum(int(x[1]) for x in rub)==100
 write(d/'ratings',json.dumps([[x[0],'1100','1111','a','b'] for x in rub]))
 compare(o,b,d/'ratings',d/'report')
 assert '50.0 → 100.0' in (d/'report/index.html').read_text()
 write(o/'Guide.md','modified');reject(lambda:compare(o,b,d/'ratings',d/'report2'))
 print('PASS: build, invalid link, score, frozen document')
