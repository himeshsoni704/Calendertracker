#!/usr/bin/env python3
"""Signals only: compare official website content hashes. Never infer new application deadlines."""
import json, os, hashlib, urllib.request, urllib.error, datetime, re, time, html
from pathlib import Path
ROOT=Path(__file__).resolve().parent
TARGETS=json.loads((ROOT/'monitor_targets.json').read_text())
OLD=json.loads((ROOT/'updates.json').read_text()) if (ROOT/'updates.json').exists() else {}
oldhash=OLD.get('hashes') or {}; hashes=oldhash.copy();changes=[];errors=0;checked=0
now=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
for row in TARGETS:
    url=row['url']; key=row['id']
    try:
        req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (compatible; InternshipMonitoring/1.0; personal research tracker)','Accept':'text/html'})
        with urllib.request.urlopen(req,timeout=14) as res:
            if 'text/html' not in res.headers.get('Content-Type','').lower():
                raise ValueError('Not an HTML page')
            content=res.read(1_000_000).decode('utf-8','ignore')
        # Strip scripts and dynamic markup; avoid treating timestamps as deadlines.
        content=re.sub(r'(?is)<script\b[^>]*>.*?</script>|<style\b[^>]*>.*?</style>','',content)
        content=html.unescape(re.sub(r'(?s)<[^>]+>',' ',content))
        content=re.sub(r'\s+',' ',content).strip()[:140_000]
        if len(content)<100: raise ValueError('Content too short to monitor')
        digest=hashlib.sha256(content.encode()).hexdigest()
        if key in oldhash and oldhash[key]!=digest:
            changes.append({'id':key,'name':row['name'],'url':url,'time':now,'type':'website_content_changed_unverified'})
        hashes[key]=digest;checked+=1
    except Exception as exc:
        errors+=1
        print('Unable to check',row['name'],type(exc).__name__,str(exc)[:90])
    time.sleep(0.4)
# Retain recent signals for discovery; do not create artificial or guaranteed deadlines.
recent=[]; seen=set()
for e in changes+(OLD.get('changes') or []):
    k=(e.get('id'),e.get('time'))
    if k not in seen:recent.append(e);seen.add(k)
updated={'last_run':now,'checked':checked,'errors':errors,'changes':recent[:40], 'hashes':hashes,
         'notes':'Detection of changes in HTML text only. It does not validate deadlines or application openings.'}
(ROOT/'updates.json').write_text(json.dumps(updated,indent=2,ensure_ascii=False)+'\n')
print('Checked',checked,'access errors',errors,'new changes',len(changes))
