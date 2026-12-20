/* ILS-Fortschritt – Cloudflare-Worker mit einem Durable Object („Daten“) für die ganze Schule.
 *
 * Wofür?  Die SuS melden sich auf den ILS-Seiten einmal an (Klasse antippen, Namen antippen, Geburtstag).
 *         Danach meldet das Handy jede erledigte Übung. Die Lehrkraft sieht auf /lehrkraft/
 *         eine Tabelle: wer hat welche Übung erledigt, wer hat den Auftrag abgeschlossen.
 *
 * Schnittstelle (alles JSON)
 *   SuS
 *     GET  /api/klassen                         → { klassen: ['3BFP2/1', …] }
 *     GET  /api/namen?klasse=…                  → { namen: [{ id, name: 'Vorname N.' }, …] }   (öffentlich: Namensauswahl)
 *     POST /api/anmelden  { klasse, id, geburtstag: 'JJJJ-MM-TT' }        angetippter Name (id aus /api/namen)
 *                    oder { klasse, vorname, geburtstag }                getippter Vorname (Rückfall, ältere Seiten)
 *                                               → { token, name, klasse }
 *                    Sperren → 429 { grund, minuten }: 'gesperrt' (40 Fehlversuche je Klasse in 10 Min.),
 *                    'gesperrt-netz' (20 je Gerät/Netz in 10 Min.), 'gesperrt-name' (5 je Name und Netz in 1 Std.)
 *     GET  /api/ich        (Authorization: Bearer <token>)  → { name, klasse, fortschritt }
 *     POST /api/melden     (Bearer) { ils, schritt, punkte, max, neustarts?, zuSchnell?, selbst?, selbstMax? }
 *     POST /api/live       (Bearer) { ils, schritt, phase, i, n }   aktueller Stand am Handy (für das Live-Rennen)
 *     POST /api/statistik  (Bearer) { ils, schritt, eintraege: [{ a, i, geloest, fehlerfrei, abbruch, f, d: [...] }] }
 *                          anonyme Fehlerstatistik je Aufgabe: wird OHNE Namen nur aufsummiert
 *                          nur bekannte Schritte (assets/auftraege.js); Abschluss erst nach allen Übungen
 *   ILS-Challenge (nach bestandenem Abschlussquiz, Bestenliste je ILS-Auftrag und Klasse)
 *     POST /api/challenge/start (Bearer) { ils }            → { laufId }   (Zeit misst der Server)
 *     POST /api/challenge/ende  (Bearer) { ils, laufId, aufgabenPunkte, anzahl }
 *                                                           → { punkte, bonus, sekunden, best, platz, von, liste }
 *     GET  /api/challenge/liste?ils=… (Bearer)              → Top 10 der eigenen Klasse (mit Siegerwappen) + eigener Platz
 *     POST /api/challenge/wappen (Bearer) { ils, bild }     Siegerwappen speichern (PNG, max. 128×128, nach eigenem Ergebnis)
 *   Lehrkraft (Kopfzeile X-Passwort = Secret LEHRKRAFT_PASSWORT)
 *     GET  /api/lehrkraft/stand                 → alle SuS mit Fortschritt
 *     POST /api/lehrkraft/import    { text }    Zeilen „Klasse;Name;TT.MM.JJJJ“
 *     POST /api/lehrkraft/haken     { sid, ils, schritt, setzen }   von Hand abhaken / entfernen
 *     POST /api/lehrkraft/abmelden  { sid }     alle Geräte dieser Person abmelden
 *     POST /api/lehrkraft/schueler-loeschen     { sid }
 *     POST /api/lehrkraft/auftrag-loeschen      { ils }   Fortschritt eines ILS-Auftrags löschen
 *     POST /api/lehrkraft/alles-loeschen        { bestaetigung: 'ALLES LÖSCHEN' }
 *     GET  /api/lehrkraft/statistik?ils=…       anonyme Fehlerstatistik je Aufgabe (alle Klassen zusammen)
 *     POST /api/lehrkraft/statistik-loeschen    { ils }   Statistik eines Auftrags zurücksetzen
 *     GET  /api/lehrkraft/wappen?ils=…          alle Siegerwappen eines Auftrags (Galerie)
 *     POST /api/lehrkraft/wappen-loeschen       { sid, ils }
 *     POST /api/lehrkraft/wappen-sperre         { sid, gesperrt }   Person vom Malen ausschließen (löscht ihre Wappen)
 *     POST /api/lehrkraft/wappen-gesehen        { ils, sids: [...] } angesehen → darf in der Siegerehrung erscheinen
 *   Quiz-Rennen im Klassenraum (Beamer + Handys, ohne Anmeldung): /api/rennen/… – siehe worker/src/rennen.js
 *
 * Datenschutz: Geburtsdaten werden nie gespeichert, nur ein Prüfwert (HMAC-SHA-256 mit einem
 * geheimen Schlüssel, der nur im Durable Object liegt). Die Anzeigenamen („Vorname N.“) je Klasse sind für die
 * Namensauswahl öffentlich abrufbar (/api/namen, Entscheidung der Lehrkraft vom 28.11.2026). Gespeichert werden Klasse, Anzeigename
 * („Vorname N.“) und welche Übung wann erledigt wurde – keine einzelnen Antworten. Die Fehlerstatistik je Aufgabe
 * ist anonym: Sie enthält nur Summen (wie oft gelöst, wie viele Fehler, welche Fehlklicks), keine Person und keine Klasse.
 * Gelöscht wird nur von Hand (Lehrkraft-Seite). Cloudflare-Protokolle sind abgeschaltet.
 */
import { DurableObject } from 'cloudflare:workers';
import '../../assets/auftraege.js';   // legt globalThis.ILS_AUFTRAEGE an (gleiche Datei wie auf der Website)
import { rennenAnfrage } from './rennen.js';   // Quiz-Rennen im Klassenraum (eigenes Durable Object je Raum)
export { Rennen } from './rennen.js';

const AUFTRAEGE = globalThis.ILS_AUFTRAEGE || [];
export function schrittFinden(ils, schritt) {
  const a = AUFTRAEGE.find((x) => x.id === ils);
  if (!a) return { auftrag: null, schritt: null };
  return { auftrag: a, schritt: a.schritte.find((x) => x.id === schritt) || null };
}

const MAX_KOERPER = 40000;          // Bytes je Anfrage (Import einer Klassenliste)
const MAX_SCHUELER = 400;
const MAX_AUFTRAEGE = 40;           // ILS-Aufträge je Person
const MAX_SCHRITTE = 30;            // Schritte je ILS-Auftrag
const FEHL_MAX = 40;                // fehlgeschlagene Anmeldungen je Klasse …
const FEHL_FENSTER_MS = 10 * 60000; // … in 10 Minuten, danach 10 Minuten Pause
// Sperre pro Gerät/Netz (Internet-Anschluss; in der Schule teilen sich alle Handys im WLAN einen):
const NETZ_FEHL_MAX = 20;             // fehlgeschlagene Anmeldungen aus einem Netz …
const NETZ_FENSTER_MS = 10 * 60000;   // … in 10 Minuten, danach 10 Minuten keine neuen Anmeldungen aus diesem Netz
const NAME_FEHL_MAX = 5;              // falsche Geburtstage für denselben Namen aus einem Netz …
const NAME_FENSTER_MS = 60 * 60000;   // … in 1 Stunde, danach 1 Stunde Pause für diesen Namen aus diesem Netz
const LK_FEHL_MAX = 10;             // falsche Lehrkraft-Passwörter …
const LK_FENSTER_MS = 15 * 60000;   // … in 15 Minuten

