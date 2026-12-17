import sys as _sys
if __name__ == '__main__' and '--force' not in _sys.argv:   # 은퇴(12/17) — 업계 기준: 원본은 하나(단일 원천)
    print('⚠ build.py 은퇴(12/17): 초기 시안 묶음 은 생성 뒤 html 에서 직접 다듬어 왔다(생성 결과와 다름). 지금 돌리면 그 고침이 사라진다.\n'
          '  고칠 때는 html 을 직접 고치고 python3 work/sync-all.py. 꼭 다시 만들어야 하면 --force 뒤 git diff 로 하나씩 확인.'); _sys.exit(0)
import re
T='/tmp/claude-0/s/547966584017/scratchpad/tab/package/icons/outline/'
def svg(n,size=20):
    s=open(T+n+'.svg').read()
    s=re.sub(r'<!--.*?-->','',s,flags=re.S)
    s=re.sub(r'\s+',' ',s).strip()
    s=re.sub(r'class="[^"]*"','class="ti"',s)
    s=re.sub(r'width="24" height="24"',f'width="{size}" height="{size}"',s)
    s=s.replace('stroke-width="2"','stroke-width="1.75"')
    s=s.replace('<svg ','<svg aria-hidden="true" ',1)
    s=s.replace('<path stroke="none" d="M0 0h24v24H0z" fill="none"/>','')
    return s
src=open('solutions.html').read()
main=open('work/tw-main.html').read()
css=open('work/tw-style.css').read()
js=open('work/tw-script.js').read()+'\n'+open('work/ill.js').read()
main=re.sub(r'\{\{i:([a-z0-9-]+)\}\}',lambda m:svg(m.group(1)),main)
js=re.sub(r'\{\{s:([a-z0-9-]+)\}\}',lambda m:svg(m.group(1),16),js)
HERO=open('work/hero-loader.js').read().replace('{{PAUSE}}',svg('player-pause',18)).replace('{{PLAY}}',svg('player-play',18))
out=src
out=re.sub(r'<title>.*?</title>','<title>Tactile Worlds · Dot Inc. (시안)</title>',out)
out=re.sub(r'<style>.*?</style>','<style>\n'+css+'</style>',out,flags=re.S)
s,e=out.index('<main id="main">'),out.index('</main>')+len('</main>')
end=out[out.index('<section class="sol-end"'):out.index('</main>')]
main=main.replace('</main>','  '+end+'</main>')
out=out[:s]+main+out[e:]
out=out.replace(' aria-current="page"','')
out=out.replace('<a href="tactileworlds.html">Tactile Worlds</a>','<a href="tactileworlds.html" aria-current="page">Tactile Worlds</a>')
out=out.replace('<a href="tactileworlds.html"><span class="n">03</span><span class="t">Tactile Worlds</span>','<a href="tactileworlds.html" aria-current="page"><span class="n">03</span><span class="t">Tactile Worlds</span>')
out=out.replace('<script src="assets/site.js?v=1215e" defer></script>','<script src="assets/site.js?v=1215e" defer></script>\n<script>\n'+js+'</script>\n<script type="module">\n'+HERO+'</script>')
open('tactileworlds.html','w').write(out)
print(len(out), out.count('aria-current="page"'), out.count('{{'))

s=open('tactileworlds.html').read()
a=s.index('<h2 id="endTitle">');e=s.index('<span class="contact">',a)
s=s[:a]+'<h2 id="endTitle">세상의 모든 그림을<br>손끝으로</h2>\n        <p>Tactile Worlds 사용료는 없습니다. AI는 이미 쓰고 있는 것을 그대로 씁니다.</p>\n        <div class="actions"><a class="btn btn-light" href="https://tactileworlds.com" target="_blank" rel="noopener">Tactile Worlds 가기</a><a class="btn btn-ghost" href="contact.html?type=b2b">도입 문의</a></div>\n        '+s[e:]
open('tactileworlds.html','w').write(s)
