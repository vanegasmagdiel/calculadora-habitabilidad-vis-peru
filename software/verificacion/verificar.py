#!/usr/bin/env python3
"""Regresión funcional de Calculadora VIS v3.0.4 en Chromium/Chrome con Playwright."""
import argparse
import csv
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
MAIN = ROOT / 'Calculadora_VIS_Peru_v3_0_4.html'
LIGHT = ROOT / 'Calculadora_VIS_Peru_v3_0_4_Ligera.html'
PDF = ROOT / 'Presentacion_VIS_Peru_27_paginas.pdf'
CASES = ROOT / 'fichas'
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--browser', help='Ruta de Chrome/Chromium. Si se omite, usa Chromium de Playwright.')
parser.add_argument('--out', type=Path, help='Carpeta para las evidencias generadas.')
args=parser.parse_args()
results=[]
def test(tid, issues, title, check):
    try:
        observed=check()
        record=dict(id=tid,fisuras=issues,title=title,verdict='OK',observed=observed)
    except Exception as err:
        record=dict(id=tid,fisuras=issues,title=title,verdict='FALLÓ',observed=f'{type(err).__name__}: {err}')
    results.append(record)
    print(f"[{record['verdict']}] {tid} {title}",flush=True)

def set_fields(page, **pairs):
    page.evaluate("""pairs => {
        for (const [id,value] of Object.entries(pairs)) {
            const element=document.getElementById(id);
            if (!element) throw Error('Campo inexistente: '+id);
            element.value=String(value);
        }
        document.getElementById('project').dispatchEvent(new Event('input',{bubbles:true}));
    }""",pairs)

def st(page):
    return page.evaluate("""()=>({
      value:result.value,coverage:result.coverage,interval:result.interval,band:result.band,preview:result.preview,
      na:result.na,measured:result.measured,local:result.local,dim:result.dims.map(x=>x.score),
      sensitivity:result.sensitivity,shortfalls:result.shortfalls,zeroDemand:result.zeroDemand,
      pending:result.pending.map(x=>x.id),rows:result.legal.rows,alerts:result.legal.alerts,
      origin: values.origin, fromExample:result.fromExample, critical:result.essentialMissing.map(m=>m.id),
      upper:result.upperShortfalls, catalogCoverage:result.catalogCoverage,
      gates:result.gateRows.map(x=>[x.id,x.status]),context:baseline?compareWithBase(values,result,baseline):null
    })""")

def rounded(x):
    return None if x is None else round(x,1)

def legal(s,name):
    return next(r for r in s['rows'] if r['title']==name)

def capture(page,button,output):
    with page.expect_download(timeout=10000) as event:
        page.locator(button).click()
    event.value.save_as(output)
    return output

def load(page,path,message):
    page.locator('#case-file').set_input_files(str(path))
    expect(page.locator('#file-status')).to_contain_text(message,timeout=10000)

