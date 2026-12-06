"""Verify the committed corpus, source hashes, code integrity, and local media."""
from pathlib import Path
from collections import Counter
from html.parser import HTMLParser
import hashlib,json

ROOT=Path(__file__).resolve().parents[1]
class InspectHTML(HTMLParser):
    def __init__(self):
        super().__init__();self.code=[];self.images=[];self.links=[];self.ids=set();self.current=None
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag=='code':self.current=[]
        if tag=='img':self.images.append(attrs.get('src',''))
        if tag=='a':self.links.append(attrs.get('href',''))
        if attrs.get('id'):self.ids.add(attrs['id'])
    def handle_startendtag(self,tag,attrs):self.handle_starttag(tag,attrs)
    def handle_data(self,text):
        if self.current is not None:self.current.append(text)
    def handle_endtag(self,tag):
        if tag=='code' and self.current is not None:
            self.code.append(''.join(self.current));self.current=None

manifest=json.loads((ROOT/'sources/manifest.json').read_text(encoding='utf-8'))
python_file=ROOT/'sources/python-manifest.json'
if python_file.exists():manifest['documents']+=json.loads(python_file.read_text(encoding='utf-8'))['documents']
catalog=json.loads((ROOT/'public/docs/catalog.json').read_text(encoding='utf-8'))
assert {d['id'] for d in manifest['documents']}=={d['id'] for d in catalog['documents']},'Catalog coverage differs from the official snapshot'
assert len({d['id'] for d in catalog['documents']})==len(catalog['documents']),'Duplicate catalog ID'
assert len({d['key'] for d in catalog['documents']})==len(catalog['documents']),'Duplicate catalog key'
headings={entry['id']:{heading['id'] for heading in entry['headings']} for entry in catalog['documents']}
media=set();examples=0
for entry in manifest['documents']:
    source=ROOT/'sources/en'/(entry['id']+'.md')
    assert hashlib.sha256(source.read_bytes()).hexdigest()==entry['sha256'],f"Original source hash changed: {entry['id']}"
    doc=json.loads((ROOT/'public/docs'/(entry['id'].replace('/','--')+'.json')).read_text(encoding='utf-8'))
    assert doc['id']==entry['id']
    en=InspectHTML();en.feed(doc['en']);zh=InspectHTML();zh.feed(doc['zh'])
    assert Counter(en.code)==Counter(zh.code),f"Translated code differs: {entry['id']}"
    if entry['id'].startswith('python/'):
        assert headings[entry['id']]<=en.ids and headings[entry['id']]<=zh.ids,f"Missing bilingual section anchor: {entry['id']}"
        for link in en.links+zh.links:
            if link.startswith('#doc/'):
                target,_,anchor=link[5:].partition('#')
                assert target in headings and (not anchor or anchor in headings[target]),f"Broken Python page link: {entry['id']} -> {link}"
            elif link.startswith('#'):
                assert link[1:] in headings[entry['id']],f"Broken Python section link: {entry['id']} -> {link}"
            else:
                assert '/home/cpp//home/python/' not in link,f"Incorrect official Python path: {entry['id']} -> {link}"
    for image in en.images+zh.images:
        assert image.startswith('./docs/media/'),f'Remote image in offline corpus: {image}'
        assert (ROOT/'public'/image.removeprefix('./')).is_file(),f'Missing local image: {image}'
        media.add(image)
    examples+=len(en.code)
print(f'PASS: {len(manifest["documents"])} source hashes, {examples} preserved code fragments, {len(media)} local images.')
