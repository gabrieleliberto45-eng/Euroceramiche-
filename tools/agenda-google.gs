/**
 * Agenda degli appuntamenti: collega il sito a Google Calendar. Gratis, senza server.
 *
 * COME SI ATTIVA (una volta sola, da computer, con l'account Google del negozio)
 *  1. Aprire https://script.google.com → Nuovo progetto, cancellare tutto e incollare questo file.
 *  2. Scegliere la funzione "prova" in alto e premere Esegui: Google chiede il permesso di usare il calendario, accettare.
 *  3. Esegui il deployment → Nuovo deployment → tipo "App web".
 *     Esegui come: me.  Chi ha accesso: chiunque.  Poi Esegui il deployment e copiare l'URL che finisce con /exec.
 *  4. Incollare l'URL in CONFIG.appuntamenti.agenda, in assets/js/site.js.
 *
 * COME SI USA: qualsiasi impegno scritto nel calendario toglie quell'ora dal sito. Un impegno "tutto il giorno" chiude il giorno intero.
 * Al sito arrivano solo gli intervalli occupati: mai titoli, nomi o altri dettagli.
 */
const FUSO = 'Europe/Rome';
const DURATA = 60;                                    // minuti, come in assets/js/site.js
const FASCE = [[540, 780], [900, 1200]];              // 9:00-13:00 e 15:00-20:00, in minuti; dal lunedì al sabato
const GIORNI_AVANTI = 45;
const ORE_PREAVVISO = 12;
const MAX_PER_TELEFONO = 2;                           // appuntamenti futuri con lo stesso numero

const scrivi = d => Utilities.formatDate(d, FUSO, 'yyyy-MM-dd HH:mm');
const risposta = o => ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
const calendario = () => CalendarApp.getDefaultCalendar();

function doGet() {
  const ora = new Date(), fine = new Date(ora.getTime() + (GIORNI_AVANTI + 1) * 864e5);
  return risposta({ occupati: calendario().getEvents(ora, fine).map(e => e.isAllDayEvent()
    ? [scrivi(e.getAllDayStartDate()), scrivi(e.getAllDayEndDate())]
    : [scrivi(e.getStartTime()), scrivi(e.getEndTime())]) });
}

function doPost(richiesta) {
  let d;
  try { d = JSON.parse(richiesta.postData.contents); } catch (e) { return risposta({ esito: 'errore' }); }
  if (d.sito) return risposta({ esito: 'ok' });      // campo trappola: lo riempiono solo i programmi automatici
  const testo = (v, n) => String(v || '').replace(/[\r\n\t]+/g, ' ').trim().slice(0, n);
  const nome = testo(d.nome, 80), telefono = testo(d.telefono, 20), argomento = testo(d.argomento, 60), note = testo(d.note, 500);
  const m = /^(\d{4})-(\d{2})-(\d{2}) (\d{2}):(\d{2})$/.exec(d.quando || '');
  if (!m || nome.length < 2 || !/^[0-9+ ]{6,}$/.test(telefono)) return risposta({ esito: 'errore' });

  const inizio = Utilities.parseDate(d.quando, FUSO, 'yyyy-MM-dd HH:mm'), fine = new Date(inizio.getTime() + DURATA * 6e4), ora = Date.now();
  const minuti = +m[4] * 60 + +m[5], giorno = +Utilities.formatDate(inizio, FUSO, 'u');       // 7 = domenica
  const valido = scrivi(inizio) === d.quando && giorno < 7 && FASCE.some(([a, b]) => minuti >= a && minuti + DURATA <= b && (minuti - a) % DURATA === 0)
    && inizio.getTime() > ora + ORE_PREAVVISO * 36e5 && inizio.getTime() < ora + (GIORNI_AVANTI + 1) * 864e5;
  if (!valido) return risposta({ esito: 'occupato' });

  const blocco = LockService.getScriptLock();
  if (!blocco.tryLock(15000)) return risposta({ esito: 'errore' });
  try {
    const cal = calendario(), cifre = telefono.replace(/\D/g, '');
    if (cal.getEvents(inizio, fine).length) return risposta({ esito: 'occupato' });
    const suoi = cal.getEvents(new Date(), new Date(ora + (GIORNI_AVANTI + 1) * 864e5)).filter(e => e.getTag('telefono') === cifre);
    if (suoi.length >= MAX_PER_TELEFONO) return risposta({ esito: 'troppi' });
    const evento = cal.createEvent('Showroom: ' + nome, inizio, fine, { description: 'Telefono: ' + telefono + '\nPer: ' + argomento + (note ? '\nNote: ' + note : '') + '\n\nPrenotato dal sito' });
    evento.setTag('telefono', cifre);
    evento.addPopupReminder(60);
  } finally { blocco.releaseLock(); }
  try { MailApp.sendEmail(Session.getEffectiveUser().getEmail(), 'Nuovo appuntamento: ' + nome + ', ' + Utilities.formatDate(inizio, FUSO, 'dd/MM HH:mm'), 'Telefono: ' + telefono + '\nPer: ' + argomento + '\n' + note); } catch (e) { /* l'appuntamento è comunque in agenda */ }
  return risposta({ esito: 'ok' });
}

function prova() { Logger.log(doGet().getContent()); MailApp.getRemainingDailyQuota(); }
