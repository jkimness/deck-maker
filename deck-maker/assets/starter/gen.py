#!/usr/bin/env python3
# src/slides.html 을 만든다. 장을 고칠 때는 이 파일을 고치고 build.sh 를 돌린다.
# deck-maker 스타터 (2026-12-01). 함수 = 장 패턴. 아래 o 목록은 모든 함수와 모션의 견본이다. 새 덱은 o 목록만 바꾼다.
# 차트는 references/charts.md, 모션은 references/motion.md, 아이콘과 영상, QR 은 references/icons-media.md.
T = '덱 제목'  # 띠에 들어가는 덱 이름. 바꿔 쓴다.


def S(cls, body, src='제이킴모건', notes='', dark=False):  # 기본은 밝은 장 (네이비 기본). 간지, 표지만 dark=True
    sp = '' if src in ('', '제이킴모건', '내 추론') else '<span>%s</span>' % src
    b = '  <div class="band"><b>%s</b>%s<span class="pg"></span></div>\n' % (T, sp)
    n = '  <aside class="notes">%s</aside>\n' % notes if notes else ''
    return '<section class="slide %s%s">\n%s\n%s%s</section>\n\n' % ('dark ' if dark else '', cls, body, b, n)


def line(h, lb='', **k):
    l = '<div class="lb a">%s</div>' % lb if lb else ''
    return S('line', '  <div class="mid c">%s<h2>%s</h2></div>' % (l, h), **k)


def num(n, u, p, sub='', **k):
    s = '<p class="sub">%s</p>' % sub if sub else ''
    return S('num', '  <div class="mid c"><div class="n">%s<small>%s</small></div><p>%s</p>%s</div>' % (n, u, p, s), **k)


def vs(a, b, **k):
    def f(x, w):
        return '<div%s><div class="cond">%s</div><div class="n">%s<small>%s</small></div><p>%s</p></div>' % (
            (' class="win"' if w else ''), x[0], x[1], x[2], x[3])
    return S('vs', '  <div class="body">\n    %s\n    %s\n  </div>' % (f(a, 0), f(b, 1)), **k)


def rows(t, rs, cls='src', so='', **k):
    r = ''.join('    <div class="row"><span>%s</span><p>%s</p></div>\n' % x for x in rs)
    s2 = '    <div class="so">%s</div>\n' % so if so else ''
    return S(cls + (' ws' if so else ''), '  <div class="t">%s</div>\n  <div class="body">\n%s%s  </div>' % (t, r, s2), **k)


def day(t, cs, c3='', top='', so='', **k):
    c = ''.join('    <div class="c%s"><div class="n">%s</div><h3>%s</h3>%s</div>\n' % (
        ' hi' if x[3] else '', x[0], x[1], ('<p>%s</p>' % x[2] if x[2] else '')) for x in cs)
    st = ' style="top:%s"' % top if top else ''
    return S('day', '  <div class="t">%s</div>\n  <div class="body"%s><div class="axis"></div><div class="cols%s">\n%s  </div>%s</div>' % (
        t, st, c3, c, so), **k)


def bars(t, cs, so='', **k):
    c = ''.join('<div class="c%s"><div class="v">%s<small>%s</small></div><div class="bar" style="height:%dpx"></div></div>' % (
        ' hi' if x[5] else '', x[1], x[2], int(x[3] * (0.88 if so else 1))) for x in cs)
    xs = ''.join('<div><b>%s</b><span>%s</span></div>' % (x[0], x[4]) for x in cs)
    s2 = '<div class="so">%s</div>' % so if so else ''
    return S('bars ws' if so else 'bars', '  <div class="t">%s</div>\n  <div class="body"><div class="cols">%s</div><div class="xs">%s</div>%s</div>' % (t, c, xs, s2), **k)


def hyp(n, q, h, ev, **k):
    return S('hyp', '  <div class="mid"><div class="lb a">가설 %s</div><p class="q">%s</p><h2>%s</h2><p class="ev">%s</p></div>' % (n, q, h, ev), **k)

def pies(t, items, so='', **k):
    c = ''
    for lb, pc, sub, hi in items:
        l = 6.283 * 100 * pc / 100.0
        c += ('<div class="p%s"><svg viewBox="0 0 260 260"><circle class="bg" cx="130" cy="130" r="100"/>'
              '<circle class="fg" cx="130" cy="130" r="100" style="--l:%.1f"/>'
              '<text class="pc" x="130" y="152" text-anchor="middle">%d%%</text></svg><b>%s</b><span>%s</span></div>') % (
            ' hi' if hi else '', l, pc, lb, sub)
    s2 = '<div class="so">%s</div>' % so if so else ''
    return S('pies', '  <div class="t">%s</div>\n  <div class="body"><div class="cols">%s</div>%s</div>' % (t, c, s2), **k)