const KLASSE_MUSTER = /^[A-Za-z0-9][A-Za-z0-9/._ -]{0,19}$/;
const NAME_MUSTER = /^\p{L}[\p{L}\p{M} .'’-]{1,49}$/u;
const ILS_MUSTER = /^[a-z0-9-]{1,30}$/;
const SCHRITT_MUSTER = /^[a-z0-9-]{1,20}$/;
const TOKEN_MUSTER = /^[A-Za-z0-9]{32}$/;
const SID_MUSTER = /^[a-z0-9]{12}$/;
const DATUM_ISO = /^(\d{4})-(\d{2})-(\d{2})$/;
const LAUF_MUSTER = /^[A-Za-z0-9]{16}$/;
const LIVE_PHASEN = new Set(['start', 'karten', 'pause', 'schreiben', 'checkliste', 'fertig']);
// Anonyme Fehlerstatistik
const AUFGABE_MUSTER = /^[a-z0-9]{1,8}$/;          // Kennung einer Aufgabe (ILS.aufgabeId)
const DETAIL_MUSTER = /^[a-z0-9_>+-]{1,24}$/;       // Fehlklick, z. B. „e2>1“, „o3+“, „z0>klemme_fern“
const STAT_MAX_EINTRAEGE = 20;                      // je Anfrage
const STAT_MAX_AUFGABEN = 300;                      // je Übung
const STAT_MAX_DETAILS = 80;                        // verschiedene Fehlklicks je Aufgabe
// ILS-Challenge: wie die Klausur-Challenge der Lernkarten – 150 Punkte je Aufgabe, Zeitbonus bis 750 Punkte,
// der in 15 Minuten linear auf 0 sinkt und nur anteilig zu den richtigen Antworten zählt.
const CH_PUNKTE_JE_AUFGABE = 150;
const CH_BONUS_MAX = 750;
const CH_BONUS_SEK = 900;
const CH_TOP = 10;
const WAPPEN_MAX_BYTES = 40000;   // Länge der data:-Adresse
const WAPPEN_PREFIX = 'data:image/png;base64,';

// Prüft ein Siegerwappen: PNG, 32–128 Pixel breit und hoch, nicht zu groß
export function wappenPruefen(bild) {
  if (typeof bild !== 'string' || !bild.startsWith(WAPPEN_PREFIX) || bild.length > WAPPEN_MAX_BYTES) return false;
  let bytes;
  try { bytes = Uint8Array.from(atob(bild.slice(WAPPEN_PREFIX.length, WAPPEN_PREFIX.length + 44)), (c) => c.charCodeAt(0)); } catch (e) { return false; }
  const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (bytes.length < 24 || !sig.every((b, i) => bytes[i] === b)) return false;
  const breite = (bytes[16] << 24) | (bytes[17] << 16) | (bytes[18] << 8) | bytes[19];
  const hoehe = (bytes[20] << 24) | (bytes[21] << 16) | (bytes[22] << 8) | bytes[23];
  return breite >= 32 && breite <= 128 && hoehe >= 32 && hoehe <= 128;
}

// Einträge der Fehlerstatistik prüfen; null = ungültig
export function statistikPruefen(liste) {
  if (!Array.isArray(liste) || !liste.length || liste.length > STAT_MAX_EINTRAEGE) return null;
  const aus = [];
  for (const e of liste) {
    if (!e || typeof e !== 'object') return null;
    const a = String(e.a ?? '');
    const i = ganzzahl(e.i, 0, 500);
    const geloest = ganzzahl(e.geloest, 0, 1), fehlerfrei = ganzzahl(e.fehlerfrei, 0, 1), abbruch = ganzzahl(e.abbruch, 0, 1);
    const f = ganzzahl(e.f, 0, 50);
    const d = Array.isArray(e.d) ? e.d.map(String) : null;
    if (!AUFGABE_MUSTER.test(a) || [i, geloest, fehlerfrei, abbruch, f].includes(null) || !d || d.length > 30 || !d.every((x) => DETAIL_MUSTER.test(x))) return null;
    if (fehlerfrei && (!geloest || f)) return null;
    aus.push({ a, i, geloest, fehlerfrei, abbruch, f, d });
  }
  return aus;
}

const CORS = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
  'Access-Control-Allow-Headers': 'Content-Type, Authorization, X-Passwort',
  'Access-Control-Max-Age': '86400'
};

function antwort(daten, status = 200) {
  return new Response(JSON.stringify(daten), {
    status,
    headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', ...CORS }
  });
}

/* ---------- kleine Hilfen (exportiert für Tests) ---------- */

export function zufall(laenge, zeichen) {
  const zahlen = new Uint8Array(laenge);
  crypto.getRandomValues(zahlen);
  let aus = '';
  for (let i = 0; i < laenge; i++) aus += zeichen[zahlen[i] % zeichen.length];
  return aus;
}

// Namen vereinheitlichen: Groß/Klein, Umlaute, Akzente, Leer- und Sonderzeichen spielen keine Rolle.
export function normName(s) {
  return String(s || '').toLowerCase()
    .replace(/ä/g, 'ae').replace(/ö/g, 'oe').replace(/ü/g, 'ue').replace(/ß/g, 'ss')
    .normalize('NFKD').replace(/[̀-ͯ]/g, '')
    .replace(/[^a-z]/g, '');
}

// „05.09.1999“, „5.9.1999“ oder „1999-09-05“ → „1999-09-05“ (sonst null)
export function datumLesen(text) {
  const t = String(text || '').trim();
  let j, m, d;
  let r = /^(\d{1,2})\.(\d{1,2})\.(\d{4})$/.exec(t);
  if (r) { d = +r[1]; m = +r[2]; j = +r[3]; } else {
    r = DATUM_ISO.exec(t);
    if (!r) return null;
    j = +r[1]; m = +r[2]; d = +r[3];
  }
  if (j < 1930 || j > 2020) return null;
  const dt = new Date(Date.UTC(j, m - 1, d));
  if (dt.getUTCFullYear() !== j || dt.getUTCMonth() !== m - 1 || dt.getUTCDate() !== d) return null;
  return `${j}-${String(m).padStart(2, '0')}-${String(d).padStart(2, '0')}`;
}

// Aus „Anna Maria S.“ → Vornamen „annamaria“ und erster Vorname „anna“
export function vornamenAus(name) {
  const teile = String(name).trim().split(/\s+/);
  const vor = teile.length > 1 ? teile.slice(0, -1) : teile;
  return { vn: normName(vor[0]), vnVoll: normName(vor.join('')) };
}

