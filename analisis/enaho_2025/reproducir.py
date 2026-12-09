"""ENAHO 2025. Produce resultados agregados de tenencia y parentesco."""
import argparse
import hashlib
import io
import json
from datetime import datetime, timezone
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pandas as pd

manifest = json.loads(Path(__file__).with_name("fuentes_1031.json").read_text(encoding="utf-8"))
ARCHIVOS = manifest["modulos"]
audit = []
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--insumos", type=Path, required=True, help="Carpeta con los ZIP originales del INEI.")
parser.add_argument("--salida", type=Path, required=True, help="Ruta del JSON agregado que se generará.")
parser.add_argument("--aceptar-reempaquetado", action="store_true",
                    help="Permite ZIP con huella distinta si el archivo Stata coincide byte por byte.")
parser.add_argument("--proveniencia", type=Path, help="Ruta opcional del registro de verificación de insumos.")
args = parser.parse_args()

hkey = ['conglome', 'vivienda', 'hogar']
pkey = hkey + ['codperso']


def read(module, columns):
    source = ARCHIVOS[module]
    archive = args.insumos / source["archivo"]
    payload = archive.read_bytes()
    zip_sha = hashlib.sha256(payload).hexdigest()
    identical_zip = zip_sha == source["sha256_zip"]
    if not identical_zip and not args.aceptar_reempaquetado:
        raise ValueError(f"La huella de {archive.name} difiere de la descarga utilizada en el artículo.")
    with ZipFile(io.BytesIO(payload)) as bundle:
        member = source["miembro"]
        if bundle.namelist().count(member) != 1:
            raise ValueError(f"{archive.name} debe contener una sola copia de {member}.")
        stata = bundle.read(member)
    data_sha = hashlib.sha256(stata).hexdigest()
    if data_sha != source["sha256_stata"]:
        raise ValueError(f"Cambió el contenido Stata de {archive.name}. Se requiere una revisión de los insumos.")
    audit.append(dict(modulo=source["modulo"], url=source["url"], archivo=archive.name,
                      miembro=member, sha256_zip_esperado=source["sha256_zip"], sha256_zip_observado=zip_sha,
                      sha256_stata=data_sha, reempaquetado=not identical_zip))
    return pd.read_stata(io.BytesIO(stata), columns=columns, convert_categoricals=False)


def singleton_mapping(clusters):
    collapsed = {}
    groups = list(clusters[clusters > 1].index)
    for lone in clusters[clusters == 1].index:
        department, level_text = lone.split('-')
        level = int(level_text)
        candidates = [
            group for group in groups
            if group.startswith(department + '-')
            and (int(group.split('-')[1]) <= 5) == (level <= 5)
        ]
        if not candidates:
            area = 'urbano' if level <= 5 else 'rural'
            raise ValueError(f"ENAHO módulo 100: departamento {department}, estrato {lone} con una sola UPM. "
                             f"Falta un estrato {area} del mismo departamento con al menos dos UPM.")
        collapsed[lone] = min(candidates, key=lambda group: (abs(int(group.split('-')[1]) - level), group))
    return collapsed


homes=read('01',hkey+['ubigeo','estrato','dominio','result','p105a','factor07'])
people=read('02',pkey+['p203','p204','p205','p206','p207','p208a','facpob07'])
edu=read('03',pkey+['p301a'])
for frame, keys in [(homes, hkey), (people, pkey), (edu, pkey)]:
    if frame.duplicated(keys).any():
        raise ValueError(f"Llave duplicada: {keys}")
