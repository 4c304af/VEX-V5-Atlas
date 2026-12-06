"""Import every Python page from the official V5 search index."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import json, hashlib, argparse
from datetime import datetime, timezone
from import_docs import get, BASE, ROOT

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--refresh',action='store_true');args=parser.parse_args()
    target=ROOT/'sources/python-manifest.json'
    previous=json.loads(target.read_text(encoding='utf-8')) if target.exists() else None
    raw=get(BASE+'searchindex.js');index=json.loads(raw[raw.index('(')+1:raw.rindex(')')])
    if len(index['docnames'])!=len(index['titles']):raise ValueError('Invalid Python index')
    entries=[(n,t) for n,t in zip(index['docnames'],index['titles']) if n.startswith('home/python/')]
    import re
    assert 1<=len(entries)<=2000 and any(n=='home/python/index' for n,t in entries)
    assert len({n for n,t in entries})==len(entries)
    assert all(re.fullmatch(r'home/python/[A-Za-z0-9_-]+(?:/[A-Za-z0-9_-]+)*',n) and t.strip() for n,t in entries)
    def download(entry):
        name,title=entry;id=name.removeprefix('home/')
        path=ROOT/'sources/en'/(id+'.md');path.parent.mkdir(parents=True,exist_ok=True)
        if args.refresh or not path.exists():
            content=get(BASE+'_sources/'+name+'.md.txt')
            assert '<html' not in content[:300].lower() and re.search(r'^#\s+\S',content,re.M), name
            path.write_text(content,encoding='utf-8')
        return dict(id=id,title=title,source=BASE+name+'.html',sha256=hashlib.sha256(path.read_bytes()).hexdigest(),apiLanguage='python')
    with ThreadPoolExecutor(max_workers=6) as pool:docs=sorted(pool.map(download,entries),key=lambda d:d['id'])
    date=previous['snapshotDate'] if previous and previous['documents']==docs else datetime.now(timezone.utc).date().isoformat()
    target.write_text(json.dumps(dict(snapshotDate=date,origin=BASE+'home/python/index.html',documents=docs),ensure_ascii=False,indent=2),encoding='utf-8')
    print('Imported Python:',len(docs),'official pages')
if __name__=='__main__':main()
