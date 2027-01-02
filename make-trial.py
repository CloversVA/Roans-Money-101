"""Make trial.html from index.html: same app, practice data only.
Run after every change:  python3 make-trial.py
"""
import re
s = open("index.html", encoding="utf-8").read()
# 1. never sync: no Firebase
s, n = re.subn(r"window\.MONEY_FIREBASE = \{.*?\n\}", "window.MONEY_FIREBASE = null", s, count=1, flags=re.S)
assert n == 1, "Firebase config not found"
# 2. own storage: every key gets "trial:" in front; falls back to memory if storage is blocked
shim = """<script>(function(){var P="trial:";function mk(){var m={};return{getItem:function(k){return k in m?m[k]:null},setItem:function(k,v){m[k]=String(v)},removeItem:function(k){delete m[k]},clear:function(){m={}},key:function(i){return Object.keys(m)[i]||null},get length(){return Object.keys(m).length}}}
["localStorage","sessionStorage"].forEach(function(n){var ok=false;try{var t=window[n];t.setItem(P+"t","1");t.removeItem(P+"t");ok=true}catch(x){}if(!ok){try{Object.defineProperty(window,n,{value:mk(),configurable:true})}catch(x){}}});
var SP=Storage.prototype,g=SP.getItem,st=SP.setItem,r=SP.removeItem;SP.getItem=function(k){return g.call(this,P+k)};SP.setItem=function(k,v){try{return st.call(this,P+k,v)}catch(x){}};SP.removeItem=function(k){return r.call(this,P+k)}})()</script>"""
i = s.index("<script")
s = s[:i] + shim + s[i:]
# 3. title, search blurb and a banner so it is never mistaken for the real app
s = s.replace("<title>Fhaye’s Money</title>", "<title>Fhaye’s Money · Trial</title>\n<meta name=\"claude:search\" content=\"A practice copy of a personal money tracker with budgets, bills, savings goals and a reading reward tracker. Data typed here stays in this browser only and never syncs. Use it to try features before using the real app.\">", 1)
s = s.replace("<body>", "<body><div style=\"position:sticky;top:0;z-index:9999;background:#ffb400;color:#1a1a1a;font:600 14px/1.3 system-ui,sans-serif;text-align:center;padding:6px 10px\">🧪 Trial site · practice only. Nothing here touches your real money or syncs.</div>", 1)
open("trial.html", "w", encoding="utf-8").write(s)
print("trial.html written,", len(s), "bytes")