// Jeder einzelne Vorname: „Kim Lea V.“ → ['kim', 'lea'], „Max-Paul D.“ → ['maxpaul', 'max', 'paul'].
// So klappt die Anmeldung auch mit dem Rufnamen (z. B. „Lea“), wenn er in der Klassenliste mit drinsteht.
export function alleVornamen(name) {
  const teile = String(name).trim().split(/\s+/);
  const vor = teile.length > 1 ? teile.slice(0, -1) : teile;
  const liste = [];
  for (const v of vor) {
    for (const t of [v, ...v.split(/[-‐'’]/)]) {
      const n = normName(t);
      if (n && !liste.includes(n)) liste.push(n);
    }
  }
  return liste;
}

// Eine Zeile der Klassenliste: „Klasse;Name;Geburtsdatum“ (auch mit Tabulator, z. B. aus Excel)
export function zeileLesen(zeile) {
  const teile = zeile.split(/\t|;/).map((t) => t.trim());
  if (teile.length < 3) return { fehler: 'Drei Angaben nötig: Klasse; Name; Geburtsdatum' };
  const [klasse, name, datumText] = teile;
  if (!KLASSE_MUSTER.test(klasse)) return { fehler: 'Klasse ungültig' };
  const sauber = name.replace(/\s+/g, ' ');
  if (!NAME_MUSTER.test(sauber) || normName(sauber).length < 2) return { fehler: 'Name ungültig' };
  const datum = datumLesen(datumText);
  if (!datum) return { fehler: 'Geburtsdatum ungültig (Format TT.MM.JJJJ)' };
  return { klasse, name: sauber, datum };
}

function ganzzahl(w, min, max) {
  const n = Number(w);
  return Number.isInteger(n) && n >= min && n <= max ? n : null;
}

async function jsonLesen(request) {
  const text = await request.text();
  if (text.length > MAX_KOERPER) return null;
  try { return JSON.parse(text); } catch (e) { return null; }
}

function bearer(request) {
  const m = /^Bearer\s+(\S+)$/.exec(request.headers.get('Authorization') || '');
  return m && TOKEN_MUSTER.test(m[1]) ? m[1] : null;
}

// Internet-Adresse des Geräts (bei Cloudflare immer gesetzt). Sie wird nie gespeichert, nur ein Prüfwert davon (netzKennung).
function netzAus(request) {
  return String(request.headers.get('CF-Connecting-IP') || '').slice(0, 64);
}

// Zähler mit Zeitfenster { start, anzahl } für die Sperren
const zaehlerVoll = (z, max, fenster, jetzt) => !!z && z.anzahl >= max && jetzt - z.start < fenster;
const zaehlerPlus = (z, fenster, jetzt) => (!z || jetzt - z.start >= fenster ? { start: jetzt, anzahl: 1 } : { start: z.start, anzahl: z.anzahl + 1 });
const restMinuten = (z, fenster, jetzt) => Math.max(1, Math.ceil((z.start + fenster - jetzt) / 60000));

function passwortAus(request) {
  try { return decodeURIComponent(request.headers.get('X-Passwort') || ''); } catch (e) { return ''; }
}

async function sha256(text) {
  return new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(String(text))));
}

// Vergleich in konstanter Zeit (über die Hashwerte, damit auch die Länge nichts verrät)
async function gleichSicher(a, b) {
  const [x, y] = await Promise.all([sha256(a), sha256(b)]);
  let u = 0;
  for (let i = 0; i < x.length; i++) u |= x[i] ^ y[i];
  return u === 0;
}

const STATUS = { ungueltig: 400, abgemeldet: 401, 'nicht-gefunden': 401, passwort: 401, gesperrt: 429, 'gesperrt-netz': 429, 'gesperrt-name': 429,
  unbekannt: 404, voll: 409, voraussetzung: 409,
  'zu-schnell': 400, 'lauf-unbekannt': 409, 'wappen-gesperrt': 403, 'passwort-fehlt': 503 };
const mitStatus = (erg) => antwort(erg, erg.ok ? 200 : (STATUS[erg.grund] || 400));

/* ---------- Worker ---------- */

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const weg = url.pathname.replace(/\/+$/, '') || '/';
    const methode = request.method;
    if (methode === 'OPTIONS') return new Response(null, { status: 204, headers: CORS });
    const daten = env.DATEN.get(env.DATEN.idFromName('schule'));

    try {
      /* ----- Quiz-Rennen am Beamer (worker/src/rennen.js) ----- */
      if (weg.startsWith('/api/rennen/')) return await rennenAnfrage(request, env, url, weg);

      if (weg === '/' && methode === 'GET') {
        return antwort({ dienst: 'ILS Pflege – Fortschritt', ok: true, passwortGesetzt: !!env.LEHRKRAFT_PASSWORT, auftraege: AUFTRAEGE.map((a) => a.id) });
      }

      /* ----- SuS ----- */
      if (weg === '/api/klassen' && methode === 'GET') return antwort(await daten.klassen());

      // Namensauswahl: Anzeigenamen einer Klasse (ohne Geburtsdaten oder Prüfwerte)
      if (weg === '/api/namen' && methode === 'GET') {
        const klasse = String(url.searchParams.get('klasse') ?? '').trim();
        if (!KLASSE_MUSTER.test(klasse)) return antwort({ ok: false, grund: 'ungueltig' }, 400);
        return antwort(await daten.namen(klasse));
      }

      if (weg === '/api/anmelden' && methode === 'POST') {
        const d = await jsonLesen(request);
        const klasse = String(d?.klasse ?? '').trim();
        const datum = DATUM_ISO.test(String(d?.geburtstag ?? '')) ? datumLesen(d?.geburtstag) : null;
        if (d?.id !== undefined && d?.id !== null && d?.id !== '') {
          const id = String(d.id);
          if (!KLASSE_MUSTER.test(klasse) || !SID_MUSTER.test(id) || !datum) return antwort({ ok: false, grund: 'ungueltig' }, 400);
          return mitStatus(await daten.anmelden(klasse, '', datum, id, netzAus(request)));
        }
        const vorname = String(d?.vorname ?? '').trim();
        if (!KLASSE_MUSTER.test(klasse) || normName(vorname).length < 1 || vorname.length > 60 || !datum) {
          return antwort({ ok: false, grund: 'ungueltig' }, 400);
        }
        return mitStatus(await daten.anmelden(klasse, vorname, datum, null, netzAus(request)));
      }

      if (weg === '/api/ich' && methode === 'GET') {
        const token = bearer(request);
        if (!token) return antwort({ ok: false, grund: 'abgemeldet' }, 401);
        return mitStatus(await daten.ich(token));
      }

      if (weg === '/api/melden' && methode === 'POST') {
        const token = bearer(request);
        if (!token) return antwort({ ok: false, grund: 'abgemeldet' }, 401);
        const d = await jsonLesen(request);
        const ils = String(d?.ils ?? '');
        const schritt = String(d?.schritt ?? '');
        const max = ganzzahl(d?.max, 1, 1000);
        const punkte = ganzzahl(d?.punkte, 0, 1000);
        if (!ILS_MUSTER.test(ils) || !SCHRITT_MUSTER.test(schritt) || max === null || punkte === null || punkte > max) {
          return antwort({ ok: false, grund: 'ungueltig' }, 400);
        }
        const bekannt = schrittFinden(ils, schritt);
        if (!bekannt.schritt) return antwort({ ok: false, grund: 'unbekannter-schritt' }, 400);
        const zusatz = {};
        for (const [feld, max2] of [['neustarts', 999], ['zuSchnell', 999], ['selbst', 100], ['selbstMax', 100]]) {
          if (d[feld] === undefined || d[feld] === null) continue;
          const w = ganzzahl(d[feld], 0, max2);
          if (w === null) return antwort({ ok: false, grund: 'ungueltig' }, 400);
          zusatz[feld] = w;
        }
        if (zusatz.selbst !== undefined && !(zusatz.selbstMax >= 1 && zusatz.selbst <= zusatz.selbstMax)) {
          return antwort({ ok: false, grund: 'ungueltig' }, 400);
        }
        const voraussetzungen = bekannt.schritt.abschluss ? bekannt.auftrag.schritte.filter((x) => !x.abschluss).map((x) => x.id) : [];
        return mitStatus(await daten.melden(token, ils, schritt, punkte, max, zusatz, voraussetzungen));
      }

      // Live-Stand: Wo ist die Person gerade? (Übung, Phase, Aufgabe i von n) – für das Live-Rennen am Beamer
      if (weg === '/api/live' && methode === 'POST') {
        const token = bearer(request);
        if (!token) return antwort({ ok: false, grund: 'abgemeldet' }, 401);
        const d = await jsonLesen(request);
        const ils = String(d?.ils ?? '');
        const schritt = String(d?.schritt ?? '');
        const phase = String(d?.phase ?? '');
        const i = ganzzahl(d?.i, 0, 200);
        const n = ganzzahl(d?.n, 0, 200);
        if (!ILS_MUSTER.test(ils) || !SCHRITT_MUSTER.test(schritt) || !schrittFinden(ils, schritt).schritt || !LIVE_PHASEN.has(phase)
          || i === null || n === null || i > n) {
          return antwort({ ok: false, grund: 'ungueltig' }, 400);
        }
        return mitStatus(await daten.live(token, ils, schritt, phase, i, n));
      }

      // Anonyme Fehlerstatistik je Aufgabe (nur Summen, ohne Person)
      if (weg === '/api/statistik' && methode === 'POST') {
        const token = bearer(request);
        if (!token) return antwort({ ok: false, grund: 'abgemeldet' }, 401);
        const d = await jsonLesen(request);
        const ils = String(d?.ils ?? '');
        const schritt = String(d?.schritt ?? '');
        const eintraege = statistikPruefen(d?.eintraege);
        if (!ILS_MUSTER.test(ils) || !SCHRITT_MUSTER.test(schritt) || !schrittFinden(ils, schritt).schritt || !eintraege) {
          return antwort({ ok: false, grund: 'ungueltig' }, 400);
        }
        return mitStatus(await daten.statistik(token, ils, schritt, eintraege));
      }

      /* ----- ILS-Challenge ----- */
      if (weg.startsWith('/api/challenge/')) {
        const token = bearer(request);
        if (!token) return antwort({ ok: false, grund: 'abgemeldet' }, 401);
        const aktion = weg.slice('/api/challenge/'.length);
        if (aktion === 'liste' && methode === 'GET') {
          const ils = url.searchParams.get('ils') || '';
          if (!schrittFinden(ils, 'x').auftrag) return antwort({ ok: false, grund: 'ungueltig' }, 400);
          return mitStatus(await daten.challengeListe(token, ils));
        }
        if (methode !== 'POST') return antwort({ ok: false, grund: 'nicht-gefunden' }, 404);
        const d = await jsonLesen(request);
        const ils = String(d?.ils ?? '');
        const auftrag = schrittFinden(ils, 'x').auftrag;
        if (!auftrag) return antwort({ ok: false, grund: 'ungueltig' }, 400);
        const quiz = auftrag.schritte.find((x) => x.abschluss);
        if (aktion === 'start') return mitStatus(await daten.challengeStart(token, ils, quiz ? quiz.id : null));
        if (aktion === 'wappen') {
          if (!wappenPruefen(d?.bild)) return antwort({ ok: false, grund: 'ungueltig' }, 400);
          return mitStatus(await daten.wappenSpeichern(token, ils, d.bild));
        }
        if (aktion === 'ende') {
          const laufId = String(d?.laufId ?? '');
          const anzahl = ganzzahl(d?.anzahl, 5, 40);
          const ap = ganzzahl(d?.aufgabenPunkte, 0, 40 * CH_PUNKTE_JE_AUFGABE);
          if (!LAUF_MUSTER.test(laufId) || anzahl === null || ap === null || ap > anzahl * CH_PUNKTE_JE_AUFGABE) {
            return antwort({ ok: false, grund: 'ungueltig' }, 400);
          }
          const minSek = Number.isFinite(Number(env.CHALLENGE_MIN_SEK_JE_AUFGABE)) ? Number(env.CHALLENGE_MIN_SEK_JE_AUFGABE) : 2;
          return mitStatus(await daten.challengeEnde(token, ils, laufId, ap, anzahl, minSek));
        }
        return antwort({ ok: false, grund: 'nicht-gefunden' }, 404);
      }

      /* ----- Lehrkraft ----- */
      if (weg.startsWith('/api/lehrkraft/')) {
        if (!env.LEHRKRAFT_PASSWORT) return antwort({ ok: false, grund: 'passwort-fehlt' }, 503);
        const zugang = await daten.lehrkraftPruefen(passwortAus(request));
        if (!zugang.ok) return mitStatus(zugang);
        const aktion = weg.slice('/api/lehrkraft/'.length);

        if (aktion === 'stand' && methode === 'GET') return mitStatus(await daten.stand());
        if (aktion === 'statistik' && methode === 'GET') {
          const ils = url.searchParams.get('ils') || '';
          if (!ILS_MUSTER.test(ils)) return antwort({ ok: false, grund: 'ungueltig' }, 400);
          return mitStatus(await daten.statistikLesen(ils));
        }
        if (aktion === 'wappen' && methode === 'GET') {
          const ils = url.searchParams.get('ils') || '';
          if (!ILS_MUSTER.test(ils)) return antwort({ ok: false, grund: 'ungueltig' }, 400);
          return mitStatus(await daten.wappenGalerie(ils));
        }
        if (methode !== 'POST') return antwort({ ok: false, grund: 'nicht-gefunden' }, 404);
        const d = await jsonLesen(request);
        if (!d || typeof d !== 'object') return antwort({ ok: false, grund: 'ungueltig' }, 400);
        const sid = String(d.sid ?? '');

        if (aktion === 'import') {
          if (typeof d.text !== 'string') return antwort({ ok: false, grund: 'ungueltig' }, 400);
          return mitStatus(await daten.importieren(d.text));
        }
        if (aktion === 'haken') {
          const ils = String(d.ils ?? ''), schritt = String(d.schritt ?? '');
          if (!SID_MUSTER.test(sid) || !ILS_MUSTER.test(ils) || !SCHRITT_MUSTER.test(schritt)) return antwort({ ok: false, grund: 'ungueltig' }, 400);
          return mitStatus(await daten.haken(sid, ils, schritt, d.setzen === true));
        }
        if (aktion === 'abmelden' || aktion === 'schueler-loeschen') {
          if (!SID_MUSTER.test(sid)) return antwort({ ok: false, grund: 'ungueltig' }, 400);
          return mitStatus(aktion === 'abmelden' ? await daten.abmeldenAlle(sid) : await daten.schuelerLoeschen(sid));
        }
        if (aktion === 'wappen-loeschen' || aktion === 'wappen-sperre' || aktion === 'wappen-gesehen') {
          const ils = String(d.ils ?? '');
          if (aktion === 'wappen-gesehen') {
            const sids = Array.isArray(d.sids) ? d.sids.map(String) : [];
            if (!ILS_MUSTER.test(ils) || !sids.every((x) => SID_MUSTER.test(x)) || sids.length > MAX_SCHUELER) return antwort({ ok: false, grund: 'ungueltig' }, 400);
            return mitStatus(await daten.wappenGesehen(ils, sids));
          }
          if (!SID_MUSTER.test(sid)) return antwort({ ok: false, grund: 'ungueltig' }, 400);
          if (aktion === 'wappen-loeschen') {
            if (!ILS_MUSTER.test(ils)) return antwort({ ok: false, grund: 'ungueltig' }, 400);
            return mitStatus(await daten.wappenLoeschen(sid, ils));
          }
          return mitStatus(await daten.wappenSperre(sid, d.gesperrt === true));
        }
        if (aktion === 'statistik-loeschen') {
          const ils = String(d.ils ?? '');
          if (!ILS_MUSTER.test(ils)) return antwort({ ok: false, grund: 'ungueltig' }, 400);
          return mitStatus(await daten.statistikLoeschen(ils));
        }
        if (aktion === 'auftrag-loeschen') {
          const ils = String(d.ils ?? '');
          if (!ILS_MUSTER.test(ils)) return antwort({ ok: false, grund: 'ungueltig' }, 400);
          return mitStatus(await daten.auftragLoeschen(ils));
        }
        if (aktion === 'alles-loeschen') {
          if (d.bestaetigung !== 'ALLES LÖSCHEN') return antwort({ ok: false, grund: 'ungueltig' }, 400);
          return mitStatus(await daten.allesLoeschen());
        }
      }

      return antwort({ ok: false, grund: 'nicht-gefunden' }, 404);
    } catch (e) {
      return antwort({ ok: false, grund: 'serverfehler' }, 500);
    }
  }
};

