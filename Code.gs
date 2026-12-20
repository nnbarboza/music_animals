/**
 * Music Animals · backend (Google Apps Script asociado al Sheet) · v2 con usuarios
 *
 * Hojas:
 *   usuarios  → id | nombre | personaje | pin | creado
 *   estado    → usuario | json (progreso) | actualizado
 *   sesiones  → fecha | usuario | juego | rondas | aciertos | pistas | segundos | animo
 *
 * Primera vez (o al pasar de la versión sin usuarios): elegí la función "setup" y pulsá Ejecutar.
 *   Crea las pestañas que falten, da de alta a Gina y le pasa el progreso que ya hubiera.
 * Publicar: Implementar > Gestionar implementaciones > editar (lápiz) > Versión: Nueva versión > Implementar.
 *   (Así se mantiene la misma URL /exec.)
 */
const CAB_USU = ['id', 'nombre', 'personaje', 'pin', 'creado'];
const CAB_EST = ['usuario', 'json', 'actualizado'];
const CAB_SES = ['fecha', 'usuario', 'juego', 'rondas', 'aciertos', 'pistas', 'segundos', 'animo'];

function hoja_(nombre, cabecera) {
  const ss = SpreadsheetApp.getActive();
  let h = ss.getSheetByName(nombre);
  if (!h) { h = ss.insertSheet(nombre); if (cabecera) { h.appendRow(cabecera); h.setFrozenRows(1); } }
  return h;
}
function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }

function setup() {
  const ss = SpreadsheetApp.getActive();
  const usu = hoja_('usuarios', CAB_USU);
  // estado: migrar el formato viejo (JSON en A1) a una fila de Gina
  let est = ss.getSheetByName('estado'), viejo = null;
  if (est) {
    const a1 = String(est.getRange('A1').getValue() || '');
    if (a1.charAt(0) === '{') { viejo = a1; est.clear(); est.appendRow(CAB_EST); est.setFrozenRows(1); }
    else if (est.getLastRow() === 0) { est.appendRow(CAB_EST); est.setFrozenRows(1); }
  } else est = hoja_('estado', CAB_EST);
  if (usu.getLastRow() < 2) usu.appendRow(['gina', 'Gina', 'dominic', '', new Date()]);
  if (viejo) est.appendRow(['gina', viejo, new Date()]);
  // sesiones: si es del formato viejo (sin columna usuario), se renombra y se crea una nueva
  let ses = ss.getSheetByName('sesiones');
  if (ses && ses.getRange(1, 2).getValue() !== 'usuario') { ses.setName('sesiones_antiguas'); ses = null; }
  if (!ses) { ses = hoja_('sesiones', CAB_SES); ses.getRange('A:A').setNumberFormat('dd/mm/yyyy hh:mm'); }
  const h1 = ss.getSheetByName('Hoja 1') || ss.getSheetByName('Sheet1');
  if (h1 && h1.getLastRow() === 0 && ss.getSheets().length > 1) ss.deleteSheet(h1);
  Logger.log('Listo: usuarios, estado y sesiones');
}

function usuarios_() {
  const v = hoja_('usuarios', CAB_USU).getDataRange().getValues().slice(1);
  return v.filter(r => r[0]).map(r => ({ id: String(r[0]), nombre: String(r[1]), pj: String(r[2] || 'dominic'), pin: String(r[3] || '') }));
}
function filaEstado_(u) {
  const h = hoja_('estado', CAB_EST), v = h.getDataRange().getValues();
  for (let i = 1; i < v.length; i++) if (String(v[i][0]) === u) return { h, fila: i + 1, json: v[i][1] };
  return { h, fila: 0, json: '' };
}
function pinOk_(u, pin) {
  const x = usuarios_().find(z => z.id === u);
  return !!x && (!x.pin || x.pin === String(pin || ''));
}

function doGet(e) {
  try {
    const p = e.parameter || {}, a = p.accion;
    if (a === 'getUsuarios') return json_({ ok: true, usuarios: usuarios_().map(x => ({ id: x.id, nombre: x.nombre, pj: x.pj, conPin: !!x.pin })) });
    if (a === 'getEstado') {
      if (!pinOk_(p.u, p.pin)) return json_({ ok: false, error: 'pin' });
      const f = filaEstado_(p.u);
      return json_({ ok: true, estado: f.json ? JSON.parse(f.json) : null });
    }
    return json_({ ok: true, app: 'Music Animals' });
  } catch (err) { return json_({ ok: false, error: String(err) }); }
}

function doPost(e) {
  const lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    const d = JSON.parse(e.postData.contents);
    if (d.accion === 'login') return json_({ ok: pinOk_(d.u, d.pin) });
    if (d.accion === 'crearUsuario') {
      const nombre = String(d.nombre || '').trim().slice(0, 20);
      if (!nombre) return json_({ ok: false, error: 'nombre' });
      let id = nombre.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]/g, '') || 'user';
      const ids = usuarios_().map(x => x.id); let k = 2, base = id;
      while (ids.includes(id)) id = base + (k++);
      hoja_('usuarios', CAB_USU).appendRow([id, nombre, d.pj || 'dominic', String(d.pin || ''), new Date()]);
      return json_({ ok: true, id });
    }
    if (!pinOk_(d.u, d.pin)) return json_({ ok: false, error: 'pin' });
    if (d.accion === 'saveEstado') {
      const f = filaEstado_(d.u), txt = JSON.stringify(d.estado);
      if (f.fila) f.h.getRange(f.fila, 2, 1, 2).setValues([[txt, new Date()]]);
      else f.h.appendRow([d.u, txt, new Date()]);
      return json_({ ok: true });
    }
    if (d.accion === 'saveSesion') {
      hoja_('sesiones', CAB_SES).appendRow([new Date(d.fecha), d.u, d.juego, d.rondas, d.aciertos, d.pistas, d.segundos, d.animo || '']);
      return json_({ ok: true });
    }
    return json_({ ok: false, error: 'accion desconocida' });
  } catch (err) { return json_({ ok: false, error: String(err) }); }
  finally { lock.releaseLock(); }
}
