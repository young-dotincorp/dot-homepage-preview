import re,sys
sys.path.insert(0,'work')
T='/tmp/claude-0/s/547966584017/scratchpad/tab/package/icons/outline/'
def svg(n,size=20):
    s=open(T+n+'.svg').read()
    s=re.sub(r'<!--.*?-->','',s,flags=re.S); s=re.sub(r'\s+',' ',s).strip()
    s=re.sub(r'class="[^"]*"','class="ti"',s); s=re.sub(r'width="24" height="24"',f'width="{size}" height="{size}"',s)
    s=s.replace('stroke-width="2"','stroke-width="1.75"').replace('<svg ','<svg aria-hidden="true" ',1).replace('<path stroke="none" d="M0 0h24v24H0z" fill="none"/>','')
    return s
src=open('solutions.html').read()
main=re.sub(r'\{\{i:([a-z0-9-]+)\}\}',lambda m:svg(m.group(1)),open('work/pd-main.html').read())
css=open('work/page-base.css').read()+'\n'+open('work/pd-style.css').read(); js=open('work/pd-script.js').read()
out=re.sub(r'<title>.*?</title>','<title>Dot Pad X · Dot Inc. (시안)</title>',src)
out=re.sub(r'<style>.*?</style>','<style>\n'+css+'</style>',out,flags=re.S)
s,e=out.index('<main id="main">'),out.index('</main>')+len('</main>')
end=out[out.index('<section class="sol-end"'):out.index('</main>')]
main=main.replace('</main>','  '+end+'</main>')
out=out[:s]+main+out[e:]
out=out.replace(' aria-current="page"','')
out=out.replace('<a href="dotpadx.html">Products</a>','<a href="dotpadx.html" aria-current="page">Products</a>')
out=out.replace('<a href="dotpadx.html"><span class="n">01</span><span class="t">Products</span>','<a href="dotpadx.html" aria-current="page"><span class="n">01</span><span class="t">Products</span>')
out=out.replace('<script src="assets/site.js?v=1208t" defer></script>','<script src="assets/site.js?v=1208t" defer></script>\n<script>\n'+js+'</script>')
a=out.index('<h2 id="endTitle">');b=out.index('<span class="contact">',a)
out=out[:a]+'<h2 id="endTitle">차이를 느껴 보고,<br>직접 차이를 만드세요</h2>\n        <p>구매와 시연, 기관 도입은 닷이 빠르게 답변합니다.</p>\n        <div class="actions"><a class="btn btn-light" href="https://www.dotincorp.com/ko/contact" target="_blank" rel="noopener">구매 문의</a><a class="btn btn-ghost" href="https://www.dotincorp.com/ko/customer/reseller" target="_blank" rel="noopener">제품 구매처</a></div>\n        '+out[b:]
open('dotpadx.html','w').write(out)
print(len(out), out.count('aria-current="page"'), out.count('{{'))
