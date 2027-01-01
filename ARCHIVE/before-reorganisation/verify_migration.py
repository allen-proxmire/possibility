"""Checks the reorganisation of 1 January 2027 against the starting commit. Needs the Git history.
Run from the repository root: python3 -I ARCHIVE/before-reorganisation/verify_migration.py"""
import re, os, json, glob, subprocess, hashlib
import sys; SHA='7ce8c7f6598fa2a0b9516c5719c1c50e60f15432'
def orig(p): return subprocess.run(['git','show',f'{SHA}:{p}'],capture_output=True,text=True).stdout
def relink(text, new_dir):
    def f(m):
        tgt=m.group(2)
        if re.match(r'^(https?:|mailto:|#)',tgt): return m.group(0)
        path,_,anc=tgt.partition('#')
        if not path: return m.group(0)
        return f"{m.group(1)}({os.path.relpath(os.path.normpath(path),new_dir)}{'#'+anc if anc else ''})"
    return re.sub(r'(\])\(([^)\s]+)\)',f,text)
rep={}
# 1 archive
r=subprocess.run(['python3','-I','ARCHIVE/before-reorganisation/verify_archive.py'],capture_output=True,text=True); rep['archive']=r.stdout.strip().split('\n'); assert r.returncode==0
# 2 results: every original result's text present in exactly one note
s=orig('RESULTS.md'); st=[(int(m.group(1)),m.start()) for m in re.finditer(r'^\*\*(\d+)\. ',s,re.M)]
notes={p:open(p).read() for p in glob.glob('WORKSPACE/notes/*.md')}
allnotes=''.join(notes.values()); miss=[]; 
for i,(n,a) in enumerate(st):
    b=st[i+1][1] if i+1<len(st) else len(s); chunk=s[a:b]; m=re.search(r'^(?:---\s*$|#{2,3} )',chunk,re.M); body=chunk[:m.start()] if m else chunk
    body=relink(body,'WORKSPACE/notes').strip('\n')
    c=sum(t.count(body) for t in notes.values())
    if c!=1: miss.append((n,c))
rep['results_total']=len(st); rep['results_found_once']=len(st)-len(miss); rep['results_problems']=miss[:10]
# headings/intros between results
heads=[m.group(0) for m in re.finditer(r'^## .*$',s,re.M)]; rep['result_section_headings']=len(heads); rep['headings_missing_from_notes']=[h for h in heads if h not in allnotes and h not in ('## Established','## Conjectures','## Withdrawn or narrowed claims')]
# 3 notes: original note is a prefix of the new one
bad=[p for p in notes if not notes[p].startswith(orig(p).rstrip('\n'))]; rep['notes']=len(notes); rep['notes_original_text_intact']=len(notes)-len(bad); rep['notes_bad']=bad
# 4 rules
rs=orig('RULES.md'); ents=list(re.finditer(r'^\*\*([RGX]\d+[a-z]?)\*?\. ',rs,re.M)); marks=sorted([m.start() for m in ents]+[m.start() for m in re.finditer(r'^#{2,3} .*$',rs,re.M)])+[len(rs)]
det={p:open(p).read() for p in glob.glob('RULES/*.md')}; reg=open('RULES.md').read(); rm=[]
for e in ents:
    end=min(x for x in marks if x>e.start()); body=relink(rs[e.start():end],'RULES').strip('\n')
    if sum(t.count(body) for t in det.values())!=1 or f"[{e.group(1)}](" not in reg: rm.append(e.group(1))
rep['rules_total']=len(ents); rep['rules_ok']=len(ents)-len(rm); rep['rules_problems']=rm
ids=[e.group(1) for e in ents]; rep['R']=sum(i[0]=='R' for i in ids); rep['G']=sum(i[0]=='G' for i in ids); rep['X']=sum(i[0]=='X' for i in ids)
# 5 dialogue
d=''.join(open(p).read() for p in sorted(glob.glob('ARCHIVE/dialogue/*.md'))); en=sorted(int(x) for x in re.findall(r'^## (\d+)\. ',d,re.M)); rep['exchanges']=len(en); rep['exchanges_complete']=en==list(range(0,103))
idx=open('DIALOGUE.md').read(); rep['exchanges_indexed']=len(re.findall(r'^\| \d+ \| ',idx,re.M))
# 6 questions
q=''.join(open(p).read() for p in glob.glob('ARCHIVE/before-reorganisation/OPEN_QUESTIONS/*.md')); rep['questions']=len(set(re.findall(r'^\*\*Q(\d+)\. ',q,re.M))); rep['questions_indexed']=len(re.findall(r'^\| Q\d+ \| ',open('ARCHIVE/question-index.md').read(),re.M))
# 7 untouched files
ls=subprocess.run(['git','ls-tree','-r','--name-only',SHA],capture_output=True,text=True).stdout.split('\n')
keep=[p for p in ls if p and (p.startswith(('WORKSPACE/checks/','PAPERS/','NOTES/')) or p in ('START_HERE.md','LICENSE','WORKSPACE/REFERENCES.md'))]
ch=[p for p in keep if not os.path.exists(p) or subprocess.run(['git','diff','--quiet',SHA,'--',p]).returncode!=0]
rep['files_required_unchanged']=len(keep); rep['changed_or_missing']=ch
rep['scripts']=len([p for p in keep if p.endswith('.py')]); rep['outputs']=len([p for p in keep if p.endswith('.txt')])
# 8 links
def links(p):
    t=open(p).read(); out=[]
    for m in re.finditer(r'\]\(([^)\s]+)\)',t):
        tgt=m.group(1)
        if re.match(r'^(https?:|mailto:|#)',tgt): continue
        path,_,anc=tgt.partition('#'); full=os.path.normpath(os.path.join(os.path.dirname(p),path))
        if not os.path.exists(full): out.append((tgt,'missing'))
        elif anc and full.endswith('.md') and f'id="{anc}"' not in open(full).read(): out.append((tgt,'anchor'))
    return out
mds=[p for p in glob.glob('**/*.md',recursive=True) if not p.startswith(('ARCHIVE/before-reorganisation/','ARCHIVE/dialogue/'))]
broken={p:l for p in mds if (l:=links(p))}
rep['markdown_files_checked']=len(mds); rep['links_checked']=sum(len(re.findall(r'\]\(([^)\s]+)\)',open(p).read())) for p in mds); rep['files_with_broken_links']=len(broken)
rep['broken_examples']={p:l[:3] for p,l in list(broken.items())[:12]}

for k,v in rep.items(): print(k,':',v if not isinstance(v,(list,dict)) or len(str(v))<400 else str(v)[:400])
