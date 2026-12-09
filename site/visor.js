'use strict';

const data = globalThis.datosVIS;
const publication = globalThis.publicacionVIS;
const byId = id => document.getElementById(id);
const text = (id, value) => { byId(id).textContent = value; };
const format = (n, digits=1) => new Intl.NumberFormat('es-PE', {
    minimumFractionDigits: digits, maximumFractionDigits: digits,
}).formatToParts(n).map(({type,value}) => type==='decimal' ? ',' : type==='group' ? ' ' : value).join('');
const signed = n => (n > 0 ? '+' : '') + format(n);
const scenarios = data.resultados;
const base = scenarios.find(record => record.id === 'A');
const query = new URLSearchParams(location.search);
const metrics = {
    areaUtilPersona: ['Área útil por persona', 'm²/persona', 2],
    ocupantesDormitorio: ['Ocupantes por dormitorio', 'personas/dormitorio', 2],
    horasAgua: ['Disponibilidad diaria de agua', 'h/día', 0],
    parquePorUsuario: ['Parque público operativo', 'm²/usuario', 1],
    coberturaEscolar: ['Cobertura de plazas escolares', '% de demanda', 0],
};
const option = (select, value, label) => byId(select).add(new Option(label, value));
for (const row of scenarios.filter(row => row.id !== 'A')) option('escenario', row.id, row.nombre);
for (const [key, [label]] of Object.entries(metrics)) option('indicador', key, label);
if (Array.from(byId('escenario').options).some(o => o.value === query.get('escenario'))) byId('escenario').value=query.get('escenario');
if (Object.hasOwn(metrics,query.get('indicador'))) byId('indicador').value=query.get('indicador');

const control = data.controles;
text('controles', 'Hogar de ' + control.personasHogar + ' personas, S/ ' +
    format(control.ingresoNetoMensualSoles,0) + ' de ingreso neto mensual, ' +
    control.usuariosAmbito + ' usuarios y ' + control.demandaEscolarPlazas + ' plazas de demanda escolar.');
text('estado',publication.estado === 'preliminar' ? 'Paquete preliminar' : 'Edición de investigación ' + publication.versionPaquete);
text('version','Motor ' + data.motor.version + '. Corte normativo ' + data.motor.corteNormativo +
    '. Cobertura de las corridas exploratorias 22 de 22 métricas.');
function element(tag, label, className) {
    const node = document.createElement(tag);
    if (label !== undefined) node.textContent = label;
    if (className) node.className = className;
    return node;
}
function definition(target,label,value,url) {
    const dd=element('dd', url ? undefined : value);
    if (url) {
        const a=element('a',value);
        a.href=url;
        dd.append(a);
    }
    byId(target).append(element('dt',label),dd);
}
for (const [key,label] of Object.entries({
    doiSoftware:'DOI del software', doiProtocolo:'DOI del protocolo',
    doiResultados:'DOI del conjunto de resultados',urlRepositorio:'Repositorio',urlVisor:'Visor publicado',
})) {
    const val=publication[key];
    definition('identificadores',label,val ?? 'Pendiente',val ? (key.startsWith('doi') ? 'https://doi.org/'+val : val) : null);
}
text('cita','Cómo citar. Torres Vanegas, M. (2026). Calculadora VIS Perú, v' + publication.versionMotor + '.');
text('licencia','Licencia del código: ' + (publication.licenciaCodigo ?? 'por confirmar por el titular') + '.');
definition('huellas','Motor y fuentes',data.motor.sha256);
definition('huellas','Entradas de la ficha',data.ficha.sha256Entradas);

function row(values) {
    const tr=element('tr');
    values.forEach((v,i) => {
        const cell=element(i===0?'th':'td',v);
        if (i===0) cell.scope='row';
        tr.append(cell);
    });
    return tr;
}
function key(label,value,detail) {
    const node=element('div',undefined,'key');
    node.append(element('p',label),element('strong',value),element('small',detail));
    return node;
}
function update() {
    const selected=scenarios.find(record => record.id===byId('escenario').value);
    const change=selected.entrada;
    text('cambio',change ? selected.cambio + ' en A: ' + format(change.antes,0) +
        ' → ' + format(change.despues,0) + ' ' + change.unidad + '.' :
        'La ficha B cambia simultáneamente variables de vivienda, dotación y gastos.');
    byId('resumen').replaceChildren(
        key('Índice VIS',format(base.indice)+' → '+format(selected.indice),signed(selected.deltaIndice)+' puntos sobre 100'),
        key('Carga de vivienda',format(base.cargaVivienda)+' → '+format(selected.cargaVivienda)+' %','Cuota, servicios y mantenimiento'),
        key('Carga con movilidad',format(base.cargaConMovilidad)+' → '+format(selected.cargaConMovilidad)+' %','Porcentaje del ingreso neto mensual'),
    );
    const id=byId('indicador').value;
    const [label,unit,digits]=metrics[id];
    text('unidad',unit);
    const maximum=Math.max(...scenarios.map(r => r[id]),id==='coberturaEscolar'?100:1);
    const chart=byId('grafico');
    chart.setAttribute('aria-label',label+': base A '+format(base[id],digits)+' y escenario '+format(selected[id],digits)+' '+unit+'.');
    chart.replaceChildren(...[[base,'Base A'],[selected,'Escenario']].map(([item,label],i)=>{
        const bars=element('div',undefined,'bar-row');
        const track=element('div',undefined,'track');
        const bar=element('div',undefined,i?'bar alt':'bar');
        bar.style.width=(100*item[id]/maximum)+'%';
        track.append(bar);
        bars.append(element('span',label),track,element('strong',format(item[id],digits)));
        return bars;
    }));
    byId('dimensiones').replaceChildren(...selected.dimensiones.map((r,i)=>row([r.nombre,format(base.dimensiones[i].puntaje),format(r.puntaje)])));
    byId('costos').replaceChildren(...[['cuota','Cuota'],['servicios','Servicios'],['mantenimiento','Mantenimiento'],['movilidad','Movilidad']]
        .map(([k,l])=>row([l,'S/ '+format(base.costos[k],0),'S/ '+format(selected.costos[k],0)])));
    byId('metricas').replaceChildren(...selected.metricas.map((m,i)=>row([
        m.nombre+(m.unidad?' ('+m.unidad+')':''),
        format(base.metricas[i].valor,2),format(m.valor,2),format(m.puntaje),
    ])));
    text('sensibilidad','Rango de puntajes con multiplicadores 0,8 y 1,2 y renormalización de pesos. Base A '+
        base.rangoPesos.map(n=>format(n)).join('–')+' y escenario '+selected.rangoPesos.map(n=>format(n)).join('–')+'.');
}
byId('escenario').addEventListener('change',update);
byId('indicador').addEventListener('change',update);
update();