res=((people.p204==1)&(people.p205==2)) | ((people.p204==2)&(people.p206==1))
resident=people[res].merge(edu,on=pkey,how='left',validate='1:1')
heads=people[people.p203==1].merge(edu,on=pkey,how='left',validate='1:1')[hkey+['p208a','p207','p301a']]
valid=homes[(homes.result.isin([1,2]))&(homes.p105a.isin(range(1,8)))&(homes.factor07>0)].copy()
valid['strata']=valid.ubigeo.str[:2]+'-'+valid.estrato.astype(str)
valid['urbano']=valid.estrato<=5
valid['strata_original'] = valid['strata']
clusters = valid[['strata', 'conglome']].drop_duplicates().groupby('strata').size()
collapsed = singleton_mapping(clusters)
valid['strata'] = valid['strata'].replace(collapsed)
valid['propia']=valid.p105a.isin([2,3,4])
valid['alquilada']=valid.p105a==1
valid['cedida']=valid.p105a.isin([5,6])
valid['otra']=valid.p105a==7
valid['pagada']=valid.p105a==2
valid['invasion']=valid.p105a==3
valid['plazos']=valid.p105a==4
h=valid.merge(heads,on=hkey,how='inner',validate='1:1')
people_context=resident.merge(valid[hkey+['strata','urbano','dominio','p105a','propia']],on=hkey,how='inner',validate='m:1')
people_context=people_context[(people_context.facpob07>0)&people_context.p208a.notna()].copy()
people_context['hijo_nieto']=people_context.p203.isin([3,5])
people_context['jefe_pareja']=people_context.p203.isin([1,2])
people_context['superior']=people_context.p301a.isin([8,10,11])
people_context['sin_superior']=people_context.p301a.isin([1,2,3,4,5,6,7,9,12])
h['superior']=h.p301a.isin([8,10,11])
h['sin_superior']=h.p301a.isin([1,2,3,4,5,6,7,9,12])
rng={'18–24':(18,24),'25–29':(25,29),'30–34':(30,34),'35–44':(35,44),'45–64':(45,64),'65 y más':(65,120)}

def setup(df):
    strata=df[['strata','conglome']].drop_duplicates()
    assert not strata.conglome.duplicated().any()
    return strata

def est(df,den,indicator,fac,psus):
    base=df[den].copy()
    w=base[fac]
    y=base[indicator].astype(float)
    ans=(w*y).sum()/w.sum()
    base['taylor']=w*(y-ans)/w.sum()
    ux=base.groupby(['strata','conglome'])['taylor'].sum()
    group=psus.join(ux.rename('taylor'),on=['strata','conglome']).fillna({'taylor':0})
    g=group.groupby('strata').taylor.agg(n='size',v='var')
    se=np.sqrt((g.n*g.v).fillna(0).sum())
    return [round(100*x,2) for x in (ans,max(0.,ans-1.96*se),min(1.,ans+1.96*se))]

def row(df, den, variables, fac, psus):
    counts = {key: int(df.loc[den, key].sum()) for key in variables}
    estimates = {key: est(df, den, key, fac, psus) for key in variables}
    for key in ('pagada', 'invasion', 'plazos'):
        if key in counts and min(counts[key], int(den.sum()) - counts[key]) < 30:
            estimates[key][1:] = [None, None]
    return dict(n=int(den.sum()), estimate=estimates, eventos=counts)


hp=setup(valid)
pp=setup(people_context)
var=['propia','pagada','invasion','plazos','alquilada','cedida','otra']
pv=['hijo_nieto','jefe_pareja','propia']
results={'quality':{'valid':len(valid),'with_age_head':len(h),'person_context':len(people_context),'without_educ_25_34':int((people_context.p208a.between(25,34)&people_context.p301a.isna()).sum()),'all':row(valid,valid.factor07>0,var,'factor07',hp)},'hogares':{},'personas':{}}
for name,(lo,hi) in rng.items():
    results['hogares'][name]=row(h,h.p208a.between(lo,hi),var,'factor07',hp)
for name in ('18–24','25–29','30–34'):
    lo,hi=rng[name]
    results['personas'][name]=row(people_context,people_context.p208a.between(lo,hi),pv,'facpob07',pp)
for name,flg in [('Con superior completa','superior'),('Sin superior completa','sin_superior')]:
    ha=h.p208a.between(25,34)&h[flg]
    pa=people_context.p208a.between(25,34)&people_context[flg]
    results['hogares'][f'25–34 / {name}']=row(h,ha,var,'factor07',hp)
    results['personas'][f'25–34 / {name}']=row(people_context,pa,pv,'facpob07',pp)
for name,codes in [('Técnica o no universitaria completa',[8]),('Universitaria completa o posgrado',[10,11])]:
    ha=h.p208a.between(25,34)&h.p301a.isin(codes)
    pa=people_context.p208a.between(25,34)&people_context.p301a.isin(codes)
    results['hogares'][f'25–34 / {name}']=row(h,ha,var,'factor07',hp)
    results['personas'][f'25–34 / {name}']=row(people_context,pa,pv,'facpob07',pp)