with TemporaryDirectory(prefix='verificacion-vis-') as temp, sync_playwright() as pw:
    out=(args.out or Path(temp)).resolve()
    out.mkdir(parents=True,exist_ok=True)
    kw={'executable_path':args.browser} if args.browser else {}
    browser=pw.chromium.launch(headless=True,**kw)
    context=browser.new_context(locale='es-PE',timezone_id='America/Lima',accept_downloads=True,
                                viewport={'width':1400,'height':900})
    requests=[]
    def deny_external(route):
        requests.append(route.request.url)
        route.abort()
    context.route(re.compile(r'^https?://'),deny_external)
    page=context.new_page()
    page.set_default_timeout(4500)
    errors=[]
    page.on('pageerror',lambda msg:errors.append(str(msg)))
    reference=datetime(2026,12,6,14,tzinfo=timezone.utc)
    page.clock.set_fixed_time(reference)
    page.goto(MAIN.as_uri(),wait_until='load')
    def example(letter):
        page.locator('#'+ 'example-'+letter.lower()).click()
    def clear():
        page.locator('#clear').click()
    def action(btn):
        page.locator('#'+btn).click()
    def core(**opts):
        clear()
        set_fields(page,stage='demo',**opts)
        return st(page)

    def review_data(letter='A',stage='delivery'):
        i=0 if letter=='A' else 1
        record=page.evaluate('i=>({...examples[i]})',i)
        doc='Informe técnico | 2026-12-01 | folio 12'
        if stage=='design':
            doc='Informe de diseño | 2026-12-01 | folio 12'
        record.update(stage=stage,normDate='2026-11-20',period='Abril de 2026',
                      name=f'{letter} · revisión de expediente', location='Sector de A y B',context='')
        record.update({k:doc for k in ['legal_license','legal_program']})
        for k in ['risk','structure','potable','sewage','electric','access']:
            record[k]='plan' if stage=='design' else 'ok'
            record['gate_'+k]=doc
            record['kind_'+k]='design' if stage=='design' else 'operation'
        return record

    def confirm(role='tecnico', date='2026-12-06'):
        set_fields(page,reviewRole=role,reviewDate=date,reviewScope='integral')
        page.locator('#review').select_option('yes')

    def legacy_origin_file(record,version,name):
        path=Path(temp)/name
        d={key:str(v) for key,v in record.items()}
        entries={'escenario':dict(sorted(d.items())),'base':None}
        digest=hashlib.sha256(json.dumps(entries,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
        payload={'formato':'calculadora-vis-peru','version':3,'generado':'2026-12-06T14:00:00Z',
                 'motor':{'version':version,'sha256':'cbcfd42bb123a7e3162af468c284a8b1f730b116fc2abef79814c396812a7dfa'},
                 'corte_normativo':'2026-12-06','huella_entradas':digest,**entries}
        path.write_text(json.dumps(payload,ensure_ascii=False))
        return path

    def legacy(scenario,name):
        path=Path(temp)/name
        path.write_text(json.dumps({'formato':'calculadora-vis-peru','version':2,
            'escenario':{k:str(v) for k,v in scenario.items()}},ensure_ascii=False))
        return path

    def initial():
        assert page.locator('#profile').input_value()==''
        assert page.locator('#pdf-frame').get_attribute('src') is None
        assert page.locator('#pdf-select option').count()==27
        assert not requests
        return {'edición_integrada_bytes':MAIN.stat().st_size,'visor_bajo_demanda':True}
    test('T00',['F17'],'Carga autónoma y visor diferido',initial)

    def original_a():
        example('a')
        a=st(page)
        assert rounded(a['value'])==67 and list(map(rounded,a['dim']))==[74.3,69.4,72.2,57.3,83.3,33.3]
        assert list(map(rounded,a['sensitivity']))==[64.7,69.0]
        return {'índice':rounded(a['value']),'dimensiones':list(map(rounded,a['dim']))}
    test('T01',[],'Ejemplo A conserva perfil y sensibilidad publicados',original_a)

    def original_b():
        example('a')
        action('keep')
        example('b')
        b=st(page)
        assert rounded(b['value'])==97 and rounded(b['context']['diff'])==30 and rounded(b['context']['parkDiff'])==3.6
        return {'índice':97.0,'variación':30.0,'parque':3.6}
    test('T02',['F05'],'Ejemplo B y comparación válida A → B',original_b)

    def thousands():
        example('a')
        assert '2\u202f700,0 m²' in page.locator('#result-metrics').inner_text()
        return '2 700,0 m²'
    test('T03',[],'Formato de miles y coma decimal',thousands)

    def omission():
        example('a')
        set_fields(page,priv='',service='',culture='')
        s=st(page)
        assert s['value'] is None and list(map(rounded,s['interval']))==[57.9,76.2]
        assert rounded(s['coverage']*100)==81.7 and s['band']=='Clasificación abierta por datos faltantes'
        return {'intervalo':list(map(rounded,s['interval'])),'cobertura':81.7}
    test('T04',['F01'],'Omisiones producen intervalo y clasificación abierta',omission)

    def projected():
        clear()
        set_fields(page,**review_data(stage='design'))
        confirm()
        s=st(page)
        assert rounded(s['value'])==67 and all(status=='projected' for _,status in s['gates'])
        expect(page.locator('#score-band')).to_contain_text('Índice proyectado')
        set_fields(page,stage='delivery')
        assert st(page)['value'] is None
        return '67,0 proyectado; en Entrega la evidencia de diseño queda pendiente.'
    test('T05',['F03','F06'],'Anteproyecto proyectado y Entrega diferenciada',projected)

    def local_targets():
        example('a')
        changes={'area':8,'parkt':20,'school':25,'health':30,'bus':20,'park':2,'waterh':16,'cap':50}
        set_fields(page,**{'t_'+k:v for k,v in changes.items()})
        assert st(page)['local'] is None and rounded(st(page)['value'])==67
        set_fields(page,**{'why_'+k:'Justificación para el ámbito del estudio' for k in changes})
        s=st(page)
        assert rounded(s['local'][0])==79.6 and rounded(s['value'])==67
        expect(page.locator('#local-score')).to_contain_text('Metas locales (8)')
        return {'piloto':67.0,'local':79.6,'justificaciones':8}
    test('T06',['F02'],'Metas locales con justificación individual y piloto visible',local_targets)

    def priority_income():
        clear()
        set_fields(page,stage='design',normDate='2026-12-06',profile='avnpu',ifm=2700,
                   ifmLimit=3715,ifmSource='Convocatoria AVN | 2026-12-04 | art. 5')
        s=st(page)
        row=legal(s,'IFM VIS priorizada')
        assert row['state']=='fail' and row['limit']==2071
        assert not any(r.get('limit')==3715 for r in s['rows'])
        assert any('no sustituye' in x for x in s['alerts'])
        return {'IFM':2700,'límite':2071,'estado':'Por resolver'}
    test('T07',['F07'],'El IFM de VIS priorizada prevalece sobre un tope general',priority_income)

    def missing_ifm_source():
        clear()
        set_fields(page,stage='design',normDate='2026-12-06',profile='avnu',ifm=3600,ifmLimit=3000)
        s=st(page)
        assert legal(s,'IFM general AVN')['state']=='pass'
        assert not any(r.get('limit')==3000 for r in s['rows'])
        assert any('se ignora' in note for note in s['alerts'])
        set_fields(page,stage='demo')
        assert any('se ignora' in note for note in st(page)['alerts'])
        return 'Tope adicional ignorado con aviso. Conserva S/ 3 715 también en el modo didáctico.'
    test('T08',['F07'],'Tope adicional sin fuente produce aviso',missing_ifm_source)

    def zero_demand():
        example('a')
        set_fields(page,demand=0,places=20)
        assert st(page)['value'] is None
        set_fields(page,demandEvidence='Texto sin fecha ni localizador')
        assert st(page)['value'] is None
        set_fields(page,demandEvidence='Censo de matrícula | 2026-12-01 | acta 11')
        s=st(page)
        assert s['zeroDemand'] and s['na']==1 and s['measured']==21
        assert s['coverage']==1 and rounded(s['catalogCoverage']*100)==96.7
        expect(page.locator('#coverage')).to_contain_text('21 de 22')
        assert page.locator('#auto-cap').text_content()=='Sin brecha por demanda'
        set_fields(page,demand='')
        s=st(page)
        assert not s['zeroDemand'] and s['interval'] is not None and s['na']==0
        return 'Cero acreditado excluye la métrica. Demanda vacía produce intervalo.'
    test('T09',['F01','F14'],'Cero acreditado y demanda desconocida tienen tratamientos distintos',zero_demand)

    def note_limit():
        example('a')
        assert page.locator('#context').get_attribute('maxlength')=='5000'
        set_fields(page,context='á'*5200)
        action('save-case')
        expect(page.locator('#file-status')).to_contain_text('Corrige los campos marcados')
        set_fields(page,context='á'*5000)
        p=capture(page,'#save-case',Path(temp)/'T10.json')
        assert len(json.loads(p.read_text())['escenario']['context'])==5000
        return 'Límite visible. Se guardan 5 000 caracteres y se rechazan 5 200.'
    test('T10',['F12'],'Límite explícito de nota y guardado en el límite',note_limit)

    def csv_schema():
        example('a')
        p=capture(page,'#export',out/'T11_Ejemplo_A.csv')
        with p.open(encoding='utf-8-sig',newline='') as input_csv:
            rows=list(csv.DictReader(input_csv,delimiter=';'))
        index=next(r for r in rows if r['Elemento']=='Índice piloto')
        gate=next(r for r in rows if r['Sección']=='Condición crítica')
        assert all(len(r)==12 and None not in r and None not in r.values() for r in rows)
        assert index['Valor']=='67,02' and gate['Meta o umbral']=='' and gate['Estado']=='Alcanza la referencia'
        return {'columnas':12,'índice':index['Valor'],'estado_en_columna_propia':True}
    test('T11',['F10'],'CSV UTF-8, esquema estable, coma decimal y dos decimales',csv_schema)

    def invalid_export():
        example('a')
        set_fields(page,people=-3)
        expect(page.locator('#export')).to_be_disabled()
        expect(page.locator('#export-status')).to_contain_text('Corrige')
        assert st(page)['value'] is None
        return 'Exportación deshabilitada. Índice suspendido.'
    test('T12',['F01','F10'],'Entrada inválida suspende índice y CSV',invalid_export)

    def printable():
        example('a')
        set_fields(page,name='Ejemplo A - prueba de impresión',location='Sector del ejemplo A',normDate='2026-12-06')
        page.locator('#include-print').check()
        path=out/'T13_Diagnostico_impreso.pdf'
        page.pdf(path=path,prefer_css_page_size=True,print_background=True)
        txt=subprocess.run(['pdftotext','-layout',str(path),'-'],check=True,capture_output=True,text=True).stdout
        targets=['Ejemplo A - prueba de impresión','Sector del ejemplo A','Ejercicio hipotético','Fecha de emisión','3.0.4','Corte de referencias','Entradas registradas']
        assert all(x in txt for x in targets),[x for x in targets if x not in txt]
        page.locator('#include-print').uncheck()
        second=Path(temp)/'T13-breve.pdf'
        page.pdf(path=second,prefer_css_page_size=True)
        concise=subprocess.run(['pdftotext',str(second),'-'],check=True,capture_output=True,text=True).stdout
        assert 'Entradas registradas' not in concise and 'Ejemplo A - prueba de impresión' in concise
        return {'cabecera_antes_de_publicar':targets,'entradas_opcionales':True}
    test('T13',['F09'],'PDF con proyecto, ámbito, fase, fecha, versión y opción de entradas',printable)

    def changes_comparison():
        controls=[('people','6'),('profile','csp'),('net','2600'),('ifm','2600'),('users','1500'),
                  ('demand','110'),('period','Otro año'),('route','Ciclovía'),('facility','Hospital del sector'),
                  ('stage','delivery'),('accessNeed','no')]
        for field,value in controls:
            clear()
            example('a')
            action('keep')
            example('b')
            set_fields(page,**{field:value})
            c=st(page)['context']
            assert c['diff'] is None,field
            if field in ('period','users'):
                assert c['parkDiff'] is None,field
        return {'cambios_probados':[k for k,_ in controls]}
    test('T14',['F05'],'Suspende cada comparación con contexto cambiado',changes_comparison)

    def example_as_delivery():
        example('b')
        set_fields(page,stage='delivery')
        assert st(page)['value'] is None and st(page)['fromExample']
        expect(page.locator('#safety-summary')).to_contain_text('marca de ejemplo')
        expect(page.locator('#recover-origin')).to_be_hidden()
        return 'La procedencia didáctica sigue visible y suspende el resultado.'
    test('T15',['F03'],'Un caso didáctico no se certifica como Entrega',example_as_delivery)

    def locator():
        example('a')
        set_fields(page,gate_risk='x')
        assert st(page)['value'] is None and 'risk' in st(page)['pending']
        set_fields(page,gate_risk='xxxx | 2026-01-01 | xx')
        assert st(page)['value'] is None and 'risk' in st(page)['pending']
        set_fields(page,gate_risk='Informe de riesgo | 2026-02-30 | folio 15')
        assert st(page)['value'] is None
        set_fields(page,gate_risk='Informe de riesgo | 2026-12-01 | folio 15')
        assert rounded(st(page)['value'])==67
        return 'Probados localizador trivial, fecha imposible y localizador estructurado.'
    test('T16',['F03'],'Localizador con documento, fecha válida y referencia',locator)

    def special():
        s=core(profile='avnau',built=42,bedrooms=2,price=100000,saving=0,special='ok',bfh=62700)
        assert legal(s,'Ahorro mínimo AVN')['state']=='fail'
        assert legal(s,'BFH AVN · monto declarado')['limit']==62700
        set_fields(page,saving=3000)
        assert legal(st(page),'Ahorro mínimo AVN')['state']=='pass'
        set_fields(page,profile='avn50u',built=50,bedrooms=2)
        assert legal(st(page),'Dormitorios exigibles')['state']=='pass'
        set_fields(page,profile='avn50m')
        assert legal(st(page),'Dormitorios exigibles')['state']=='fail'
        set_fields(page,bedrooms=3)
        assert legal(st(page),'Dormitorios exigibles')['state']=='pass'
        return 'AVN accesible verifica ahorro y BFH. Anexo 6: dos dormitorios en unifamiliar y tres en multifamiliar de 50 m².'
    test('T17',['F08'],'Ficha AVN especial verifica requisitos, ahorro y BFH',special)

    def roundtrip():
        clear()
        example('a')
        action('keep')
        example('b')
        before=st(page)
        path=capture(page,'#save-case',out/'T18_Ejemplos_AB_v3.json')
        saved=json.loads(path.read_text())
        assert saved['version']==3 and saved['corte_normativo']=='2026-12-06' and saved['generado']
        assert len(saved['motor']['sha256'])==64 and len(saved['huella_entradas'])==64
        clear()
        load(page,path,'con su base')
        after=st(page)
        assert before['value']==after['value'] and before['context']==after['context']
        assert rounded(after['context']['diff'])==30
        return {'motor':saved['motor']['version'],'delta':rounded(after['context']['diff']),'huella':saved['huella_entradas']}
    test('T18',['F05','F12'],'Ida y vuelta JSON conserva índice, base, variaciones y metadatos',roundtrip)

    def legacy_without_base():
        example('a')
        d=page.evaluate("()=>Object.fromEntries(Object.entries(readCurrent()).filter(([id])=>id!=='origin'))")
        load(page,legacy(d,'A_v2_sin_base.json'),'Importada desde v2')
        s=st(page)
        assert s['context'] is None and rounded(s['value'])==67 and s['origin']=='example'
        return 'A v2 carga sin base y conserva 67,0 y procedencia didáctica.'
    test('T19',['F12'],'A en formato v2 sin clave base',legacy_without_base)

    def safe_text():
        example('a')
        set_fields(page,name='<b>Texto literal</b>',location='=42')
        expect(page.locator('#print-id')).to_contain_text('<b>Texto literal</b>')
        assert page.locator('#print-id b').count()==0
        p=capture(page,'#export',Path(temp)/'T20.csv')
        with p.open(encoding='utf-8-sig',newline='') as f:
            location=next(r for r in csv.DictReader(f,delimiter=';') if r['Elemento']=='location')
        assert location['Valor']=="'=42"
        return 'Etiqueta tratada como texto y expresión simple preservada como texto de hoja de cálculo.'
    test('T20',['F10'],'Serialización segura de texto en HTML y CSV',safe_text)

    def neutral():
        original_b()
        clear()
        clean=st(page)
        assert page.locator('#profile').input_value()=='' and clean['context'] is None and not clean['rows']
        assert clean['origin']=='' and not clean['fromExample'] and page.locator('#origin').count()==0
        set_fields(page,**review_data(letter='B'))
        confirm()
        assert rounded(st(page)['value'])==97 and not st(page)['fromExample']
        return 'Limpiar reinicia la procedencia; se admite completar una ficha tras usar un ejemplo.'
    test('T21',['F15','G03'],'Limpiar elimina procedencia, modalidad y base',neutral)

    def floor():
        example('b')
        set_fields(page,people=7)
        assert rounded(st(page)['value'])==93.5 and st(page)['band']=='Desempeño intermedio'
        set_fields(page,people=8)
        s=st(page)
        assert rounded(s['value'])==92.3 and s['band']=='Brechas relevantes' and s['shortfalls']
        set_fields(page,t_area=8,why_area='Criterio local con fuente documentada')
        assert st(page)['band']=='Brechas relevantes' and st(page)['shortfalls']==s['shortfalls']
        example('b')
        set_fields(page,waterh=11,people=4,t_waterh=8,why_waterh='Criterio local con fuente documentada')
        assert 'agua' in st(page)['shortfalls'][0] and st(page)['band']=='Brechas relevantes'
        return {'puntaje_bruto':92.3,'clasificación':'Brechas relevantes','protege_frente_a_metas_locales':True}
    test('T22',['F04','G04'],'Pisos fijos por persona, dormitorio y agua limitan la banda',floor)

    def expired():
        try:
            page.clock.set_fixed_time(datetime(2027,1,8,14,tzinfo=timezone.utc))
            clear()
            expect(page.locator('#cut-status')).to_contain_text('Corte vencido')
            s=page.evaluate("""()=>[Object.keys(PARAMS).length,
                    Object.values(PARAMS).every(p=>p.unit&&p.ref&&p.article&&p.from&&p.until),
                    cutNotice('2026-12-06')]""")
            assert s[0]>=40 and s[1] and 'Cotejo de referencia' in s[2]
            return {'parámetros':s[0],'aviso_2027':True}
        finally:
            page.clock.set_fixed_time(reference)
            clear()
    test('T23',['F11'],'Registro de reglas y calendario de revisión efectivo',expired)

    def invalid_comfort():
        example('a')
        set_fields(page,temp=150)
        assert st(page)['value'] is None and st(page)['interval'] is None
        expect(page.locator('#bad-values')).to_contain_text('Horas ocupadas')
        set_fields(page,temp=70)
        assert rounded(st(page)['value'])==67
        return '150 % suspende. Corregir a 70 % restaura 67,0.'
    test('T24',['F01'],'Valor fuera de rango suspende puntaje e intervalo',invalid_comfort)

    def avn_bounds():
        observed={}
        for a,expected in [(24.99,False),(25,True),(34.99,True),(35,False)]:
            s=core(profile='avntr',built=a,price=106000,trans='ok')
            rows=[legal(s,i)['state'] for i in ['Área techada','Área techada · límite exclusivo transitorio','Precio máximo AVN']]
            assert (all(i=='pass' for i in rows))==expected,(a,rows)
            observed[str(a)]=rows
        assert legal(core(profile='avntr',built=25,price=106000.01,trans='ok'),'Precio máximo AVN')['state']=='fail'
        assert legal(core(profile='avnqu',built=39.99,price=130000,special='ok'),'Precio máximo AVN')['state']=='pending'
        assert legal(core(profile='avnqu',built=40,price=136100,special='ok'),'Precio máximo AVN')['state']=='pass'
        return observed
    test('T25',['F08'],'Fronteras AVN de área, precio y quinta progresiva',avn_bounds)

    def csp_th():
        s=core(profile='csp',built=35,bedrooms=2,work=30000,landVal=5475,saving=2475,thType='3',
               thArea=10000,thRec=800,thZone=100,thEdu=200,thOther=200)
        assert legal(s,'Valor obra + autovalúo · mínimo')['limit']==35475
        assert legal(s,'Valor obra + autovalúo · máximo')['limit']==110000
        assert legal(s,'Ahorro general CSP')['limit']==2475
        row=legal(s,'Aportes TH.010 · total de referencia')
        assert row['limit']==1300 and row['state']=='pass'
        return {'CSP':[35475,110000,2475],'TH.010_tipo3':1300}
    test('T26',['F08','F11'],'Regresión CSP y cálculo de la TH.010 Tipo 3',csp_th)

    def evidence_real():
        clear()
        set_fields(page,stage='delivery',risk='ok',kind_risk='design',gate_risk='Informe 123 | 2026-12-06 | folio 4')
        assert 'risk' in st(page)['pending']
        set_fields(page,kind_risk='operation')
        assert 'risk' not in st(page)['pending']
        set_fields(page,accessNeed='no')
        assert 'access' in st(page)['pending']
        set_fields(page,kind_access='operation',gate_access='Acta del hogar | 2026-12-06 | sección 4')
        assert dict(st(page)['gates'])['access']=='scope'
        return 'Diseño insuficiente para Entrega. Exención de ruta solo con evidencia.'
    test('T27',['F03','F06'],'Procedencia de evidencia y necesidad de accesibilidad',evidence_real)

    def sensitivity():
        example('a')
        a=page.evaluate('sampleSensitivity(result)')
        b=page.evaluate('sampleSensitivity(result)')
        assert a==b and a['seed']==26412026 and a['runs']==1000
        assert a['geo']['p50']<a['arith']['p50'] and a['arith']['p05']<a['arith']['p95']
        action('sensitivity-run')
        expect(page.locator('#sensitivity-detail')).to_contain_text('1'+'000 simulaciones')
        set_fields(page,priv='',service='',culture='')
        assert page.evaluate('sampleSensitivity(result).arith.p50')!=a['arith']['p50']
        return a
    test('T28',['F16'],'Sensibilidad de método y faltantes con semilla reproducible',sensitivity)

    def na_only():
        example('a')
        d=page.evaluate('readCurrent()')
        d.update(priv='',service='',culture='')
        d.update({f'na_{k}':'Justificación antigua para la exclusión' for k in ('priv','service','culture')})
        assert page.locator('[name^="na_"]').count()==0
        load(page,legacy(d,'A_exclusiones_legacy.json'),'exclusiones manuales antiguas se retiraron')
        r=st(page)
        assert r['na']==0 and r['value'] is None and list(map(rounded,r['interval']))==[57.9,76.2]
        base=review_data()
        critical=['priv','noise','light','air','service','park','parkt','school','bus','cap','culture','upkeep']
        base.update({k:'' for k in critical if k not in ['park','cap']})
        base.update(parkArea='',places='',review='yes')
        base.update({f'na_{k}':'Justificación antigua para la exclusión' for k in critical})
        load(page,legacy(base,'A_revision_legacy.json'),'exclusiones manuales antiguas se retiraron')
        confirm()
        r=st(page)
        assert r['na']==0 and r['value'] is None and r['interval'] is None and r['measured']==10
        return {'tres_exclusiones_heredadas':'intervalo 57,9–76,2','doce_exclusiones_heredadas':'sin índice ni intervalo'}
    test('T29',['F01','G01'],'La importación retira exclusiones arbitrarias',na_only)

    def hash_mutation():
        data=json.loads((out/'T18_Ejemplos_AB_v3.json').read_text())
        data['escenario']['people']='5'
        path=Path(temp)/'changed.json'
        path.write_text(json.dumps(data))
        example('a')
        load(page,path,'huella SHA-256 no coincide')
        assert rounded(st(page)['value'])==67
        return 'Ficha alterada rechazada. Se conservó el estado anterior.'
    test('T30',['F12'],'Comprueba la huella y la atomicidad de importación',hash_mutation)

    def public_source():
        s=MAIN.read_text()
        assert 'chatgpt.com/library' not in s
        anchor=page.locator('#E08 a').get_attribute('href')
        assert anchor.startswith('https://unhabitat.org/')
        assert 'meta didáctica' in page.locator('#E08').inner_text()
        txt=subprocess.run(['pdftotext',str(PDF),'-'],capture_output=True,text=True,check=True).stdout
        assert 'Arquitectura Habitacional en el Perú' not in txt
        assert 'Global Public Space Toolkit' in txt
        assert 'acrecimiento' not in s.lower()
        return {'E08':anchor,'transcripción_y_PDF_revisados':True}
    test('T31',['F11','F13','F18'],'Fuentes públicas y rótulos alineados en HTML y PDF',public_source)

    def pdf_controls(current,edition):
        q=context.new_page() if edition=='ligera' else page
        if q is not page:
            q.set_viewport_size({'width':390,'height':844})
            q.on('pageerror',lambda msg:errors.append(str(msg)))
            q.goto(current.as_uri())
        try:
            q.locator('#pdf-select').select_option('24')
            expect(q.locator('#pdf-caption')).to_contain_text('Página 24 de 27')
            q.locator('#pdf-transcript summary').click()
            expect(q.locator('#pdf-text')).to_contain_text('D.S. 005-2025')
            q.locator('#pdf-load').click()
            url=q.locator('#pdf-frame').get_attribute('src')
            assert url.endswith('#page=24&view=Fit') and url.startswith('blob:' if edition=='integrada' else PDF.name),url
            q.locator('#pdf-load').click()
            p=capture(q,'#pdf-download',Path(temp)/f'{edition}.pdf')
            assert hashlib.sha256(p.read_bytes()).digest()==hashlib.sha256(PDF.read_bytes()).digest()
            if edition=='ligera':
                assert current.stat().st_size<1_000_000
                assert q.evaluate("document.documentElement.scrollWidth <= innerWidth")
            return {'bytes_HTML':current.stat().st_size,'páginas':27,'pdf_SHA256':hashlib.sha256(p.read_bytes()).hexdigest()}
        finally:
            if q is not page:
                q.close()
    test('T32',['F17'],'Visor integrado, navegación, texto y descarga verificable',lambda:pdf_controls(MAIN,'integrada'))
    test('T33',['F17'],'Edición ligera en móvil y PDF local junto al HTML',lambda:pdf_controls(LIGHT,'ligera'))

    def origin_import():
        example('a')
        patch=review_data()
        load(page,legacy(patch,'A_datos_revision_sin_origen.json'),'Importada desde v2')
        s=st(page)
        assert s['origin']=='' and not s['fromExample'] and s['value'] is None
        expect(page.locator('#safety-summary')).to_contain_text('Declara el cotejo')
        confirm()
        assert rounded(st(page)['value'])==67
        p=capture(page,'#save-case',Path(temp)/'A_revision_v3.json')
        d=json.loads(p.read_text())['escenario']
        assert d['origin']=='' and d['reviewRole']=='tecnico' and d['reviewDate']=='2026-12-06' and d['reviewScope']=='integral'
        expect(page.locator('#file-status')).to_contain_text('integridad')
        example('b')
        load(page,p,'queda como antecedente')
        assert st(page)['origin']=='' and st(page)['value'] is None
        expect(page.locator('#review-imported')).to_contain_text('Evaluador técnico')
        expect(page.locator('#reviewRole')).to_have_value('')
        confirm(role='revisor')
        assert rounded(st(page)['value'])==67
        return 'Origen vacío y antecedente disponible. Una nueva revisión habilita el resultado.'
    test('T34',['F06','F12','G03','G07','H02'],'Guardado, importación y declaración propia',origin_import)

    def historical():
        clear()
        set_fields(page,stage='design',normDate='2010-10-01',profile='avnu',built=40,bedrooms=2)
        s=st(page)
        row=legal(s,'Área techada')
        assert row['state']=='pending' and row['referenceState']=='pass'
        expect(page.locator('#legal-alert')).to_contain_text('Fecha fuera')
        return 'Los valores de 2026 quedan como referencias para cotejo histórico.'
    test('T35',['F07','F08','F11'],'Régimen histórico sin validación automática',historical)

    def other_bfh_and_csp():
        s=core(profile='avnu',built=35,bedrooms=2,price=100000,saving=3000,
               claimEnv='yes',rHealth=100,rSchool=150,rTransit=150,envOps='ok',avnBfhCause='ruv',bfh=78897.50)
        assert legal(s,'BFH AVN · monto declarado')['state']=='pass'
        set_fields(page,avnBfhCause='expediente')
        assert legal(st(page),'BFH AVN')['state']=='pending'
        s=core(profile='cspnc',built=42,bedrooms=2)
        assert legal(s,'Dormitorios exigibles')['limit']==2 and legal(s,'Dormitorios exigibles')['state']=='pass'
        return 'El adicional mayor se aplica una vez. La causal por expediente permanece pendiente, y CSP no convencional exige dos dormitorios según el art. 3.3.'
    test('T36',['F08'],'Adicional AVN mayor y dormitorios CSP no convencional',other_bfh_and_csp)

    def per_rule():
        clear()
        set_fields(page,stage='delivery',normDate='2026-11-20',profile='avnm',built=42,bedrooms=2,
                   price=124000,saving=4000,ifm=2700,bfh=47850)
        s=st(page)
        assert legal(s,'Precio máximo AVN')['state']=='pass' and legal(s,'BFH AVN · monto declarado')['state']=='pass'
        for day,expected in [('2026-06-23','pending'),('2026-06-24','pass')]:
            set_fields(page,normDate=day)
            s=st(page)
            assert legal(s,'Precio máximo AVN')['state']==expected
            assert legal(s,'Área techada')['state']=='pass'
        set_fields(page,normDate='2026-12-07')
        assert any('futura' in a for a in st(page)['alerts'])
        assert legal(st(page),'Precio máximo AVN')['state']=='pending'
        try:
            page.clock.set_fixed_time(datetime(2027,1,8,14,tzinfo=timezone.utc))
            set_fields(page,normDate='2026-12-06')
            assert legal(st(page),'Precio máximo AVN')['state']=='pass'
            expect(page.locator('#cut-status')).to_contain_text('Corte vencido')
            set_fields(page,normDate='2027-01-08')
            assert legal(st(page),'Precio máximo AVN')['state']=='pending'
        finally:
            page.clock.set_fixed_time(reference)
        return 'Noviembre cotejado. Tope AVN habilitado desde el 24 de junio. Referencias históricas y actuales diferenciadas.'
    test('T37',['G02'],'Vigencia por regla y transición 2026–2027',per_rule)

    def critical_missing():
        for key,expected in [('usable','area'),('bedrooms','occ'),('waterh','waterh')]:
            example('b')
            set_fields(page,**{key:''})
            s=st(page)
            assert s['value'] is None and s['interval'] is None and expected in s['critical']
            expect(page.locator('#safety-summary')).to_contain_text('Datos críticos pendientes')
        return 'Las tres métricas críticas se probaron individualmente en B.'
    test('T38',['G05'],'Un faltante crítico suspende también el intervalo',critical_missing)

    def review_flow():
        clear()
        set_fields(page,**review_data())
        assert st(page)['value'] is None
        set_fields(page,reviewRole='tecnico',reviewDate='2026-12-07',reviewScope='integral')
        page.locator('#review').select_option('yes')
        assert st(page)['value'] is None
        expect(page.locator('#review-date-error')).to_contain_text('anterior a hoy')
        confirm()
        assert rounded(st(page)['value'])==67
        edits=[
            ('gate_risk','Informe actualizado | 2026-12-01 | folio 17'),
            ('usable','34'),
            ('ev_area','Informe de medición | 2026-12-01 | folio 19'),
            ('legal_license','Licencia actualizada | 2026-12-02 | folio 1')
        ]
        for field,value in edits:
            set_fields(page,**{field:value})
            assert page.locator('#review').input_value()=='' and st(page)['value'] is None,field
            confirm()
            assert st(page)['value'] is not None,field
        expect(page.locator('#safety-summary')).to_contain_text('declarado por el evaluador')
        return {'ediciones_revocan_confirmación':[k for k,_ in edits],'validación_fecha':True}
    test('T39',['G06','H02'],'Cambios de condiciones, métricas y documentos vuelven a pedir cotejo',review_flow)

    def docs_and_examples():
        for current in (MAIN,LIGHT):
            q=context.new_page()
            q.goto(current.as_uri())
            assert q.evaluate("examples.length")==2
            assert q.locator('button[id^="example-"]').count()==2
            q.close()
        cover=subprocess.run(['pdftotext','-f','1','-l','1',str(PDF),'-'],capture_output=True,text=True,check=True).stdout
        method=subprocess.run(['pdftotext','-f','18','-l','18',str(PDF),'-'],capture_output=True,text=True,check=True).stdout
        gate_page=subprocess.run(['pdftotext','-f','19','-l','19',str(PDF),'-'],capture_output=True,text=True,check=True).stdout
        assert '6 de diciembre de 2026' in cover and 'v3.0.4' in cover
        assert 'los faltantes' in method and 'intervalo sin banda definitiva' in method
        assert 'Las condiciones críticas suspenden el índice' in gate_page and 'condiciones críticas para simular' in gate_page
        assert set(f.name for f in CASES.glob('*.json'))=={'Ejemplos_AB_v3_0_4.json'}
        load(page,CASES/'Ejemplos_AB_v3_0_4.json','con su base')
        c=st(page)
        assert rounded(c['value'])==97 and rounded(c['context']['diff'])==30
        return 'Dos ejemplos en ambas ediciones y una ficha comparativa A→B. Portada y método del PDF alineados.'
    test('T40',['G08'],'Solo A y B y presentación actualizada',docs_and_examples)

    def folios():
        clear()
        set_fields(page,**review_data())
        for reference in ('7','11','22','EXP-17'):
            set_fields(page,gate_risk=f'Acta | 2026-11-30 | {reference}')
            confirm()
            assert rounded(st(page)['value'])==67,reference
        for input_value,expected in [('xxxx | 2026-11-30 | 11','título'),
               ('Acta | 2026-02-30 | 7','fecha válida'),('Acta | 2026-11-30 | xx','folio numérico')]:
            set_fields(page,gate_risk=input_value)
            confirm()
            assert st(page)['value'] is None
            expect(page.locator('#issue-risk')).to_contain_text(expected)
            expect(page.locator('#gate_risk')).to_have_attribute('aria-invalid','true')
        return 'Folios 7, 11, 22 y EXP-17 válidos. Mensajes separados para título, fecha y folio.'
    test('T41',['H01'],'Folios numéricos y alfanuméricos con retroalimentación por campo',folios)

    def recover_origin():
        for motor in ('3.0.0','3.0.1'):
            record=dict(review_data(),origin='example',review='yes')
            f=legacy_origin_file(record,motor,'A_origen_antiguo.json')
            load(page,f,'Revisa la marca de origen')
            assert st(page)['origin']=='example' and st(page)['value'] is None
            expect(page.locator('#recover-origin')).to_be_visible()
            action('recover-origin')
            assert st(page)['origin']=='' and st(page)['value'] is None
            expect(page.locator('#recover-origin')).to_be_hidden()
            confirm()
            assert rounded(st(page)['value'])==67
        example('a')
        set_fields(page,stage='delivery')
        assert st(page)['value'] is None
        expect(page.locator('#recover-origin')).to_be_hidden()
        didactic=page.evaluate('readCurrent()')
        f=legacy_origin_file(didactic,'3.0.0','A_didactico_en_entrega.json')
        load(page,f,'Ficha restaurada')
        expect(page.locator('#recover-origin')).to_be_hidden()
        assert st(page)['fromExample'] and st(page)['value'] is None
        return 'Migración explícita de v3.0.0 y v3.0.1. Se conserva el bloqueo si hay señales didácticas.'
    test('T42',['H03'],'Recuperación de procedencia antigua sin habilitar ejemplos reetiquetados',recover_origin)

    def independent_base_review():
        clear()
        set_fields(page,**review_data())
        confirm()
        action('keep')
        set_fields(page,**review_data(letter='B'))
        confirm()
        assert rounded(st(page)['context']['diff'])==30
        package=capture(page,'#save-case',Path(temp)/'A_B_revision.json')
        load(page,package,'con su base')
        assert st(page)['value'] is None and st(page)['context']['diff'] is None
        expect(page.locator('#baseline-result')).to_contain_text('La base importada requiere')
        b=capture(page,'#save-current-only',Path(temp)/'B_solo.json')
        a=capture(page,'#export-base',Path(temp)/'A_base.json')
        load(page,a,'Ficha restaurada')
        confirm()
        assert rounded(st(page)['value'])==67
        action('keep')
        page.locator('#retain-base').check()
        load(page,b,'con su base')
        assert st(page)['value'] is None
        confirm(role='revisor')
        assert rounded(st(page)['context']['diff'])==30
        return 'Revisión independiente de la base A y del escenario B sin perder sus datos.'
    test('T43',['H02'],'La base real importada también requiere confirmación propia',independent_base_review)

    def chronology():
        clear()
        set_fields(page,**review_data())
        confirm(date='2026-11-01')
        assert st(page)['value'] is None and rounded(st(page)['preview']['value'])==67
        expect(page.locator('#review-date-error')).to_contain_text('2026-12-01')
        confirm(date='2026-12-01')
        assert rounded(st(page)['value'])==67
        cases={'gate_risk':'2026-12-02','ev_area':'2026-12-03','legal_license':'2026-12-04',
               'demandEvidence':'2026-12-05','ifmSource':'2026-12-06'}
        yesterday='2026-12-01'
        for field,date in cases.items():
            set_fields(page,**{field:f'Acta de verificación | {date} | folio 11'})
            confirm(date=yesterday)
            assert st(page)['value'] is None,field
            expect(page.locator('#review-date-error')).to_contain_text(date)
            confirm(date=date)
            assert st(page)['value'] is not None,field
            yesterday=date
        set_fields(page,ev_area='Informe de campo | 2026-12-07 | folio 7')
        confirm(date='2026-12-06')
        assert st(page)['value'] is None and st(page)['preview'] is not None
        expect(page.locator('#review-date-error')).to_contain_text('fecha futura')
        return {'anterior_rechazado':True,'mismo_día_válido':True,'campos':list(cases),'documento_futuro':'cotejo pendiente'}
    test('T44',['Y01'],'Cotejo igual o posterior al último localizador de toda la ficha',chronology)

    def example_live():
        for current in (MAIN,LIGHT):
            q=context.new_page()
            q.goto(current.as_uri())
            try:
                for letter,before,edited,after in [('a','67,0','34','66,9'),('b','97,0','40','96,6')]:
                    q.locator('#example-'+letter).click()
                    expect(q.locator('#live-score')).to_contain_text(before)
                    usable=q.locator('#usable')
                    usable.fill(edited)
                    expect(usable).to_be_focused()
                    expect(q.locator('#live-score')).to_contain_text(after)
                    expect(q.locator('#live-change')).to_contain_text('Área útil')
                    expect(q.locator('#score')).to_contain_text(after)
                q.locator('#built').fill('52')
                expect(q.locator('#live-change')).to_contain_text('La cifra mostrada se mantiene')
                expect(q.locator('#live-score')).to_contain_text('96,6')
            finally:
                q.close()
        return 'A 67,0→66,9 y B 97,0→96,6 antes de salir del campo. Área techada se procesa sin cambiar ese índice.'
    test('T45',['LIVE'],'A y B actualizan en vivo sin perder el foco',example_live)

    def imported_live():
        path=legacy(review_data(),'A_revision_datos.json')
        load(page,path,'Importada desde v2')
        assert st(page)['value'] is None and rounded(st(page)['preview']['value'])==67
        expect(page.locator('#live-score')).to_contain_text('Simulación en vivo')
        page.locator('#usable').fill('34')
        expect(page.locator('#live-score')).to_contain_text('66,9')
        assert st(page)['value'] is None and rounded(st(page)['preview']['value'])==66.9
        set_fields(page,priv='',service='',culture='')
        assert st(page)['preview']['interval'] and st(page)['interval'] is None
        confirm()
        assert st(page)['preview'] is None and st(page)['interval'] is not None
        set_fields(page,priv='0.5',service='0.5',culture='0.5')
        confirm()
        assert rounded(st(page)['value'])==66.9
        saved=capture(page,'#save-case',Path(temp)/'A_v3_cotejado.json')
        load(page,saved,'queda como antecedente')
        assert rounded(st(page)['preview']['value'])==66.9 and st(page)['value'] is None
        confirm()
        assert rounded(st(page)['value'])==66.9 and st(page)['preview'] is None
        page.locator('#usable').fill('33')
        assert st(page)['value'] is None and rounded(st(page)['preview']['value'])==66.7
        return 'Una importación v2 o v3 recalcula sin cotejo. El índice de expediente exige confirmación.'
    test('T46',['LIVE','H02'],'Simulación y resultado emitido de una ficha importada',imported_live)

    def draft_reporting():
        clear()
        set_fields(page,**review_data())
        set_fields(page,usable=34)
        assert rounded(st(page)['preview']['value'])==66.9
        f=capture(page,'#export',Path(temp)/'A_simulacion.csv')
        with f.open(encoding='utf-8-sig',newline='') as stream:
            index=next(row for row in csv.DictReader(stream,delimiter=';') if row['Elemento']=='Índice piloto')
        assert index['Valor']=='' and index['Estado']=='Sin índice global'
        pdf=Path(temp)/'A_sin_cotejo.pdf'
        page.pdf(path=pdf,prefer_css_page_size=True)
        txt=subprocess.run(['pdftotext',str(pdf),'-'],capture_output=True,text=True,check=True).stdout
        assert 'Simulación en vivo' not in txt and 'Sin índice global' in txt
        page.locator('#usable').fill('')
        assert st(page)['preview'] is None
        expect(page.locator('#draft-result')).to_be_hidden()
        return 'La simulación queda fuera de la emisión en CSV o PDF. Un dato crítico vacío la suspende.'
    test('T47',['LIVE','G05'],'La simulación conserva los controles de emisión y datos críticos',draft_reporting)

    def change_fallback():
        example('a')
        page.locator('#usable').evaluate("""e => {
            e.value='34';
            e.dispatchEvent(new Event('change',{bubbles:true}));
        }""")
        assert rounded(st(page)['value'])==66.9
        expect(page.locator('#live-score')).to_contain_text('66,9')
        return 'Se probó una edición comunicada solo con el evento change.'
    test('T48',['LIVE'],'Recálculo alternativo mediante evento change',change_fallback)

    def assert_gate_block(current):
        state=st(current)
        assert all(state[key] is None for key in ('value','interval','local','preview','sensitivity'))
        expect(current.locator('#live-score')).not_to_contain_text('/ 100')
        expect(current.locator('#draft-result')).to_be_hidden()
        expect(current.locator('#draft-score')).to_be_empty()
        expect(current.locator('#draft-local')).to_be_empty()
        expect(current.locator('#sensitivity-run')).to_be_disabled()
        expect(current.locator('#dimension-bars .dim')).to_have_count(6)
        assert any(x is not None for x in state['dim'])

    def all_gates_pending():
        record=review_data()
        gates=['risk','structure','potable','sewage','electric','access']
        record.update({field:'' for key in gates for field in (key,'gate_'+key,'kind_'+key)})
        path=legacy(record,'A_condiciones_pendientes.json')
        for file, width in ((MAIN,1400),(LIGHT,320)):
            q=context.new_page()
            q.set_viewport_size({'width':width,'height':900})
            try:
                q.clock.set_fixed_time(reference)
                q.goto(file.as_uri())
                load(q,path,'Importada desde v2')
                assert st(q)['pending']==gates
                assert_gate_block(q)
                expect(q.locator('#live-score')).to_have_text('Condiciones críticas sin verificar (6)')
                message=q.locator('#safety-summary').inner_text()
                assert message.startswith('Condiciones críticas sin verificar')
                assert message.index('Ruta accesible')<message.index('Declara el cotejo')
                assert q.locator('#live-strip').evaluate('e => e.clientWidth <= innerWidth && e.scrollWidth <= innerWidth')
                q.locator('#usable').fill('34')
                expect(q.locator('#auto-area')).to_contain_text('8,5')
                expect(q.locator('#live-score')).to_have_text('Condiciones críticas sin verificar (6)')
                assert_gate_block(q)
            finally:
                q.close()
        return 'Seis pendientes importadas. La cabecera y Diagnóstico muestran el estado y el área por persona cambia de 8,8 a 8,5 en ambos HTML.'
    test('T49',['Z1','Z06'],'Sin cifra con seis condiciones pendientes en ambos HTML',all_gates_pending)

    def gate_transitions():
        clear()
        set_fields(page,**review_data())
        confirm()
        assert rounded(st(page)['value'])==67
        set_fields(page,gate_risk='Informe incompleto')
        assert_gate_block(page)
        expect(page.locator('#live-score')).to_have_text('Condiciones críticas sin verificar (1)')
        expect(page.locator('#safety-summary')).to_contain_text('Riesgo del emplazamiento')
        set_fields(page,risk='no')
        assert_gate_block(page)
        expect(page.locator('#live-score')).to_have_text('Condiciones críticas sin resolver (1)')
        set_fields(page,risk='ok',gate_risk='Informe técnico | 2026-12-01 | folio 12')
        assert st(page)['value'] is None and rounded(st(page)['preview']['value'])==67
        expect(page.locator('#live-score')).to_contain_text('Simulación en vivo')
        confirm()
        assert rounded(st(page)['value'])==67 and st(page)['preview'] is None
        return 'Índice emitido → localizador inválido → falla → simulación al subsanar → índice tras cotejo nuevo.'
    test('T50',['Z1','Y01'],'Una condición pendiente o fallida suspende ambas cifras',gate_transitions)

    def gate_validity_by_phase():
        for stage, expected in (('design','projected'),('delivery','pass'),('use','pass')):
            clear()
            record=review_data(stage=stage)
            record.update(profile='csp',accessNeed='no')
            set_fields(page,**record)
            before=st(page)
            assert dict(before['gates'])['access']=='scope'
            assert dict(before['gates'])['potable']==expected and before['preview'] is not None
            set_fields(page,kind_potable='design' if stage!='design' else '')
            assert st(page)['pending']==['potable']
            assert_gate_block(page)
            set_fields(page,kind_potable=record['kind_potable'])
            assert st(page)['preview'] is not None
        return 'Se comprueban la evidencia proyectada, la operativa y la condición fuera de alcance documentada.'
    test('T51',['Z1'],'Evidencia de las condiciones según fase y alcance',gate_validity_by_phase)

    def gate_blocks_ranges():
        clear()
        set_fields(page,**review_data())
        set_fields(page,priv='',service='',culture='',t_park='7',why_park='Meta territorial documentada en informe de revisión.')
        assert st(page)['preview']['interval'] and st(page)['preview']['local']
        set_fields(page,gate_electric='')
        assert_gate_block(page)
        confirm()
        assert_gate_block(page)
        output=capture(page,'#export',out/'T52_A_condiciones_pendientes.csv')
        with output.open(encoding='utf-8-sig',newline='') as stream:
            rows={row['Elemento']:row for row in csv.DictReader(stream,delimiter=';')}
        for name in ('Índice piloto','Resultado local inferior','Resultado local superior'):
            assert rows[name]['Valor']==''
        pdf=out/'T52_A_condiciones_pendientes.pdf'
        page.pdf(path=pdf,prefer_css_page_size=True)
        report=subprocess.check_output(['pdftotext',str(pdf),'-'],text=True)
        assert 'Sin índice global' in report and 'Condiciones críticas sin verificar' in report
        assert 'Simulación en vivo' not in report
        return 'Una condición pendiente prevalece sobre el cotejo y suspende los intervalos y las metas locales en ambas salidas.'
    test('T52',['Z1','Z05'],'El bloqueo alcanza intervalos, metas locales y emisión',gate_blocks_ranges)

    def no_errors():
        assert not requests and not errors, {'red':requests,'errores_javascript':errors}
        return {'solicitudes_externas':len(requests),'errores_JavaScript':len(errors)}
    test('T99',[],'Uso local sin peticiones externas ni errores JavaScript',no_errors)

    summary={'Chrome':browser.version,'Casos':len(results),'OK':sum(x['verdict']=='OK' for x in results),'Resultados':results}
    (out/'resultados.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
    browser.close()
    print(f"{summary['OK']} de {summary['Casos']} verificaciones correctas.")
    sys.exit(0 if summary['OK']==summary['Casos'] else 1)