/* ---------- Durable Object: alle Daten der Schule ----------
 * Schlüssel im Speicher:
 *   geheim          zufälliger Schlüssel für die Geburtstags-Prüfwerte (verlässt das Objekt nie)
 *   s:<sid>         { sid, klasse, name, vn, vnVoll, geb (Prüfwert), angelegt, ersteAnmeldung, zuletzt }
 *   p:<sid>         { <ils>: { <schritt>: { um, punkte, max, quelle: 'sus'|'lehrkraft', zuletzt } } }
 *   t:<token>       { sid, um }   (angemeldetes Gerät)
 *   c:<ils>:<sid>   { punkte, aufgabenPunkte, sekunden, um, spiele }  bestes Challenge-Ergebnis
 *   lauf:<ils>:<sid> { laufId, start }  laufende Challenge (Zeit misst der Server)
 *   w:<ils>:<sid>   { bild, um, gesehen }  Siegerwappen (PNG als data:-Adresse)
 *   wsperre:<sid>   true                  Person darf kein Siegerwappen malen
 *   live:<ils>:<sid> { schritt, phase, i, n, um }  zuletzt gemeldeter Stand am Handy (Live-Rennen)
 *   stat:<ils>:<schritt> { <aufgabe>: { i, n, ok, x, f, d: { <fehlklick>: anzahl }, um } }  anonyme Fehlerstatistik
 *                   (n = gelöst, ok = davon ohne Fehler, x = Neustarts ausgelöst, f = Fehler/Herzen, d = Fehlklicks)
 *   fehl:<klasse>   { start, anzahl }  fehlgeschlagene Anmeldungen
 *   netzfehl:<netz> { start, anzahl }  fehlgeschlagene Anmeldungen aus einem Netz (netz = Prüfwert der Internet-Adresse)
 *   namefehl:<netz>:<sid> { start, anzahl }  falsche Geburtstage für einen Namen aus einem Netz
 *                   (beide werden per Alarm nach Ablauf des Zeitfensters gelöscht, spätestens ca. 75 Min. nach dem ersten Fehlversuch)
 *   lkfehl          { start, anzahl }  falsche Lehrkraft-Passwörter */