def lines(t, xs, series, ymax, so='', last_hi=False, ymin=0, unit='%', **k):
    x0, x1, y0, y1 = 150, 1090, 80, 430
    n = len(xs)
    px = [x0 + (x1 - x0) * i / (n - 1) for i in range(n)]
    g = '<line class="ax" x1="60" y1="%d" x2="1250" y2="%d"/>' % (y1 + 40, y1 + 40)
    g += ''.join('<text class="x" x="%d" y="%d">%s</text>' % (px[i], y1 + 92, xs[i]) for i in range(n))
    for sr in series:
        name, vals, hi, below = sr[:4]
        ndy = sr[4] if len(sr) > 4 else 0
        py = [y1 - (y1 - y0) * (v - ymin) / float(ymax - ymin) for v in vals]
        d = 'M' + ' L'.join('%.0f %.0f' % (px[i], py[i]) for i in range(n))
        g += '<g%s><path class="ln" pathLength="1" d="%s"/><g class="pt">' % (' class="hi"' if hi else '', d)
        for i in range(n):
            a = ' a' if (last_hi and i == n - 1) else ''
            g += '<circle class="dot" cx="%.0f" cy="%.0f" r="11"/><text class="v%s" x="%.0f" y="%.0f">%s%s</text>' % (
                px[i], py[i], a, px[i], py[i] + (62 if below else -28), vals[i], unit)
        if len(sr) > 5 and sr[5]:
            g += '<text class="sg" x="%.0f" y="%.0f">%s</text>' % ((px[-2] + px[-1]) / 2, (py[-2] + py[-1]) / 2 + (58 if below else -26), sr[5])
        if name:
            g += '<text class="nm" x="%.0f" y="%.0f">%s</text>' % (px[-1] + 70, py[-1] + 14 + ndy, name)
        g += '</g></g>'
    s2 = '<div class="so">%s</div>' % so if so else ''
    return S('lines', '  <div class="t">%s</div>\n  <div class="body"><svg viewBox="0 0 1408 580">%s</svg>%s</div>' % (t, g, s2), **k)


def steps(t, items, so='', **k):
    """클릭할 때마다 한 칸씩 나오는 장. items = [(큰 글, 작은 글), ...]. so 는 마지막 단계에 나오는 결론."""
    c = ''.join('<div class="c" data-at="%d"><h3>%s</h3><p>%s</p></div>' % (i + 1, a, b) for i, (a, b) in enumerate(items))
    s2 = '<div class="so" data-at="%d">%s</div>' % (len(items) + 1, so) if so else ''
    return S('steps', '  <div class="t">%s</div>\n  <div class="body"><div class="cols">%s</div>%s</div>' % (t, c, s2), **k)


def count(n, u, p, fix=0, ms=1400, **k):
    """큰 숫자가 0 에서 올라간다 (카운트업). n 은 최종 숫자."""
    return S('num', '  <div class="mid c"><div class="n"><span class="m-count" data-count="%s" data-fix="%d" data-ms="%d">0</span><small>%s</small></div><p>%s</p></div>' % (n, fix, ms, u, p), **k)


def race(t, a, b, so, **k):
    """막힌 길과 열린 길 비교 애니메이션 (약 10초 자동). a, b = (이름, 설명). CSS 는 head.html 의 .lastm."""
    def lane(c, nm, sub, gate, end):
        st = ''.join('<span class="st%s" style="left:%dpx"><i></i><b>%s</b></span>' % (' end' if x == 910 else '', x, w)
                     for x, w in ((0, '검색'), (310, '브랜드 방문'), (620, '연락'), (910, '구매')))
        return ('<div class="ln %s"><div class="who"><h3>%s</h3><p>%s</p></div><div class="trk"><i class="rail"></i>%s%s'
                '<span class="tok">AI</span>%s</div></div>') % (c, nm, sub, st, gate, end)
    ga = '<span class="gate wall"><em></em><small>Blocked</small></span>'
    gb = '<span class="gate door"><em class="d1"></em><em class="d2"></em><small>열린 문</small></span>'
    body = '  <div class="t">%s</div>\n  <div class="lm">%s%s</div>\n  <div class="so lmso">%s</div>' % (
        t, lane('a', a[0], a[1], ga, '<span class="res no">구매 못 함</span>'), lane('b', b[0], b[1], gb, '<span class="res ok">구매 완료</span>'), so)
    return S('lastm', body, **k)


o = []
o.append('''<section class="slide dark cover">
  <div class="mid">
    <div class="k">행사 이름</div>
    <h1>덱 제목<br>두 줄까지</h1>
    <div class="bar"></div>
    <div class="who">Session 3 제이킴모건</div>
  </div>
  <div class="band"><b>%s</b></div>
</section>

''' % T)
o.append(line('한 장에 한 문장,<br><b class="a">강조는 한 군데</b>', lb='주장 한 줄 (line)'))
o.append(count('1732', '회', '카운트업: 숫자가 0 에서 올라감 (count)', src='출처를 띠에'))
o.append(bars('막대가 자라는 장 (bars)', [('A', '12', '%', 180, '2024', 0), ('B', '19', '%', 285, '2025', 0), ('C', '27', '%', 405, '2026', 1)],
              so='막대는 아래에서 <b class="a">자란다</b>'))
o.append(pies('도넛이 그려지는 장 (pies)', [('가', 98, '광고 매출', 1), ('나', 76, '검색', 0), ('다', 40, '기타', 0)]))
o.append(lines('선이 그려지는 장 (lines)', ['1분기', '2분기', '3분기', '4분기'], [('', [19, 15, 11, 9], 0, 0, 0, '-2%p')], 25, last_hi=True))
o.append(steps('클릭마다 한 칸 (steps)', [('하나', '첫 클릭'), ('둘', '둘째 클릭'), ('셋', '셋째 클릭')], so='마지막 클릭에 <b class="a">결론 한 줄</b>'))
o.append(race('막힌 길과 열린 길 (race)', ('브랜드 A', '플랫폼 안에서만<br>연락 가능'), ('브랜드 B', '자사몰, 메신저에서도<br>연락 가능'),
              '끝까지 갈 수 있는 <b class="a">B</b> 를 고른다', src='가설'))

open(__file__.rsplit('/', 1)[0] + '/src/slides.html', 'w').write(''.join(o))
print('wrote', len(o), 'slides')
