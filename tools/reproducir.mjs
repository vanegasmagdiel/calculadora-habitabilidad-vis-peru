import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { cpSync, mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { resolve, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { runInNewContext } from 'node:vm';

const root = fileURLToPath(new URL('../', import.meta.url));
const software = join(root, 'software');
const light = 'Calculadora_VIS_Peru_v3_0_4_Ligera.html';
const integrated = 'Calculadora_VIS_Peru_v3_0_4.html';
const documentPdf = 'Presentacion_VIS_Peru_27_paginas.pdf';
const fixture = 'fichas/Ejemplos_AB_v3_0_4.json';
const json = path => JSON.parse(readFileSync(path, 'utf8'));
const digest = value => createHash('sha256').update(value).digest('hex');
const manifest = json(join(software, 'MANIFIESTO_SHA256.json'));

for (const [file, expected] of Object.entries(manifest.archivos)) {
    const bytes = readFileSync(join(software, file));
    assert.equal(bytes.length, expected.bytes, file);
    assert.equal(digest(bytes), expected.sha256, file);
}

const original = json(join(software, fixture));
const sorted = input => Object.fromEntries(Object.keys(input).sort().map(key => [key, input[key]]));
assert.equal(digest(JSON.stringify({ escenario: sorted(original.escenario), base: sorted(original.base) })), original.huella_entradas);
assert.equal(original.base.stage, 'demo');
assert.equal(original.escenario.stage, 'demo');

function loadEngine(file) {
    const html = readFileSync(join(software, file), 'utf8');
    const code = html.match(/<script id="motor">([\s\S]*?)<\/script>/)?.[1];
    const sources = html.match(/<script id="data" type="application\/json">([\s\S]*?)<\/script>/)?.[1];
    assert.ok(code && sources);
    assert.equal(digest(code + '\n' + sources), original.motor.sha256, file);
    const boundary = code.indexOf('const $=id=>');
    assert.ok(boundary > 0, 'Falta el límite entre cálculo e interfaz');
    return runInNewContext(code.slice(0, boundary) + '\n({ evaluate, markBase, compareWithBase })', {}, { timeout: 1000 });
}

const A = original.base;
const B = original.escenario;
const controls = {
    periodo: A.period,
    personasHogar: Number(A.people),
    ingresoNetoMensualSoles: Number(A.net),
    usuariosAmbito: Number(A.users),
    demandaEscolarPlazas: Number(A.demand),
};
for (const key of ['period','people','net','users','demand','stage','profile','location','route','facility']) {
    assert.equal(A[key], B[key], 'Control ' + key);
}

const scenarios = [
    { id: 'A', nombre: 'A · Dotación rezagada', registro: A, cambio: 'Ficha base' },
    { id: 'B', nombre: 'B · Dotación operativa', registro: B, cambio: 'Cambios simultáneos de la ficha B' },
    ...[
        ['parque', 'Parque operativo', 'parkArea', 'm² de parque operativo'],
        ['plazas', 'Plazas escolares', 'places', 'plazas disponibles'],
        ['agua', 'Horas de agua', 'waterh', 'h/día de agua'],
        ['movilidad', 'Gasto de movilidad', 'mob', 'S/ al mes de movilidad'],
    ].map(([id, nombre, key, unidad]) => ({
        id: 'A-' + id, nombre: 'A con ' + nombre.toLowerCase() + ' de B', registro: { ...A, [key]: B[key] },
        cambio: nombre, entrada: { campo: key, unidad, antes: Number(A[key]), despues: Number(B[key]) },
    })),
];

const round = n => n === null ? null : Number(Number(n).toFixed(8));
const parkLabel = 'Parque público operativo por usuario';
function calculate(engine) {
    const base = engine.markBase(A);
    return scenarios.map(({ id, nombre, registro, cambio, entrada }) => {
        const r = engine.evaluate(registro);
        const pair = engine.compareWithBase(registro, r, base);
        assert.equal(pair.comparable, true, id);
        assert.equal(r.gateRows.filter(x => ['pending','fail'].includes(x.status)).length, 0, id);
        assert.equal(r.measured, 22, id);
        assert.ok(Number.isFinite(r.value));
        return {
            id, nombre, cambio, entrada: entrada ?? null, tipo: 'hipotetico',
            indice: round(r.value), deltaIndice: round(pair.diff), cobertura: round(r.coverage * 100),
            rangoPesos: Array.from(r.sensitivity, round),
            areaUtilPersona: round(r.raw.area), ocupantesDormitorio: round(r.raw.occ),
            horasAgua: round(r.raw.waterh), parquePorUsuario: round(r.raw.park),
            coberturaEscolar: round(r.raw.cap),
            cargaVivienda: round(r.raw.burden), cargaConMovilidad: round(r.housingMob),
            costos: { cuota: Number(registro.payment), servicios: Number(registro.utilities),
                mantenimiento: Number(registro.common), movilidad: Number(registro.mob) },
            dimensiones: Array.from(r.dims, d => ({ id: d.id, nombre: d.name, peso: d.weight, puntaje: round(d.score) })),
            metricas: Array.from(r.dims.flatMap(d => d.items), m => ({ id: m.id, nombre: m.id === 'park' ? parkLabel : m.label,
                unidad: m.id === 'park' ? 'm²/usuario' : m.unit, valor: round(m.x), puntaje: round(m.score) })),
        };
    });
}
const engine = loadEngine(light);
const results = calculate(engine);
assert.deepEqual(results, calculate(loadEngine(integrated)));
assert.equal(results[0].indice.toFixed(1), '67.0');
assert.equal(results[1].indice.toFixed(1), '97.0');
assert.equal(results[5].indice, results[0].indice);

const data = {
    formato: 'resultados-exploratorios-vis', version: 1, estado: 'corregida-local',
    motor: { ...original.motor, corteNormativo: original.corte_normativo },
    ficha: { archivo: fixture, sha256Entradas: original.huella_entradas },
    controles: controls, resultados: results,
};
const dataText = JSON.stringify(data, null, 2) + '\n';
const keys = ['id','tipo','indice','deltaIndice','cobertura','areaUtilPersona','ocupantesDormitorio',
    'horasAgua','parquePorUsuario','coberturaEscolar','cargaVivienda','cargaConMovilidad'];
const csv = [keys.join(','), ...results.map(row => keys.map(key => row[key]).join(','))].join('\n') + '\n';
const metadata = json(join(root, 'Ficha_Publicacion.json'));
const keysPublic = ['estado','versionPaquete','versionMotor','doiSoftware','doiConceptualSoftware','doiProtocolo',
    'doiResultados','doiArticulo','urlRegistroOSF','urlRepositorio','urlVisor','licenciaCodigo','titular','orcid'];
const publication = Object.fromEntries(keysPublic.map(key => [key, metadata[key]]));
assert.equal(metadata.versionMotor, original.motor.version);
assert.equal(metadata.corteNormativo, original.corte_normativo);
if (process.env.VIS_PUBLICACION === '1') {
    assert.equal(metadata.go, true, 'Falta registrar el GO en Ficha_Publicacion.json');
    assert.ok(metadata.licenciaCodigo, 'Falta registrar la licencia del código');
    assert.equal(metadata.permisoDifusionMateriales, true, 'Falta autorizar la difusión de los materiales incluidos');
}
const codes = ['doiSoftware','doiConceptualSoftware','doiProtocolo','doiResultados','doiArticulo','urlRegistroOSF','urlRepositorio','urlVisor'];
for (const code of codes) {
    const v = publication[code];
    assert.ok(v === null || (typeof v === 'string' && (code.startsWith('doi') ? /^10\.\d{4,9}\/\S+$/.test(v) : /^https:\/\/[^\s]+$/.test(v))), code);
}
const rawA = engine.evaluate(A);
const rawB = engine.evaluate(B);
const contributions = rawA.dims.map((dim, i) => {
    const other = rawB.dims[i];
    assert.equal(dim.weight, other.weight);
    assert.equal(dim.applicable.length, other.applicable.length);
    return {
        id: dim.id, nombre: dim.name, peso: dim.weight,
        puntajeA: round(dim.score), puntajeB: round(other.score),
        aporte: round(dim.weight * (other.score - dim.score) / 100),
        metricas: Array.from(dim.applicable, (metric, j) => {
            const second = other.applicable[j];
            assert.equal(metric.id, second.id);
            return {
                id: metric.id, nombre: metric.id === 'park' ? parkLabel : metric.label, puntajeA: round(metric.score),
                puntajeB: round(second.score),
                aporte: round(dim.weight * (second.score - metric.score) / (100 * dim.applicable.length)),
            };
        }),
    };
});
assert.ok(Math.abs(contributions.reduce((sum, row) => sum + row.aporte, 0) - results[1].deltaIndice) < 1e-7);
for (const dim of contributions) {
    assert.ok(Math.abs(dim.metricas.reduce((sum, m) => sum + m.aporte, 0) - dim.aporte) < 1e-7);
}
const paired = Array.from({length: 2 ** contributions.length}, (_, mask) => {
    const multipliers = contributions.map((_, i) => (mask & (1 << i)) ? .8 : 1.2);
    const weights = contributions.map((entry, i) => entry.peso * multipliers[i]);
    const total = weights.reduce((sum, weight) => sum + weight, 0);
    const weighted = run => weights.reduce((sum, weight, i) => sum + weight * run.dims[i].score, 0) / total;
    const a = weighted(rawA);
    const b = weighted(rawB);
    return { id: mask + 1, multipliers, weights: weights.map(weight => round(100 * weight / total)),
        a: round(a), b: round(b), delta: round(b - a) };
});
const distinctWeights = new Set(paired.map(row => row.weights.join(',')));
assert.equal(distinctWeights.size, paired.length - 1);
assert.deepEqual(paired[0].weights, contributions.map(row => row.peso));
assert.deepEqual(paired.at(-1).weights, paired[0].weights);
const ranges = key => [Math.min(...paired.map(row => row[key])), Math.max(...paired.map(row => row[key]))];
assert.deepEqual(ranges('a'), results[0].rangoPesos);
assert.deepEqual(ranges('b'), results[1].rangoPesos);
const pairedHeader = ['id', ...contributions.map(d => 'multiplicador_' + d.id),
    ...contributions.map(d => 'peso_normalizado_pct_' + d.id), 'indice_a', 'indice_b', 'delta_b_menos_a'];
const pairedCsv = [pairedHeader.join(','), ...paired.map(row =>
    [row.id, ...row.multipliers, ...row.weights, row.a, row.b, row.delta].join(','))].join('\n') + '\n';
const roles = {
    name: 'Identificación', built: 'Control físico y descripción de la unidad',
    price: 'Diagnóstico normativo y de acceso', saving: 'Diagnóstico normativo y de acceso',
    mob: 'Indicador complementario de carga combinada',
    bedrooms: 'Ocupantes por dormitorio', usable: 'Área útil por persona', priv: 'Privacidad',
    temp: 'Confort térmico', light: 'Luz diurna', air: 'Ventilación', noise: 'Ruido y humedad',
    waterh: 'Disponibilidad de agua', service: 'Confiabilidad de instalaciones',
    parkArea: 'Parque por usuario', parkt: 'Tiempo a parque', school: 'Tiempo a escuela',
    health: 'Tiempo a salud', bus: 'Tiempo a transporte', places: 'Cobertura de plazas',
    payment: 'Carga de vivienda y carga combinada', utilities: 'Carga de vivienda y carga combinada',
    common: 'Carga de vivienda y carga combinada', culture: 'Pertinencia familiar',
    shared: 'Espacio colectivo', upkeep: 'Mantenimiento',
};
const fields = Object.keys(A).sort().filter(key => A[key] !== B[key])
    .map(key => ({campo: key, valorA: A[key], valorB: B[key], funcion: roles[key]}));
assert.equal(fields.length, 26);
assert.ok(fields.every(row => row.funcion));
const attribution = {
    configuracionesPesos: paired.length,
    vectoresPesosDistintos: distinctWeights.size,
    cambioConPesosEmparejados: ranges('delta'),
    camposDistintos: fields, contribuciones: contributions,
};
const attributionText = JSON.stringify(attribution, null, 2) + '\n';
const output = new Map([
    ['datos/sensibilidad_emparejada.csv',pairedCsv], ['site/sensibilidad_emparejada.csv',pairedCsv],
    ['datos/trazabilidad_ab.json',attributionText], ['site/trazabilidad_ab.json',attributionText],
    ['datos/resultados.json',dataText], ['datos/resultados.csv',csv],
    ['site/resultados.json',dataText], ['site/resultados.csv',csv],
    ['site/datos.js','globalThis.datosVIS = ' + dataText.trimEnd() + ';\n'],
    ['site/publicacion.js','globalThis.publicacionVIS = ' + JSON.stringify(publication,null,2) + ';\n'],
]);
const args = new Set(process.argv.slice(2));
assert.ok([...args].every(arg => ['--check','--pages'].includes(arg)), 'Use --check o --pages');
for (const [path, content] of output) {
    const full = resolve(root, path);
    if (args.has('--check')) assert.equal(readFileSync(full,'utf8'),content,path);
    else writeFileSync(full,content,'utf8');
}
if (args.has('--pages')) {
    const dist = join(root, 'dist');
    rmSync(dist, { force: true, recursive: true });
    cpSync(join(root,'site'),dist,{recursive:true});
    mkdirSync(join(dist,'calculadora'),{recursive:true});
    mkdirSync(join(dist,'figuras'),{recursive:true});
    cpSync(join(software,light),join(dist,'calculadora/index.html'));
    cpSync(join(software,documentPdf),join(dist,'calculadora',documentPdf));
    cpSync(join(software,fixture),join(dist,'Ejemplos_AB_v3_0_4.json'));
    cpSync(join(root,'datos','figuras'),join(dist,'figuras'),{recursive:true});
    writeFileSync(join(dist,'publicacion.json'), JSON.stringify(publication,null,2) + '\n','utf8');
    cpSync(join(root,'datos','enaho_2025.json'),join(dist,'enaho_2025.json'));
}
console.log('Integridad verificada, dos ediciones equivalentes, seis corridas reproducidas.');
