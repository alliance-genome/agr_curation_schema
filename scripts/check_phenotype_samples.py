#!/usr/bin/env python3
"""Additional proposal checks; not a production identifier resolver or LinkML validator."""
import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
VOCAB=json.loads((ROOT/'docs/phenotype-proposal/vocabularies.json').read_text())
FIELDS={'phenotype_relation_name':'Phenotype relation','qualifier_tag_name':'Phenotype qualifier tag','perturbation_type_name':'Phenotype perturbation type','treatment_type_name':'Phenotype treatment type','measurement_type_name':'Phenotype measurement type','statistic_name':'Phenotype statistic type','mapping_type_name':'Phenotype target mapping type','derivation_type_name':'Phenotype derivation type','role_name':'Phenotype agent role','genetic_sex_name':'Genetic Sex'}
PAIRS=[('lower_bound','upper_bound'),('age_lower_days','age_upper_days'),('dose_lower_bound','dose_upper_bound'),('duration_lower_seconds','duration_upper_seconds')]
def check(data):
 errors=[]
 def walk(x,path=''):
  if isinstance(x,dict):
   for lo,hi in PAIRS:
    if lo in x and hi in x and x[lo]>x[hi]:errors.append(path+': '+lo+' exceeds '+hi)
   if 'numerator' in x and 'denominator' in x and x['numerator']>x['denominator']:errors.append(path+': numerator exceeds denominator')
   if 'qualifier_dto' in x and 'phenotype_qualifier_dtos' in x:errors.append(path+': legacy and plural qualifiers supplied together')
   for k,v in x.items():
    if k in FIELDS and v not in VOCAB[FIELDS[k]]['terms']:errors.append(path+'/'+k+': term absent from proposal vocabulary')
    if isinstance(v,list) and not v:errors.append(path+'/'+k+': empty list should be omitted')
    walk(v,path+'/'+k)
  elif isinstance(x,list):
   for i,v in enumerate(x):walk(v,path+'/'+str(i))
 walk(data)
 ids=[r.get('mod_internal_id',r.get('primary_external_id')) for k,rows in data.items() if k.endswith('_ingest_set') for r in rows]
 if len([x for x in ids if x])!=len(set(x for x in ids if x)):errors.append('Duplicate submitted record identities')
 return errors
if __name__=='__main__':
 paths=[Path(p) for p in sys.argv[1:]] or [ROOT/'examples/phenotype-proposal'/f'{m}.json' for m in ['FB','MGI','RGD','SGD','WB','XB','ZFIN','TEST']]
 all_errors=[]
 for p in paths:
  errors=check(json.loads(p.read_text()));all_errors.extend((str(p),e) for e in errors);print(p.name,':',len(errors),'semantic errors')
 for p,e in all_errors:print(p,e,file=sys.stderr)
 sys.exit(bool(all_errors))