export class Daten extends DurableObject {
  async schluessel() {
    if (this._schluessel) return this._schluessel;
    let roh = await this.ctx.storage.get('geheim');
    if (!roh) {
      roh = zufall(64, '0123456789abcdef');
      await this.ctx.storage.put('geheim', roh);
    }
    const bytes = new Uint8Array(roh.match(/../g).map((h) => parseInt(h, 16)));
    this._schluessel = await crypto.subtle.importKey('raw', bytes, { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
    return this._schluessel;
  }

  // Prüfwert der Internet-Adresse (HMAC, gekürzt) – die Adresse selbst wird nicht gespeichert
  async netzKennung(ip) {
    const sig = await crypto.subtle.sign('HMAC', await this.schluessel(), new TextEncoder().encode('ip|' + (ip || 'unbekannt')));
    return Array.from(new Uint8Array(sig).slice(0, 8), (b) => b.toString(16).padStart(2, '0')).join('');
  }

  // Abgelaufene Sperr-Zähler löschen (Alarm des Durable Objects)
  async aufraeumenPlanen() {
    if ((await this.ctx.storage.getAlarm()) === null) await this.ctx.storage.setAlarm(Date.now() + NAME_FENSTER_MS + 60000);
  }

  async alarm() {
    const jetzt = Date.now();
    const weg = [];
    let rest = false;
    for (const [praefix, fenster] of [['netzfehl:', NETZ_FENSTER_MS], ['namefehl:', NAME_FENSTER_MS], ['fehl:', FEHL_FENSTER_MS]]) {
      for (const [k, z] of await this.ctx.storage.list({ prefix: praefix })) {
        if (!z || jetzt - z.start >= fenster) weg.push(k); else rest = true;
      }
    }
    for (let i = 0; i < weg.length; i += 100) await this.ctx.storage.delete(weg.slice(i, i + 100));
    if (rest) await this.ctx.storage.setAlarm(jetzt + 15 * 60000);
  }

  async pruefwert(datum) {
    const sig = await crypto.subtle.sign('HMAC', await this.schluessel(), new TextEncoder().encode('geb|' + datum));
    return Array.from(new Uint8Array(sig), (b) => b.toString(16).padStart(2, '0')).join('');
  }

  async alleSchueler() {
    return [...(await this.ctx.storage.list({ prefix: 's:' })).values()];
  }

  async klassen() {
    const k = [...new Set((await this.alleSchueler()).map((s) => s.klasse))].sort();
    return { ok: true, klassen: k };
  }

  // Namensauswahl: nur Kennung und Anzeigename, sortiert
  async namen(klasse) {
    const namen = (await this.alleSchueler()).filter((s) => s.klasse === klasse)
      .map((s) => ({ id: s.sid, name: s.name }))
      .sort((a, b) => a.name.localeCompare(b.name, 'de'));
    return { ok: true, klasse, namen };
  }

  /* ----- Anmeldung der SuS ----- */
  // id gesetzt = Name aus der Liste angetippt (dann zählt nur noch der Geburtstag), sonst getippter Vorname
  // netz = Internet-Adresse des Geräts (nur für die Sperre pro Gerät/Netz, gespeichert wird nur ein Prüfwert)
  async anmelden(klasse, vorname, datum, id = null, netz = '') {
    const jetzt = Date.now();
    const fehlSchl = 'fehl:' + klasse;
    const netzId = await this.netzKennung(netz);
    const netzSchl = 'netzfehl:' + netzId;
    const nameSchl = id ? `namefehl:${netzId}:${id}` : null;
    const zaehler = await this.ctx.storage.get([fehlSchl, netzSchl, ...(nameSchl ? [nameSchl] : [])]);
    const fehl = zaehler.get(fehlSchl), netzFehl = zaehler.get(netzSchl), nameFehl = nameSchl ? zaehler.get(nameSchl) : undefined;
    if (zaehlerVoll(fehl, FEHL_MAX, FEHL_FENSTER_MS, jetzt)) {
      return { ok: false, grund: 'gesperrt', minuten: restMinuten(fehl, FEHL_FENSTER_MS, jetzt) };
    }
    if (zaehlerVoll(netzFehl, NETZ_FEHL_MAX, NETZ_FENSTER_MS, jetzt)) {
      return { ok: false, grund: 'gesperrt-netz', minuten: restMinuten(netzFehl, NETZ_FENSTER_MS, jetzt) };
    }
    if (zaehlerVoll(nameFehl, NAME_FEHL_MAX, NAME_FENSTER_MS, jetzt)) {
      return { ok: false, grund: 'gesperrt-name', minuten: restMinuten(nameFehl, NAME_FENSTER_MS, jetzt) };
    }
    const geb = await this.pruefwert(datum);
    const getippt = normName(vorname);
    let treffer;
    if (id) {
      const s = await this.ctx.storage.get('s:' + id);
      treffer = s && s.klasse === klasse && s.geb === geb ? [s] : [];
    } else {
      // Der Geburtstag ist das Entscheidende; beim Vornamen genügt der richtige Anfangsbuchstabe IRGENDEINES
      // eingetragenen Vornamens (so stören Schreibvarianten wie „Mohamed/Mohammed“ nicht, und Rufnamen wie
      // „Lea“ bei „Kim Lea V.“ oder „Joy“ bei „Ada Joy O.“ klappen auch).
      treffer = (await this.alleSchueler()).filter((s) => s.klasse === klasse && s.geb === geb
        && alleVornamen(s.name).some((v) => v[0] === getippt[0]));
      if (treffer.length > 1) {
        // Gleicher Geburtstag in einer Klasse: Zuerst entscheidet (wie bisher) der erste Vorname, erst danach die weiteren.
        // So bleibt jede Anmeldung, die schon vorher eindeutig war, genau so wie sie war.
        const gemeinsam = (a, b) => { let i = 0; while (i < a.length && i < b.length && a[i] === b[i]) i++; return i; };
        const werte = treffer.map((s) => 100 * Math.max(gemeinsam(getippt, s.vnVoll), gemeinsam(getippt, s.vn))
          + Math.max(0, ...alleVornamen(s.name).map((v) => gemeinsam(getippt, v))));
        const best = Math.max(...werte);
        treffer = treffer.filter((s, i) => werte[i] === best);
      }
    }
    if (treffer.length !== 1) {
      const schreiben = { [fehlSchl]: zaehlerPlus(fehl, FEHL_FENSTER_MS, jetzt), [netzSchl]: zaehlerPlus(netzFehl, NETZ_FENSTER_MS, jetzt) };
      if (nameSchl) schreiben[nameSchl] = zaehlerPlus(nameFehl, NAME_FENSTER_MS, jetzt);
      await this.ctx.storage.put(schreiben);
      await this.aufraeumenPlanen();
      return { ok: false, grund: treffer.length > 1 ? 'mehrdeutig' : 'nicht-gefunden' };
    }
    // Richtig angemeldet: Zähler für diesen Namen zurücksetzen (der Zähler fürs Netz bleibt – sonst könnte man ihn
    // mit der eigenen Anmeldung immer wieder leeren)
    if (nameSchl && nameFehl) await this.ctx.storage.delete(nameSchl);
    const s = treffer[0];
    const token = zufall(32, 'ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789');
    await this.ctx.storage.put('t:' + token, { sid: s.sid, um: jetzt });
    if (!s.ersteAnmeldung) { s.ersteAnmeldung = jetzt; await this.ctx.storage.put('s:' + s.sid, s); }
    return { ok: true, token, name: s.name, klasse: s.klasse };
  }

  async schuelerZuToken(token) {
    const t = await this.ctx.storage.get('t:' + token);
    if (!t) return null;
    return (await this.ctx.storage.get('s:' + t.sid)) || null;
  }

  async ich(token) {
    const s = await this.schuelerZuToken(token);
    if (!s) return { ok: false, grund: 'abgemeldet' };
    return { ok: true, name: s.name, klasse: s.klasse, fortschritt: (await this.ctx.storage.get('p:' + s.sid)) || {} };
  }

  async melden(token, ils, schritt, punkte, max, zusatz = {}, voraussetzungen = []) {
    const s = await this.schuelerZuToken(token);
    if (!s) return { ok: false, grund: 'abgemeldet' };
    const schl = 'p:' + s.sid;
    const p = (await this.ctx.storage.get(schl)) || {};
    const fehlt = voraussetzungen.filter((v) => !(p[ils] && p[ils][v]));
    if (fehlt.length) return { ok: false, grund: 'voraussetzung', fehlt };
    if (!p[ils] && Object.keys(p).length >= MAX_AUFTRAEGE) return { ok: false, grund: 'voll' };
    const auftrag = p[ils] || {};
    if (!auftrag[schritt] && Object.keys(auftrag).length >= MAX_SCHRITTE) return { ok: false, grund: 'voll' };
    const jetzt = Date.now();
    const alt = auftrag[schritt];
    if (!alt || alt.quelle === 'lehrkraft') {
      auftrag[schritt] = { um: alt ? alt.um : jetzt, punkte, max, quelle: 'sus', zuletzt: jetzt, ...zusatz };
    } else {
      // Erstes Erledigt-Datum bleibt; bestes Ergebnis zählt; Neustarts/Tempo-Warnungen sind Gesamtzahlen
      if (punkte / max > alt.punkte / alt.max) { alt.punkte = punkte; alt.max = max; }
      for (const f of ['neustarts', 'zuSchnell']) if (zusatz[f] !== undefined) alt[f] = Math.max(alt[f] || 0, zusatz[f]);
      if (zusatz.selbstMax && (!alt.selbstMax || zusatz.selbst / zusatz.selbstMax >= alt.selbst / alt.selbstMax)) {
        alt.selbst = zusatz.selbst; alt.selbstMax = zusatz.selbstMax;
      }
      alt.zuletzt = jetzt;
    }
    p[ils] = auftrag;
    s.zuletzt = jetzt;
    await this.ctx.storage.put({ [schl]: p, ['s:' + s.sid]: s });
    return { ok: true, fortschritt: p };
  }

  /* ----- Lehrkraft ----- */
  async lehrkraftPruefen(passwort) {
    const jetzt = Date.now();
    const fehl = await this.ctx.storage.get('lkfehl');
    if (fehl && fehl.anzahl >= LK_FEHL_MAX && jetzt - fehl.start < LK_FENSTER_MS) {
      return { ok: false, grund: 'gesperrt', minuten: Math.ceil((fehl.start + LK_FENSTER_MS - jetzt) / 60000) };
    }
    if (passwort && await gleichSicher(passwort, this.env.LEHRKRAFT_PASSWORT)) return { ok: true };
    const neu = !fehl || jetzt - fehl.start >= LK_FENSTER_MS ? { start: jetzt, anzahl: 1 } : { start: fehl.start, anzahl: fehl.anzahl + 1 };
    await this.ctx.storage.put('lkfehl', neu);
    return { ok: false, grund: 'passwort' };
  }

  async live(token, ils, schritt, phase, i, n) {
    const s = await this.schuelerZuToken(token);
    if (!s) return { ok: false, grund: 'abgemeldet' };
    await this.ctx.storage.put(`live:${ils}:${s.sid}`, { schritt, phase, i, n, um: Date.now() });
    return { ok: true };
  }

  /* ----- Anonyme Fehlerstatistik ----- */
  async statistik(token, ils, schritt, eintraege) {
    if (!(await this.schuelerZuToken(token))) return { ok: false, grund: 'abgemeldet' };   // nur Angemeldete; die Person wird NICHT gespeichert
    const schl = `stat:${ils}:${schritt}`;
    const st = (await this.ctx.storage.get(schl)) || {};
    for (const e of eintraege) {
      if (!st[e.a] && Object.keys(st).length >= STAT_MAX_AUFGABEN) continue;
      const z = st[e.a] || (st[e.a] = { i: e.i, n: 0, ok: 0, x: 0, f: 0, d: {} });
      z.i = e.i;
      z.n += e.geloest; z.ok += e.fehlerfrei; z.x += e.abbruch; z.f += e.f;
      for (const k of e.d) {
        if (z.d[k] === undefined && Object.keys(z.d).length >= STAT_MAX_DETAILS) continue;
        z.d[k] = (z.d[k] || 0) + 1;
      }
      z.um = Date.now();
    }
    await this.ctx.storage.put(schl, st);
    return { ok: true };
  }

  async statistikLesen(ils) {
    const alle = await this.ctx.storage.list({ prefix: `stat:${ils}:` });
    const statistik = {};
    for (const [k, v] of alle) statistik[k.slice(`stat:${ils}:`.length)] = v;
    return { ok: true, statistik };
  }

  async statistikLoeschen(ils) {
    const weg = [...(await this.ctx.storage.list({ prefix: `stat:${ils}:` })).keys()];
    if (weg.length) await this.ctx.storage.delete(weg);
    return { ok: true, geloescht: weg.length };
  }

  async stand() {
    const [schueler, fortschritte, tokens, challenges, wappen, sperren, lives] = await Promise.all([
      this.alleSchueler(),
      this.ctx.storage.list({ prefix: 'p:' }),
      this.ctx.storage.list({ prefix: 't:' }),
      this.ctx.storage.list({ prefix: 'c:' }),
      this.ctx.storage.list({ prefix: 'w:' }),
      this.ctx.storage.list({ prefix: 'wsperre:' }),
      this.ctx.storage.list({ prefix: 'live:' })
    ]);
    const liveInfo = {};
    for (const [k, l] of lives) {
      const [, ils, sid] = k.split(':');
      (liveInfo[sid] = liveInfo[sid] || {})[ils] = l;
    }
    const wappenInfo = {};
    for (const [k, w] of wappen) {
      const [, ils, sid] = k.split(':');
      (wappenInfo[sid] = wappenInfo[sid] || {})[ils] = { gesehen: !!w.gesehen };
    }
    const geraete = {};
    for (const t of tokens.values()) geraete[t.sid] = (geraete[t.sid] || 0) + 1;
    const challenge = {};
    for (const [k, c] of challenges) {
      const [, ils, sid] = k.split(':');
      (challenge[sid] = challenge[sid] || {})[ils] = c;
    }
    return {
      ok: true,
      jetzt: Date.now(),
      schueler: schueler.map((s) => ({
        sid: s.sid, klasse: s.klasse, name: s.name,
        ersteAnmeldung: s.ersteAnmeldung || null, zuletzt: s.zuletzt || null,
        geraete: geraete[s.sid] || 0,
        fortschritt: fortschritte.get('p:' + s.sid) || {},
        challenge: challenge[s.sid] || {},
        wappen: wappenInfo[s.sid] || {},
        malenGesperrt: sperren.has('wsperre:' + s.sid),
        live: liveInfo[s.sid] || {}
      }))
    };
  }

  // Klassenliste übernehmen: neue Personen anlegen, bekannte (gleiche Klasse + Name) aktualisieren.
  // Niemand wird hier gelöscht; der Fortschritt bleibt erhalten.
  async importieren(text) {
    const zeilen = String(text).split(/\r?\n/);
    const vorhanden = await this.alleSchueler();
    const index = new Map(vorhanden.map((s) => [s.klasse + '|' + normName(s.name), s]));
    const fehler = [];
    const schreiben = {};
    let neu = 0, aktualisiert = 0;
    for (let i = 0; i < zeilen.length; i++) {
      const roh = zeilen[i].trim();
      if (!roh || /^klasse\s*[;\t]/i.test(roh)) continue;   // Leerzeilen und Kopfzeile überspringen
      const z = zeileLesen(roh);
      if (z.fehler) { fehler.push({ zeile: i + 1, text: z.fehler }); continue; }
      const schl = z.klasse + '|' + normName(z.name);
      const geb = await this.pruefwert(z.datum);
      const { vn, vnVoll } = vornamenAus(z.name);
      let s = index.get(schl);
      if (s) {
        s = { ...s, name: z.name, vn, vnVoll, geb };
        aktualisiert++;
      } else {
        if (index.size >= MAX_SCHUELER) { fehler.push({ zeile: i + 1, text: 'Zu viele Personen' }); continue; }
        s = { sid: zufall(12, 'abcdefghijkmnopqrstuvwxyz0123456789'), klasse: z.klasse, name: z.name, vn, vnVoll, geb, angelegt: Date.now() };
        neu++;
      }
      index.set(schl, s);
      schreiben['s:' + s.sid] = s;
    }
    const eintraege = Object.entries(schreiben);
    for (let i = 0; i < eintraege.length; i += 100) {
      await this.ctx.storage.put(Object.fromEntries(eintraege.slice(i, i + 100)));
    }
    return { ok: true, neu, aktualisiert, fehler };
  }

  async haken(sid, ils, schritt, setzen) {
    if (!(await this.ctx.storage.get('s:' + sid))) return { ok: false, grund: 'unbekannt' };
    const schl = 'p:' + sid;
    const p = (await this.ctx.storage.get(schl)) || {};
    if (setzen) {
      p[ils] = p[ils] || {};
      if (!p[ils][schritt]) p[ils][schritt] = { um: Date.now(), quelle: 'lehrkraft' };
    } else if (p[ils]) {
      delete p[ils][schritt];
      if (!Object.keys(p[ils]).length) delete p[ils];
    }
    await this.ctx.storage.put(schl, p);
    return { ok: true };
  }

  async tokensVon(sid) {
    const tokens = await this.ctx.storage.list({ prefix: 't:' });
    return [...tokens.entries()].filter(([, t]) => t.sid === sid).map(([k]) => k);
  }

  async abmeldenAlle(sid) {
    const weg = await this.tokensVon(sid);
    if (weg.length) await this.ctx.storage.delete(weg);
    return { ok: true, abgemeldet: weg.length };
  }

  async schuelerLoeschen(sid) {
    const weg = await this.tokensVon(sid);
    const ch = [...(await this.ctx.storage.list({ prefix: 'c:' })).keys(), ...(await this.ctx.storage.list({ prefix: 'lauf:' })).keys(),
      ...(await this.ctx.storage.list({ prefix: 'w:' })).keys(), ...(await this.ctx.storage.list({ prefix: 'live:' })).keys()]
      .filter((k) => k.endsWith(':' + sid));
    await this.ctx.storage.delete([...weg, ...ch, 's:' + sid, 'p:' + sid, 'wsperre:' + sid]);
    return { ok: true };
  }

  async auftragLoeschen(ils) {
    await this.statistikLoeschen(ils);
    const ch = [...(await this.ctx.storage.list({ prefix: `c:${ils}:` })).keys(), ...(await this.ctx.storage.list({ prefix: `lauf:${ils}:` })).keys(),
      ...(await this.ctx.storage.list({ prefix: `w:${ils}:` })).keys(), ...(await this.ctx.storage.list({ prefix: `live:${ils}:` })).keys()];
    for (let i = 0; i < ch.length; i += 100) await this.ctx.storage.delete(ch.slice(i, i + 100));
    const alle = await this.ctx.storage.list({ prefix: 'p:' });
    const schreiben = {};
    for (const [k, p] of alle) if (p[ils]) { delete p[ils]; schreiben[k] = p; }
    const eintraege = Object.entries(schreiben);
    for (let i = 0; i < eintraege.length; i += 100) {
      await this.ctx.storage.put(Object.fromEntries(eintraege.slice(i, i + 100)));
    }
    return { ok: true, betroffen: eintraege.length };
  }

  /* ----- ILS-Challenge ----- */
  async challengeStart(token, ils, quizId) {
    const s = await this.schuelerZuToken(token);
    if (!s) return { ok: false, grund: 'abgemeldet' };
    const p = (await this.ctx.storage.get('p:' + s.sid)) || {};
    if (quizId && !(p[ils] && p[ils][quizId])) return { ok: false, grund: 'voraussetzung' };
    const laufId = zufall(16, 'ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789');
    await this.ctx.storage.put(`lauf:${ils}:${s.sid}`, { laufId, start: Date.now() });
    return { ok: true, laufId };
  }

  async bestenliste(ils, klasse) {
    const [schueler, alle, wappen] = await Promise.all([this.alleSchueler(), this.ctx.storage.list({ prefix: `c:${ils}:` }),
      this.ctx.storage.list({ prefix: `w:${ils}:` })]);
    const namen = new Map(schueler.filter((x) => x.klasse === klasse).map((x) => [x.sid, x.name]));
    return [...alle].map(([k, c]) => ({ sid: k.split(':')[2], ...c }))
      .filter((c) => namen.has(c.sid))
      .sort((a, b) => b.punkte - a.punkte || a.sekunden - b.sekunden || a.um - b.um)
      .map((c) => ({ sid: c.sid, name: namen.get(c.sid), punkte: c.punkte, sekunden: c.sekunden,
        wappen: (wappen.get(`w:${ils}:${c.sid}`) || {}).bild || null }));
  }

  oeffentlich(liste) {
    return liste.slice(0, CH_TOP).map(({ name, punkte, sekunden, wappen }) => ({ name, punkte, sekunden, wappen }));
  }

  async challengeListe(token, ils) {
    const s = await this.schuelerZuToken(token);
    if (!s) return { ok: false, grund: 'abgemeldet' };
    const liste = await this.bestenliste(ils, s.klasse);
    const platz = liste.findIndex((c) => c.sid === s.sid) + 1;
    return {
      ok: true, klasse: s.klasse, von: liste.length, platz: platz || null,
      best: (await this.ctx.storage.get(`c:${ils}:${s.sid}`)) || null,
      meinWappen: ((await this.ctx.storage.get(`w:${ils}:${s.sid}`)) || {}).bild || null,
      malenGesperrt: !!(await this.ctx.storage.get('wsperre:' + s.sid)),
      liste: this.oeffentlich(liste)
    };
  }

  async challengeEnde(token, ils, laufId, aufgabenPunkte, anzahl, minSekJeAufgabe) {
    const s = await this.schuelerZuToken(token);
    if (!s) return { ok: false, grund: 'abgemeldet' };
    const laufSchl = `lauf:${ils}:${s.sid}`;
    const lauf = await this.ctx.storage.get(laufSchl);
    if (!lauf || lauf.laufId !== laufId) return { ok: false, grund: 'lauf-unbekannt' };
    const sekunden = Math.round((Date.now() - lauf.start) / 1000);
    if (sekunden < anzahl * minSekJeAufgabe) return { ok: false, grund: 'zu-schnell' };
    const anteil = aufgabenPunkte / (anzahl * CH_PUNKTE_JE_AUFGABE);
    const bonus = Math.round(CH_BONUS_MAX * Math.max(0, 1 - sekunden / CH_BONUS_SEK) * anteil);
    const punkte = aufgabenPunkte + bonus;
    const schl = `c:${ils}:${s.sid}`;
    const alt = await this.ctx.storage.get(schl);
    const neuerRekord = !alt || punkte > alt.punkte || (punkte === alt.punkte && sekunden < alt.sekunden);
    const best = neuerRekord ? { punkte, aufgabenPunkte, sekunden, um: Date.now(), spiele: (alt ? alt.spiele || 1 : 0) + 1 }
      : { ...alt, spiele: (alt.spiele || 1) + 1 };
    await this.ctx.storage.put(schl, best);
    await this.ctx.storage.delete(laufSchl);
    const liste = await this.bestenliste(ils, s.klasse);
    return {
      ok: true, punkte, bonus, aufgabenPunkte, sekunden, neuerRekord, best,
      platz: liste.findIndex((c) => c.sid === s.sid) + 1, von: liste.length,
      meinWappen: ((await this.ctx.storage.get(`w:${ils}:${s.sid}`)) || {}).bild || null,
      malenGesperrt: !!(await this.ctx.storage.get('wsperre:' + s.sid)),
      liste: this.oeffentlich(liste)
    };
  }

  /* ----- Siegerwappen ----- */
  async wappenSpeichern(token, ils, bild) {
    const s = await this.schuelerZuToken(token);
    if (!s) return { ok: false, grund: 'abgemeldet' };
    if (await this.ctx.storage.get('wsperre:' + s.sid)) return { ok: false, grund: 'wappen-gesperrt' };
    if (!(await this.ctx.storage.get(`c:${ils}:${s.sid}`))) return { ok: false, grund: 'voraussetzung' };
    await this.ctx.storage.put(`w:${ils}:${s.sid}`, { bild, um: Date.now(), gesehen: false });
    return { ok: true };
  }

  async wappenGalerie(ils) {
    const [schueler, wappen, sperren] = await Promise.all([this.alleSchueler(), this.ctx.storage.list({ prefix: `w:${ils}:` }),
      this.ctx.storage.list({ prefix: 'wsperre:' })]);
    const wer = new Map(schueler.map((x) => [x.sid, x]));
    return {
      ok: true,
      wappen: [...wappen].map(([k, w]) => ({ sid: k.split(':')[2], ...w }))
        .filter((w) => wer.has(w.sid))
        .map((w) => ({ sid: w.sid, name: wer.get(w.sid).name, klasse: wer.get(w.sid).klasse, bild: w.bild, um: w.um, gesehen: !!w.gesehen }))
        .sort((a, b) => Number(a.gesehen) - Number(b.gesehen) || b.um - a.um),
      gesperrt: [...sperren.keys()].map((k) => k.slice('wsperre:'.length)).filter((x) => wer.has(x))
    };
  }

  async wappenLoeschen(sid, ils) {
    await this.ctx.storage.delete(`w:${ils}:${sid}`);
    return { ok: true };
  }

  async wappenSperre(sid, gesperrt) {
    if (!(await this.ctx.storage.get('s:' + sid))) return { ok: false, grund: 'unbekannt' };
    if (gesperrt) {
      const eigene = [...(await this.ctx.storage.list({ prefix: 'w:' })).keys()].filter((k) => k.endsWith(':' + sid));
      await this.ctx.storage.delete([...eigene]);
      await this.ctx.storage.put('wsperre:' + sid, true);
    } else {
      await this.ctx.storage.delete('wsperre:' + sid);
    }
    return { ok: true };
  }

  async wappenGesehen(ils, sids) {
    const schreiben = {};
    for (const sid of sids) {
      const w = await this.ctx.storage.get(`w:${ils}:${sid}`);
      if (w && !w.gesehen) schreiben[`w:${ils}:${sid}`] = { ...w, gesehen: true };
    }
    if (Object.keys(schreiben).length) await this.ctx.storage.put(schreiben);
    return { ok: true, markiert: Object.keys(schreiben).length };
  }

  async allesLoeschen() {
    await this.ctx.storage.deleteAll();
    this._schluessel = null;
    return { ok: true };
  }
}
