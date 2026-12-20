/**
 * Music Animals · backend (Google Apps Script asociado al Sheet)
 * Hojas que crea solas: "estado" (A1 = JSON del progreso) y "sesiones" (una fila por partida).
 * Publicar: Implementar > Nueva implementación > Aplicación web
 *   Ejecutar como: Yo · Quién tiene acceso: Cualquier persona
 */
function hoja_(nombre, cabecera) {
  const ss = SpreadsheetApp.getActive();
  let h = ss.getSheetByName(nombre);
  if (!h) { h = ss.insertSheet(nombre); if (cabecera) h.appendRow(cabecera); }
  return h;
}
function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }

function doGet(e) {
  try {
    const a = (e.parameter || {}).accion;
    if (a === 'getEstado') {
      const v = hoja_('estado').getRange('A1').getValue();
      return json_({ ok: true, estado: v ? JSON.parse(v) : null });
    }
    return json_({ ok: true, app: 'Music Animals' });
  } catch (err) { return json_({ ok: false, error: String(err) }); }
}

function doPost(e) {
  const lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    const d = JSON.parse(e.postData.contents);
    if (d.accion === 'saveEstado') {
      const h = hoja_('estado');
      h.getRange('A1').setValue(JSON.stringify(d.estado));
      h.getRange('B1').setValue(new Date());
      return json_({ ok: true });
    }
    if (d.accion === 'saveSesion') {
      hoja_('sesiones', ['fecha', 'juego', 'rondas', 'aciertos', 'pistas', 'segundos', 'animo'])
        .appendRow([new Date(d.fecha), d.juego, d.rondas, d.aciertos, d.pistas, d.segundos, d.animo || '']);
      return json_({ ok: true });
    }
    return json_({ ok: false, error: 'accion desconocida' });
  } catch (err) { return json_({ ok: false, error: String(err) }); }
  finally { lock.releaseLock(); }
}
