from playwright.sync_api import sync_playwright
import sys,json
def boot(p):
    b=p.chromium.launch();pg=b.new_page(viewport={'width':430,'height':800});pg.errs=[]
    pg.on('pageerror',lambda e:pg.errs.append(str(e)[:250]))
    pg.goto('http://localhost:8765/_ta.html');pg.wait_for_timeout(2500)
    pg.click('text=Misafir olarak oyna');pg.wait_for_timeout(800);pg.fill('input','Test')
    pg.evaluate("[...document.querySelectorAll('button')].filter(b=>b.offsetParent&&b.textContent.trim()=='Devam')[0].click()");pg.wait_for_timeout(2500)
    for t in ['[data-bt=start]','text=Maceraya başla']:
        try: pg.click(t,timeout=5000);pg.wait_for_timeout(1500)
        except Exception: pass
    pg.wait_for_timeout(4000)
    return b,pg
def st(pg):return pg.evaluate("window.__E('JSON.stringify({tut:S.tut,tab:tab,gold:Math.round(S.gold),eq:SLOTK.filter(k=>S.eq[k]).length,hp:S.up.hp,atk:S.up.atk,rubs:S.stats.rubs,draws:S.stats.draws||0,pals:Object.keys(S.pals).length,bosses:S.stats.bosses})')")
def tap(pg,n=3):
    for i in range(n): pg.mouse.click(300,690);pg.wait_for_timeout(900)
