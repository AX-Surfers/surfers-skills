"""수강확인증 생성: python3 make_cert.py spec.json OUT_DIR -> 수강확인증_*.html, 수강확인증_*.pdf (수강생 1명당 A4 1장)"""
import json, sys, subprocess, html
from pathlib import Path

HERE = Path(__file__).parent
spec = json.load(open(sys.argv[1], encoding='utf-8'))
out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
e = lambda s: html.escape(str(s))

y, m, d = spec['date']  # [2026, 12, 10]
stamp = (HERE / 'signature.svg').read_text(encoding='utf-8')
issuer = e(spec.get('issuer', '서퍼스 (인트린직)'))

institution = e(spec.get('institution', '서퍼스 (인트린직)'))
fee = lambda st: f"{int(st.get('fee', spec.get('fee'))):,}원"

SHEET = f'''<div class="sheet"><table><colgroup><col style="width:36mm"><col></colgroup>
<tr><td class="head" colspan="2">수강확인증</td></tr>
<tr class="row"><td class="label">수강기관명</td><td class="val">{institution}</td></tr>
<tr class="row"><td class="label">과정명</td><td class="val">{e(spec['course'])}</td></tr>
<tr class="row"><td class="label">수강자명</td><td class="val">{{name}}</td></tr>
<tr class="row"><td class="label">수강기간</td><td class="val">{e(spec['hours'])}</td></tr>
<tr class="row"><td class="label">수강료</td><td class="val">{{fee}}</td></tr>
<tr><td class="foot" colspan="2">
<p>위와 같이 수강하였음을 증명합니다.</p>
<p>{y} 년 &nbsp; {m} 월 &nbsp; {d} 일</p>
<div class="issuer"><span>{issuer}</span><span class="stamp">(인){stamp}</span></div>
</td></tr></table></div>'''

students = spec['students']
sheets = '\n'.join(SHEET.replace('{name}', e(s['name'])).replace('{fee}', fee(s)) for s in students)
title = students[0]['name'] + (f' 외 {len(students) - 1}명' if len(students) > 1 else '')
page = (HERE / 'template.html').read_text(encoding='utf-8').replace('{{TITLE}}', e(title)).replace('{{SHEETS}}', sheets)

base = f'수강확인증_{title.replace(" ", "")}_{y}{int(m):02d}{int(d):02d}'
(out / f'{base}.html').write_text(page, encoding='utf-8')
subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '--headless', '--disable-gpu',
                '--no-pdf-header-footer', f'--print-to-pdf={out}/{base}.pdf', f'{out}/{base}.html'], capture_output=True)
print(json.dumps({'html': f'{out}/{base}.html', 'pdf': f'{out}/{base}.pdf', 'pages': len(students)}, ensure_ascii=False))
