# work/genlib.py — 생성기들이 같이 쓰는 작은 도우미(12/10).
import re


def put_css(head, css):
    """머리(<head> 부분)에 이 페이지만의 CSS 를 넣는다.
    예전에는 dotpadx.html 의 <style> 끝에 붙였는데, 12/09 공용 CSS 를 파일로 꺼낸 뒤 dotpadx 에 <style> 이 없어져
    replace('</style>') 가 아무 일도 안 해 페이지 CSS 가 통째로 빠졌다. <style> 이 없으면 site.css 링크 바로 뒤에 새로 만든다."""
    if '</style>' in head:
        return head.replace('</style>', css + '</style>', 1)
    m = re.search(r'<link rel="stylesheet" href="assets/site\.css\?v=[^"]*">\n?', head)
    at = m.end() if m else head.index('</head>')
    return head[:at] + '<style>' + css + '</style>' + head[at:]
