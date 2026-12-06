"""Populate a reviewable build-time translation cache using a local OPUS-MT model.

The model is not shipped with the application. HTML, code and numbers are guarded;
the checked-in cache makes ordinary builds independent of translation services.
"""
from pathlib import Path
import argparse,json,re,hashlib
from bs4 import BeautifulSoup
import ctranslate2,sentencepiece

ROOT=Path(__file__).resolve().parents[1]
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--model',type=Path,required=True);args=parser.parse_args()
    pending=json.loads((ROOT/'build/python-pending.json').read_text(encoding='utf-8'))
    target=ROOT/'sources/python-translation-cache.json'
    cache=json.loads(target.read_text(encoding='utf-8')) if target.exists() else {}
    source=sentencepiece.SentencePieceProcessor(model_file=str(args.model/'source.spm'))
    dest=sentencepiece.SentencePieceProcessor(model_file=str(args.model/'target.spm'))
    translator=ctranslate2.Translator(str(args.model),device='cpu',compute_type='int8',intra_threads=4)
    def translate(texts):
        tokens=[['>>cmn_Hans<<']+source.encode(text,out_type=str)+['</s>'] for text in texts]
        results=translator.translate_batch(tokens,beam_size=4,max_batch_size=32,max_decoding_length=512)
        return [dest.decode(r.hypotheses[0]) for r in results]
    # Translate only text nodes. Code, links, attributes and HTML structure never enter the model.
    trees={};texts={}
    number=r'(?<![A-Za-z_])[-+]?\d+(?:\.\d+)?(?:%|°)?(?![A-Za-z_])'
    for key,inner in pending.items():
        if key in cache:continue
        soup=BeautifulSoup(inner,'html.parser');trees[key]=soup
        for node in soup.find_all(string=True):
            if node.find_parent(['code','pre']) or not re.search('[a-zA-Z]{2,}',str(node)):continue
            text=str(node).strip()
            if text not in texts:texts[text]=None
    values=list(texts)
    for start in range(0,len(values),32):
        batch=values[start:start+32]
        for text,value in zip(batch,translate(batch)):
            # Reinsert numeric tokens exactly; retry around them if the model omitted or rewrote one.
            original=re.findall(number,text);translated=re.findall(number,value)
            if original!=translated:
                parts=re.split('('+number+')',text)
                prose=[p for i,p in enumerate(parts) if i%2==0 and re.search('[a-zA-Z]{2,}',p)]
                converted=iter(translate(prose))
                value=''.join(next(converted) if i%2==0 and re.search('[a-zA-Z]{2,}',p) else p for i,p in enumerate(parts))
            texts[text]=value
        if start%320==0:print('Translated text nodes:',min(start+32,len(values)),'/',len(values),flush=True)
    terminology={'大脑':'主控器','传动系':'传动系统','动力传动系统':'传动系统','传动系统统':'传动系统','驱动系统':'传动系统','自治':'自动','自主时期':'自动阶段','扭力':'扭矩','元组':'元组','回调功能':'回调函数','功能':'函数','布林':'布尔','驾驶员控制':'手动控制'}
    for key,soup in trees.items():
        for node in soup.find_all(string=True):
            if node.find_parent(['code','pre']) or str(node).strip() not in texts:continue
            original=str(node);value=texts[original.strip()]
            for a,b in terminology.items():value=value.replace(a,b)
            node.replace_with((' ' if original[:1].isspace() else '')+value+(' ' if original[-1:].isspace() else ''))
        cache[key]=str(soup)
    target.write_text(json.dumps(cache,ensure_ascii=False,indent=1),encoding='utf-8')
    print('Saved Python translations:',len(cache),flush=True)
if __name__=='__main__':main()
