#!/bin/bash
# Kivilcim hizli saglik testi: sozdizimi + acilis + konsol hatasi
cd /home/claude/forge-legends/kivilcim || exit 1
python3 - <<'P'
import re,subprocess,sys
s=open('index.html',encoding='utf8').read()
m=re.findall(r'<script[^>]*>(.*?)</script>',s,re.S)
open('/tmp/chk.js','w').write(m[-3])
r=subprocess.run(['node','--check','/tmp/chk.js'],capture_output=True,text=True)
print('SYNTAX', 'OK' if r.returncode==0 else 'HATA '+r.stderr[:300])
P
bash /home/claude/forge-legends/tools/mk.sh
(nohup python3 -m http.server 8765 >/dev/null 2>&1 &); sleep 1
timeout 100 python3 - <<'P'
import sys;sys.path.insert(0,'/home/claude/forge-legends/tools')
from play import *
with sync_playwright() as p:
    b,pg=boot(p)
    pg.wait_for_timeout(3000)
    print('ACILIS', st(pg)); print('HATALAR', pg.errs or 'yok'); b.close()
P
pkill -f "http.server 8765"; rm -f _ta.html
