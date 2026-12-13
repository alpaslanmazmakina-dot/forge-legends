cd /home/claude/forge-legends/kivilcim && python3 - <<'PY'
s=open('index.html').read()
i=s.index('\n})();',s.index('const GRKEY'))
open('_ta.html','w').write(s[:i]+'\nwindow.__E=c=>eval(c);'+s[i:])
PY
