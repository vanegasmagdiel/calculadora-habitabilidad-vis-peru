import assert from 'node:assert/strict';
import { readFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { resolve } from 'node:path';

const root = fileURLToPath(new URL('../', import.meta.url));
const master = JSON.parse(readFileSync(resolve(root, 'Ficha_Publicacion.json'), 'utf8'));
const title = 'Calculadora de habitabilidad VIS Perú';
const affiliation = 'Estudios Axial Perú';
const keywords = ['habitabilidad','vivienda de interés social','Perú','simulación','asequibilidad'];
const description = [
  '<p>Software piloto para reproducir los ejemplos hipotéticos A y B de habitabilidad residencial en el Perú. Incluye dos ediciones del motor v3.0.4, seis corridas con las mismas fichas, resultados agregados, scripts de las figuras y el procedimiento para reproducir los indicadores ENAHO 2025.</p>',
  '<p>Pilot software for reproducing hypothetical residential habitability profiles A and B in Peru. Includes two builds of engine v3.0.4, six runs using the same profiles, aggregated results, figure scripts and instructions to reproduce the ENAHO 2025 indicators.</p>',
].join('');
const json = {
    title, description, upload_type:'software',
    creators:[{name:'Torres Vanegas, Magdiel', affiliation, orcid:master.orcid}],
    version:master.versionMotor, language:'spa', keywords,
};
const related = [];
if (master.urlRepositorio && (master.commitArchivado || master.tagArchivado)) {
    const source = master.commitArchivado
        ? master.urlRepositorio + '/tree/' + master.commitArchivado
        : master.urlRepositorio + '/releases/tag/' + encodeURIComponent(master.tagArchivado);
    related.push({identifier:source, relation:'isDerivedFrom', scheme:'url'});
}
if (master.doiProtocolo) related.push({identifier:master.doiProtocolo, relation:'isDocumentedBy', scheme:'doi'});
if (master.doiResultados) related.push({identifier:master.doiResultados, relation:'isSupplementedBy', scheme:'doi'});
assert.ok(master.doiArticulo === null || /^10\.\d{4,9}\/[^\s]+$/.test(master.doiArticulo ?? ''),
    'doiArticulo debe ser nulo o un DOI sin prefijo URL');
if (master.doiArticulo) related.push({identifier:master.doiArticulo, relation:'isReferencedBy', scheme:'doi'});
if (related.length) json.related_identifiers = related;
if (master.licenciaCodigo) json.license = master.licenciaCodigo;
if (master.fechaRelease) json.publication_date = master.fechaRelease;
if (master.accesoZenodo) json.access_right = master.accesoZenodo;

const yaml = [
    'cff-version: 1.2.0',
    'message: "Cite la versión exacta del software utilizada."',
    'title: '+JSON.stringify(title),
    'type: software',
    'version: '+JSON.stringify(master.versionMotor),
    'authors:',
    '  - family-names: "Torres Vanegas"',
    '    given-names: "Magdiel"',
    '    affiliation: '+JSON.stringify(affiliation),
    '    orcid: '+JSON.stringify('https://orcid.org/'+master.orcid),
    'keywords:',
    ...keywords.map(word => '  - '+JSON.stringify(word)),
];
for (const [key, value] of Object.entries({
    'license':master.licenciaCodigo, 'date-released':master.fechaRelease,
    'repository-code':master.urlRepositorio, 'doi':master.doiSoftware,
})) {
    if (value) yaml.push(key+': '+JSON.stringify(value));
}
for (const [file, contents] of Object.entries({
    '.zenodo.json':JSON.stringify(json, null, 2)+'\n',
    'CITATION.cff':yaml.join('\n')+'\n',
})) {
    const path=resolve(root,file);
    if (process.argv.includes('--check')) assert.equal(readFileSync(path,'utf8'),contents,file);
    else writeFileSync(path,contents);
}