for nm,mask in [('Lima Metropolitana',h.dominio==8),('Otro urbano',h.urbano & (h.dominio!=8)),('Rural',~h.urbano)]:
    results['hogares'][f'25–34 / {nm}']=row(h,h.p208a.between(25,34)&mask,var,'factor07',hp)
for nm,mask in [('Mujeres',h.p207==2),('Varones',h.p207==1)]:
    results['hogares'][f'25–34 / {nm}']=row(h,h.p208a.between(25,34)&mask,var,'factor07',hp)

age_h = h.p208a.between(25, 34)
age_p = people_context.p208a.between(25, 34)
results['quality'].update({
    'hogares_25_34': int(age_h.sum()),
    'hogares_25_34_sin_educacion': int((age_h & h.p301a.isna()).sum()),
    'personas_25_34': int(age_p.sum()),
    'agrupacion_estrato_una_upm': collapsed,
    'upm': len(hp),
    'estratos_agrupados': hp.strata.nunique(),
})
results['hogares']['25–34 / Total'] = row(h, age_h, var, 'factor07', hp)

standard = h[age_h & (h.superior | h.sin_superior)].copy()
standard['celda'] = list(zip(
    np.where(standard.p208a < 30, '25–29', '30–34'),
    np.select([standard.dominio == 8, standard.urbano], ['Lima Metropolitana', 'Resto urbano'], default='Rural'),
    strict=True,
))
marginal = standard.groupby('celda').factor07.sum()
weights = marginal / marginal.sum()


def adjusted_proportion(education):
    group = standard[standard[education]].copy()
    group['own_weighted'] = group.factor07 * group.propia
    totals = group.groupby('celda').agg(den=('factor07', 'sum'), num=('own_weighted', 'sum'))
    cell_proportion = totals.num / totals.den
    value = float((weights * cell_proportion).sum())
    p_cell = standard.celda.map(cell_proportion)
    weight_cell = standard.celda.map(weights)
    derivative = (p_cell - value) / marginal.sum()
    derivative += standard[education] * weight_cell * (standard.propia - p_cell) / standard.celda.map(totals.den)
    return value, standard.factor07 * derivative


def adjusted_interval(value, derivative, original_strata=False):
    column = 'strata_original' if original_strata else 'strata'
    psus = valid[[column, 'conglome']].drop_duplicates()
    score = derivative.groupby([standard[column], standard.conglome]).sum().rename('score')
    clustered = psus.join(score, on=[column, 'conglome']).fillna({'score': 0})
    summary = clustered.groupby(column).score.agg(n='size', v='var')
    # Alternativa de sensibilidad: la UPM aislada contribuye cero a la varianza.
    standard_error = float(np.sqrt((summary.n * summary.v).sum(skipna=True)))
    return [round(100 * x, 4) for x in (value, value - 1.95996398454 * standard_error, value + 1.95996398454 * standard_error)]


upper, upper_deriv = adjusted_proportion('superior')
other, other_deriv = adjusted_proportion('sin_superior')
contrast = upper - other
contrast_deriv = upper_deriv - other_deriv
results['standardized'] = {
    'n': int(len(standard)),
    'pesos_celdas': [{'edad': age, 'ambito': area, 'peso': round(float(weight), 8)}
                   for (age, area), weight in weights.items()],
    'superior': adjusted_interval(upper, upper_deriv),
    'sin_superior': adjusted_interval(other, other_deriv),
    'diferencia_pp': adjusted_interval(contrast, contrast_deriv),
    'sensibilidad_upm_unica_varianza_cero_pp': adjusted_interval(contrast, contrast_deriv, original_strata=True),
}
provenance = args.proveniencia
if provenance is None and args.aceptar_reempaquetado:
    provenance = args.salida.with_name(args.salida.stem + '_proveniencia.json')
if provenance and provenance.resolve() == args.salida.resolve():
    parser.error("--salida y --proveniencia deben apuntar a archivos distintos.")
args.salida.parent.mkdir(parents=True, exist_ok=True)
args.salida.write_text(json.dumps(results, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
print(f"ENAHO {results['quality']['valid']} hogares, {results['quality']['person_context']} personas. Salida agregada {args.salida}")

if provenance:
    provenance.parent.mkdir(parents=True, exist_ok=True)
    provenance.write_text(json.dumps(
        dict(encuesta=manifest["encuesta"], verificacion_utc=datetime.now(timezone.utc).isoformat(),
             archivos=audit), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
