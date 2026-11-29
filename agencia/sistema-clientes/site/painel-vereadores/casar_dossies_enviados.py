#!/usr/bin/env python3
# Gera dossies-enviados.json (aba "Dossiês enviados" do admin, Lindson 29/11/2026): lista oficial dele casada com os leads.
# Uso: python3 casar_dossies_enviados.py dossies-enviados.json
import json,re,unicodedata,glob,os,sys
P=os.environ.get('CENTRAL_PRIV','/home/user/centrallindsonalmeida'); W=os.path.dirname(os.path.abspath(__file__))
FEITOS="Acassio de Babalu, Adriana Machado Teixeira, Ailton Sampaio, Alcemir Costa, Amanda Pires, Amilton Fontes, Ana Célia, Angelita Martins, Auderisa, Berson do Posto, Bruno Perez, Celso Marcionilo, Charles Gutierre, Chiquim de Adão, Daluz Flor, Dionei Mendes, Domingos Alberto, Dorivanio Stein, Dr. Holanda, Dra. Giseli Araújo, Edidacio Lopes, Edinho Ruete, Edivar Ribeiro, Erlon Rocha, Euder Leite, Fabiana de Sandro, Prof. Fabiano Fubá, Fernandinho, Francisco do Robertão, Francisco Messias, Geovane Abreu, Geovane dos Santos, Hélio José dos Santos, Herlon Pereira, Hygo Contador, Ildecio de Oliveira, Jardel Barroso, Josias da Juco, Júlio Cézar Medeiros, Júnior Gama, Laci Júnior, Lázaro Martins, Leo Pinto, Marcos Moura, Mesaac Cirqueira, Ozima Cury Rad, Professor Daniel Fabri, Rafael Campaner, Raimundo Penha, Raniery Barros, Renata Morena, Renatinho, Ricardo Seidel, Saló Geré, Sandro do Proteção, Sara Ferreira, Professora Silene, Sormani Junior, Tássilo Weber, Thauana Padilha, Tiago da Serralheria, Ulga Freitas, Vereador Paulão".split(', ')
PEND="Jussara Caçapava, Moacir Batista, César Goleiro, Cleyton do Som, Adriano Furtado".split(', ')
TIT=r'^(vereador[a]?|ver|prof|professor[a]?|dr[a]?|pastor[a]?|irmao|irma|suplente)\b\.?\s*'
def n(s):
    s=unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower(); s=re.sub(r'[^a-z0-9 ]+',' ',s).strip()
    while re.match(TIT,s): s=re.sub(TIT,'',s).strip()
    return ' '.join(s.split())
src=open(P+'/functions/_sdr.js',encoding='utf-8').read()
L=[json.loads(l.rstrip().rstrip(',')) for l in src.splitlines() if l.startswith('{"id"')]
tse=json.load(open(W+'/tse2024.json'))['leads']
cand={}
for c in L:
    for v in {n(c['nome']), n((tse.get(c['id']) or {}).get('urna',''))}:
        if v: cand.setdefault(v,set()).add(c['id'])
pastas=[os.path.basename(p) for p in glob.glob(P+'/dados/clientes-arquivos/*') if glob.glob(p+'/*.pdf')]
def casa(nome):
    k=n(nome)
    if k in cand and len(cand[k])==1: return next(iter(cand[k])),'exato'
    t=set(k.split()); hits=set()
    for v,ids in cand.items():
        if t<=set(v.split()) or (len(set(v.split()))>=2 and set(v.split())<=t): hits|=ids
    if len(hits)==1: return hits.pop(),'parcial'
    if not hits and len(t)>=2:
        ig=[c['id'] for c in L if all(w in re.sub(r'[^a-z0-9]','',(c.get('ig') or '').lower()) for w in t)]
        if len(ig)==1: return ig[0],'instagram'
    return None,('ambiguo:'+','.join(sorted(hits)) if hits else 'sem')
def pasta(nome):
    k=n(nome).replace(' ','-'); return next((p for p in pastas if p==k or p.startswith(k+'-') or k.startswith(p+'-') or k.replace('-','')==p.replace('-','')),None)
out={'fonte':'Lista oficial do Lindson (29/11/2026): 63 dossiês feitos e enviados + 5 pendentes','regra':'lead casado pelo nome (exato ou todas as palavras) com _sdr.js e nome de urna TSE 2024; ambíguo ou sem par = null (sem lead na base)','enviados':[],'pendentes':[]}
for grp,lst in (('enviados',FEITOS),('pendentes',PEND)):
    for nm in lst:
        i,m=casa(nm); out[grp].append({'nome':nm,'leadId':i,'pasta':pasta(nm),'casamento':m})
        print(grp[:4],nm,'->',i,m,pasta(nm),file=sys.stderr)
json.dump(out,open(sys.argv[1],'w',encoding='utf-8'),ensure_ascii=False,indent=1)
