/* Lehrkraft-Übersicht: Wer hat welche Übung eines ILS-Auftrags erledigt?
   Braucht vorher: ils.js (ILS.el), ils-server.js, auftraege.js.
   Das Passwort (Secret LEHRKRAFT_PASSWORT beim Cloudflare-Worker) bleibt nur für diese
   Browser-Sitzung gespeichert (sessionStorage) und wird bei jeder Anfrage mitgeschickt. */
(() => {
  'use strict';
  const el = ILS.el;
  const SERVER = String(window.ILS_SERVER || '').replace(/\/+$/, '');
  const AUFTRAEGE = window.ILS_AUFTRAEGE || [];
  const app = document.getElementById('app');
  const WURZEL = new URL('..', document.currentScript.src).href;   // Website-Wurzel (für die Aufgaben-Seiten)

  const sitzung = {
    get: (k) => { try { return sessionStorage.getItem(k); } catch (e) { return null; } },
    set: (k, v) => { try { if (v == null) sessionStorage.removeItem(k); else sessionStorage.setItem(k, v); } catch (e) { /* egal */ } }
  };
  const merken = {
    get: (k) => { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set: (k, v) => { try { localStorage.setItem(k, v); } catch (e) { /* egal */ } }
  };

  let passwort = sitzung.get('ils-lk-pw') || '';
  let stand = null;
  const wahl = {
    ils: AUFTRAEGE.some((a) => a.id === merken.get('ils-lk-ils')) ? merken.get('ils-lk-ils') : (AUFTRAEGE[AUFTRAEGE.length - 1] || {}).id,
    klasse: merken.get('ils-lk-klasse') || ''
  };

  const datum = (ms) => new Date(ms).toLocaleDateString('de-DE', { day: '2-digit', month: '2-digit', year: 'numeric' });
  const zeit = (ms) => new Date(ms).toLocaleString('de-DE', { day: '2-digit', month: '2-digit', year: 'numeric', hour: '2-digit', minute: '2-digit' });
  const kurzDatum = (ms) => new Date(ms).toLocaleDateString('de-DE', { day: '2-digit', month: '2-digit' });
  const auftrag = () => AUFTRAEGE.find((a) => a.id === wahl.ils) || null;
  const vergleich = (a, b) => a.klasse.localeCompare(b.klasse, 'de') || a.name.localeCompare(b.name, 'de');

  async function api(weg, daten) {
    const kopf = { 'X-Passwort': encodeURIComponent(passwort) };
    if (daten) kopf['Content-Type'] = 'application/json';
    const r = await fetch(SERVER + weg, {
      method: daten ? 'POST' : 'GET', headers: kopf, body: daten ? JSON.stringify(daten) : undefined,
      mode: 'cors', credentials: 'omit', cache: 'no-store', referrerPolicy: 'no-referrer'
    });
    let d = {};
    try { d = await r.json(); } catch (e) { /* leer */ }
    return { status: r.status, d };
  }

  /* ---------- Auswertung je Person ---------- */
  function auswerten(s, a) {
    const p = (s.fortschritt || {})[a.id] || {};
    const erledigt = a.schritte.filter((x) => p[x.id]).length;
    const fertig = erledigt === a.schritte.length;
    let status = 'offen';
    if (fertig) status = 'fertig';
    else if (erledigt) status = 'arbeitet';
    else if (!s.ersteAnmeldung) status = 'nie';
    return { p, erledigt, fertig, status };
  }

  /* ---------- Anmeldung der Lehrkraft ---------- */
  function anmeldung(hinweis) {
    app.innerHTML = '';
    if (!SERVER) {
      app.append(el('div', { class: 'card' }, 'In assets/ils-server.js ist keine Server-Adresse eingetragen.'));
      return;
    }
    const pw = el('input', { type: 'password', id: 'lk-pw', autocomplete: 'current-password' });
    const fb = el('div', { class: 'fb' + (hinweis ? ' show bad' : '') }, hinweis || '');
    const knopf = el('button', { type: 'submit', class: 'btn block' }, 'Anmelden');
    const form = el('form', { class: 'card lk-login' },
      el('div', { class: 'q-text' }, 'Lehrkraft-Übersicht'),
      el('p', { class: 'small' }, 'Hier sehen Sie, welche SuS welche Übungen der ILS-Aufträge erledigt haben.'),
      el('div', { class: 'field' }, el('label', { for: 'lk-pw' }, 'Passwort'), pw),
      knopf, fb);
    form.addEventListener('submit', (ev) => {
      ev.preventDefault();
      passwort = pw.value;
      laden(true);
    });
    app.append(form);
    pw.focus();
  }

  async function laden(ersteAnmeldung) {
    let r;
    try { r = await api('/api/lehrkraft/stand'); } catch (e) {
      if (stand) { statusZeile('⚠️ Server gerade nicht erreichbar – angezeigt wird der letzte Stand.'); return; }
      anmeldung('Server nicht erreichbar. Prüfen Sie die Internetverbindung.');
      return;
    }
    if (r.status === 200) {
      stand = r.d;
      sitzung.set('ils-lk-pw', passwort);
      if (ersteAnmeldung || !document.getElementById('lk-haupt')) aufbauen();
      zeichnen();
      return;
    }
    if (r.status === 503 && r.d.grund === 'passwort-fehlt') {
      app.innerHTML = '';
      app.append(el('div', { class: 'card gesperrt' },
        el('div', { class: 'q-text' }, 'Noch kein Passwort eingerichtet'),
        el('p', {}, 'Bitte im Cloudflare-Dashboard beim Worker „ils-pflege“ unter Settings → Variables and Secrets ein Secret mit dem Namen LEHRKRAFT_PASSWORT anlegen (siehe README).')));
      return;
    }
    sitzung.set('ils-lk-pw', null);
    stand = null;
    if (r.status === 429) anmeldung(`Zu viele falsche Passwörter. Bitte warten Sie ${r.d.minuten || 15} Minuten.`);
    else if (r.status === 401) anmeldung(ersteAnmeldung ? 'Das Passwort ist falsch.' : null);
    else anmeldung('Unerwartete Antwort vom Server (' + r.status + ').');
  }

  /* ---------- Hauptansicht ---------- */
  let teile = {};
  function aufbauen() {
    app.innerHTML = '';
    const ilsWahl = el('select', { id: 'lk-ils', 'aria-label': 'ILS-Auftrag' }, AUFTRAEGE.map((a) => el('option', { value: a.id }, a.titel)));
    ilsWahl.value = wahl.ils || '';
    ilsWahl.addEventListener('change', () => {
      wahl.ils = ilsWahl.value; merken.set('ils-lk-ils', wahl.ils); zeichnen();
      if (!teile.statistikBox.classList.contains('hidden')) fehlerStatistik(false);
    });
    const klassenWahl = el('select', { id: 'lk-klasse', 'aria-label': 'Klasse' });
    klassenWahl.addEventListener('change', () => { wahl.klasse = klassenWahl.value; merken.set('ils-lk-klasse', wahl.klasse); zeichnen(); });

    const fehltBox = el('div', { class: 'card hidden', id: 'lk-fehlt' });
    const wappenBox = el('div', { class: 'card hidden', id: 'lk-wappen' });
    const statistikBox = el('div', { class: 'card hidden', id: 'lk-statistik' });
    teile = {
      ilsWahl, klassenWahl, fehltBox, wappenBox, statistikBox,
      wappenKnopf: el('button', { type: 'button', class: 'btn secondary', id: 'lk-wappen-knopf', onclick: wappenGalerie }, '🛡️ Siegerwappen'),
      status: el('p', { class: 'small', id: 'lk-status', 'aria-live': 'polite' }),
      zusammenfassung: el('div', { id: 'lk-zusammenfassung' }),
      tabelle: el('div', { class: 'lk-tabelle', id: 'lk-tabelle' }),
      personWahl: el('select', { id: 'lk-person', 'aria-label': 'Person' }),
      auftragWahl: el('select', { id: 'lk-auftrag-loeschen', 'aria-label': 'ILS-Auftrag' }, AUFTRAEGE.map((a) => el('option', { value: a.id }, a.titel)))
    };

    const leiste = el('div', { class: 'lk-leiste' },
      el('div', { class: 'field' }, el('label', { for: 'lk-ils' }, 'ILS-Auftrag'), ilsWahl),
      el('div', { class: 'field' }, el('label', { for: 'lk-klasse' }, 'Klasse'), klassenWahl),
      el('div', { class: 'lk-knoepfe' },
        el('button', { type: 'button', class: 'btn secondary', onclick: () => laden(false) }, '↻ Aktualisieren'),
        el('button', { type: 'button', class: 'btn secondary', id: 'lk-wer-fehlt', onclick: werFehlt }, 'Wer fehlt noch?'),
        el('button', { type: 'button', class: 'btn secondary', id: 'lk-csv', onclick: csv }, 'Excel-Datei (CSV)'),
        el('button', { type: 'button', class: 'btn secondary', id: 'lk-statistik-knopf', onclick: () => fehlerStatistik(true) }, '📊 Schwierige Aufgaben'),
        el('button', { type: 'button', class: 'btn secondary', id: 'lk-rennen', onclick: rennen }, '🏁 Live-Rennen'),
        el('button', { type: 'button', class: 'btn secondary', id: 'lk-siegerehrung', onclick: siegerehrung }, '🏆 Siegerehrung'),
        teile.wappenKnopf,
        el('button', { type: 'button', class: 'btn secondary', id: 'lk-galerie', onclick: galeriegang }, '🖼️ Galeriegang')));

    app.append(el('div', { id: 'lk-haupt' },
      leiste, teile.status, fehltBox, statistikBox, wappenBox, teile.zusammenfassung, teile.tabelle,
      el('p', { class: 'small' }, 'Tipp: Ein Klick auf ein Feld der Tabelle trägt eine Übung von Hand ein oder entfernt den Haken – z. B. wenn jemand die Übung analog vorgezeigt hat. ' +
        '⚠2 = zwei Neustarts wegen zu vieler Fehler. ⏳4 = vier Tempo-Warnungen (unmöglich schnell oder schnell und falsch – Hinweis auf Raten). 📊 Schwierige Aufgaben zeigt anonym, bei welchen Aufgaben die meisten Fehler entstehen. ✍5/8 = Examens-Training: selbst abgehakte Punkte. Details: Maus auf das Feld halten.'),
      verwaltung()));
  }

  function statusZeile(text) { if (teile.status) teile.status.textContent = text; }

  function zeichnen() {
    if (!stand || !teile.tabelle) return;
    const a = auftrag();
    const alle = stand.schueler.slice().sort(vergleich);
    const klassen = [...new Set(alle.map((s) => s.klasse))].sort();
    if (wahl.klasse && !klassen.includes(wahl.klasse)) wahl.klasse = '';

    // Klassenauswahl
    const kw = teile.klassenWahl;
    kw.innerHTML = '';
    kw.append(el('option', { value: '' }, 'Alle Klassen'), ...klassen.map((k) => el('option', { value: k }, k)));
    kw.value = wahl.klasse;

    // Personenauswahl (Verwaltung) – Auswahl behalten
    const alt = teile.personWahl.value;
    teile.personWahl.innerHTML = '';
    teile.personWahl.append(el('option', { value: '' }, '– Person wählen –'), ...alle.map((s) => el('option', { value: s.sid }, `${s.klasse} – ${s.name}`)));
    teile.personWahl.value = alle.some((s) => s.sid === alt) ? alt : '';

    statusZeile(`Stand: ${zeit(stand.jetzt || Date.now())} · aktualisiert sich alle 30 Sekunden`);
    teile.zusammenfassung.innerHTML = '';
    teile.tabelle.innerHTML = '';
    if (!alle.length) {
      teile.tabelle.append(el('div', { class: 'card gesperrt' }, 'Noch keine Klassenliste eingetragen. Öffnen Sie unten „Verwaltung“ → „Klassenliste einfügen“.'));
      return;
    }
    if (!a) { teile.tabelle.append(el('div', { class: 'card' }, 'Kein ILS-Auftrag ausgewählt.')); return; }

    const liste = alle.filter((s) => !wahl.klasse || s.klasse === wahl.klasse);

    // Knopf „Siegerwappen“ mit Zahl der noch nicht angesehenen Wappen
    const neueWappen = liste.filter((s) => s.wappen && s.wappen[a.id] && !s.wappen[a.id].gesehen).length;
    teile.wappenKnopf.textContent = neueWappen ? `🛡️ Siegerwappen (${neueWappen} neu)` : '🛡️ Siegerwappen';
    teile.wappenKnopf.classList.toggle('neu', neueWappen > 0);
    teile.wappenKnopf.classList.toggle('hidden', !a.challenge);

    // Zusammenfassung je Klasse
    for (const k of klassen.filter((x) => !wahl.klasse || x === wahl.klasse)) {
      const ks = liste.filter((s) => s.klasse === k).map((s) => auswerten(s, a));
      const n = (st) => ks.filter((x) => x.status === st).length;
      teile.zusammenfassung.append(el('div', { class: 'lk-zahlen' },
        el('strong', {}, k + ': '),
        el('span', { class: 'z fertig' }, `${n('fertig')} von ${ks.length} abgeschlossen`), ' · ',
        el('span', { class: 'z arbeitet' }, `${n('arbeitet')} in Arbeit`), ' · ',
        el('span', { class: 'z offen' }, `${n('offen') + n('nie')} noch nicht angefangen`),
        n('nie') ? el('span', { class: 'small' }, ` (davon ${n('nie')} noch nie angemeldet)`) : null));
    }

    // Tabelle
    const mitKlasse = !wahl.klasse;
    const kopf = el('tr', {},
      el('th', { scope: 'col' }, 'Name'),
      mitKlasse ? el('th', { scope: 'col' }, 'Klasse') : null,
      a.schritte.map((x) => el('th', { scope: 'col', title: x.titel }, x.kurz || x.titel)),
      el('th', { scope: 'col' }, 'Stand'),
      a.challenge ? el('th', { scope: 'col', title: 'bestes Ergebnis in der ILS-Challenge' }, '🏁 Challenge') : null);
    const zeilen = liste.map((s) => {
      const w = auswerten(s, a);
      const zellen = a.schritte.map((x) => {
        const e = w.p[x.id];
        let inhalt = '–', titel = `${x.titel}: noch nicht erledigt – klicken, um von Hand einzutragen`;
        if (e) {
          inhalt = e.quelle === 'lehrkraft' ? '✓ Hand' : `✓ ${kurzDatum(e.um)}` + (x.abschluss && e.max ? ` · ${e.punkte}/${e.max}` : '');
          titel = `${x.titel}: erledigt am ${zeit(e.um)}${e.quelle === 'lehrkraft' ? ' (von Hand eingetragen)' : ''}` +
            (e.max ? ` – ${e.punkte} von ${e.max} Aufgaben ohne Fehler` : '') +
            (e.neustarts ? ` – ${e.neustarts} Neustart(s) wegen zu vieler Fehler` : '') +
            (e.zuSchnell ? ` – ${e.zuSchnell} Warnung(en) „zu schnell“` : '') +
            (e.selbstMax ? ` – Examens-Training selbst bewertet: ${e.selbst}/${e.selbstMax}` : '') +
            ' – klicken, um den Haken zu entfernen';
        }
        return el('td', { class: 'zelle' + (e ? ' ja' : '') + (e && e.neustarts >= 2 ? ' warn' : '') },
          el('button', { type: 'button', title: titel, onclick: () => haken(s, a, x, !e) }, inhalt,
            e && e.neustarts ? el('span', { class: 'neustarts' }, ` ⚠${e.neustarts}`) : null,
            e && e.zuSchnell ? el('span', { class: 'neustarts' }, ` ⏳${e.zuSchnell}`) : null,
            e && e.selbstMax ? el('span', { class: 'selbst' }, ` ✍${e.selbst}/${e.selbstMax}`) : null));
      });
      const statusText = { fertig: '✓ abgeschlossen', arbeitet: `${w.erledigt} von ${a.schritte.length}`, offen: `0 von ${a.schritte.length}`, nie: 'nie angemeldet' }[w.status];
      return el('tr', { class: 'st-' + w.status },
        el('th', { scope: 'row' }, s.name),
        mitKlasse ? el('td', {}, s.klasse) : null,
        zellen,
        el('td', { class: 'stand' }, statusText),
        a.challenge ? el('td', { class: 'challenge-zelle' }, ((s.challenge || {})[a.id] ? `${s.challenge[a.id].punkte} P.` : '–'),
          s.wappen && s.wappen[a.id] ? el('span', { class: 'wappen-hinweis' + (s.wappen[a.id].gesehen ? '' : ' neu'),
            title: s.wappen[a.id].gesehen ? 'Siegerwappen vorhanden (angesehen)' : 'neues Siegerwappen – noch nicht angesehen' }, s.wappen[a.id].gesehen ? ' 🛡️' : ' 🛡️ neu') : null,
          s.malenGesperrt ? el('span', { class: 'wappen-hinweis', title: 'vom Malen eines Siegerwappens ausgeschlossen' }, ' 🚫') : null) : null);
    });
    teile.tabelle.append(el('table', { class: 'lk' }, el('thead', {}, kopf), el('tbody', {}, zeilen)));
  }

  async function haken(s, a, x, setzen) {
    const frage = setzen
      ? `„${x.titel}“ für ${s.name} von Hand als erledigt eintragen?`
      : `Haken bei „${x.titel}“ für ${s.name} entfernen?`;
    if (!window.confirm(frage)) return;
    const r = await api('/api/lehrkraft/haken', { sid: s.sid, ils: a.id, schritt: x.id, setzen }).catch(() => null);
    if (!r || r.status !== 200) window.alert('Das hat nicht geklappt. Bitte erneut versuchen.');
    laden(false);
  }

  /* ---------- Wer fehlt noch? ---------- */
  function fehltText() {
    const a = auftrag();
    if (!a || !stand) return '';
    const liste = stand.schueler.filter((s) => !wahl.klasse || s.klasse === wahl.klasse).sort(vergleich);
    const klassen = [...new Set(liste.map((s) => s.klasse))];
    const bloecke = klassen.map((k) => {
      const offen = liste.filter((s) => s.klasse === k && !auswerten(s, a).fertig).map((s) => s.name);
      return offen.length ? `${k}:\n${offen.join('\n')}` : `${k}: alle abgeschlossen ✓`;
    });
    return `ILS „${a.titel}“ – noch nicht abgeschlossen\n\n${bloecke.join('\n\n')}`;
  }

  function werFehlt() {
    const box = teile.fehltBox;
    const text = fehltText();
    const feld = el('textarea', { rows: String(Math.min(18, text.split('\n').length + 1)), id: 'lk-fehlt-text' });
    feld.value = text;
    const hinweis = el('span', { class: 'small' });
    box.innerHTML = '';
    box.append(
      el('div', { class: 'q-text' }, 'Wer fehlt noch? (z. B. für die PPT)'), feld,
      el('div', { class: 'lk-knoepfe' },
        el('button', { type: 'button', class: 'btn', onclick: () => {
          const fertig = () => { hinweis.textContent = ' ✓ Kopiert'; };
          if (navigator.clipboard) navigator.clipboard.writeText(feld.value).then(fertig, () => { feld.select(); document.execCommand('copy'); fertig(); });
          else { feld.select(); document.execCommand('copy'); fertig(); }
        } }, 'Kopieren'),
        el('button', { type: 'button', class: 'btn secondary', onclick: () => box.classList.add('hidden') }, 'Schließen'),
        hinweis));
    box.classList.remove('hidden');
    box.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  }

  /* ---------- Siegerehrung (ILS-Challenge) am Beamer ---------- */
  function rangliste(a, klasse) {
    return stand.schueler.filter((s) => s.klasse === klasse && s.challenge && s.challenge[a.id])
      .map((s) => ({ sid: s.sid, name: s.name, ...s.challenge[a.id] }))
      .sort((x, y) => y.punkte - x.punkte || x.sekunden - y.sekunden || x.um - y.um)
      .slice(0, 12);
  }

  function siegerehrung() {
    const a = auftrag();
    if (!a || !stand) return;
    const klassen = [...new Set(stand.schueler.map((s) => s.klasse))].sort();
    // Nur Siegerwappen, die die Lehrkraft angesehen hat, erscheinen am Beamer
    let bilder = new Map();
    const bilderLaden = api('/api/lehrkraft/wappen?ils=' + encodeURIComponent(a.id))
      .then((r) => { if (r.status === 200) bilder = new Map(r.d.wappen.filter((w) => w.gesehen).map((w) => [w.sid, w.bild])); })
      .catch(() => {});
    const wappen = (e, cls) => (e && bilder.get(e.sid) ? el('img', { class: cls, src: bilder.get(e.sid), alt: `Siegerwappen von ${e.name}` }) : null);
    const ov = el('div', { class: 'se-overlay', id: 'se-overlay', tabindex: '-1' });
    const schliessen = () => { document.removeEventListener('keydown', taste); if (document.fullscreenElement) document.exitFullscreen().catch(() => {}); ov.remove(); };
    let abspielen = () => {};
    function taste(ev) {
      if (ev.key === 'Escape') schliessen();
      else if (ev.key === 'f' || ev.key === 'F') { if (!document.fullscreenElement) ov.requestFullscreen && ov.requestFullscreen().catch(() => {}); else document.exitFullscreen().catch(() => {}); }
      else if (ev.key === 'r' || ev.key === 'R' || ev.key === ' ') { ev.preventDefault(); abspielen(); }
    }
    document.addEventListener('keydown', taste);
    document.body.append(ov);

    function klasseWaehlen() {
      ov.innerHTML = '';
      ov.append(el('div', { class: 'se-wahl' }, el('h2', {}, '🏆 Siegerehrung – welche Klasse?'),
        el('div', { class: 'se-klassen' }, klassen.map((k) => el('button', { type: 'button', class: 'btn', onclick: () => zeigen(k) }, k))),
        el('button', { type: 'button', class: 'btn secondary', onclick: schliessen }, 'Schließen')));
    }

    async function zeigen(klasse) {
      await bilderLaden;
      const liste = rangliste(a, klasse);
      ov.innerHTML = '';
      const kopf = el('div', { class: 'se-kopf' }, el('div', { class: 'se-titel' }, '🏆 Siegerehrung'), el('div', { class: 'se-unter' }, `ILS-Challenge „${a.titel}“ · ${klasse}`));
      const buehne = el('div', { class: 'se-treppchen' });
      const rest = el('ol', { class: 'se-rest', start: '4' });
      const knoepfe = el('div', { class: 'se-knoepfe' },
        el('button', { type: 'button', class: 'btn secondary', onclick: () => abspielen() }, '↻ Nochmal (R)'),
        el('button', { type: 'button', class: 'btn secondary', onclick: () => taste({ key: 'f' }) }, '⛶ Vollbild (F)'),
        klassen.length > 1 ? el('button', { type: 'button', class: 'btn secondary', onclick: klasseWaehlen }, 'Klasse wechseln') : null,
        el('button', { type: 'button', class: 'btn secondary', onclick: schliessen }, 'Schließen (Esc)'));
      ov.append(kopf, buehne, rest, knoepfe);
      if (!liste.length) { buehne.append(el('p', { class: 'se-leer' }, 'Noch keine Ergebnisse in dieser Klasse.')); abspielen = () => {}; return; }
      const stufe = (platz) => {
        const e = liste[platz - 1];
        return el('div', { class: `se-stufe se-p${platz}` + (e ? '' : ' leer') },
          wappen(e, 'se-wappen'),
          el('div', { class: 'se-name' }, e ? ['🥇', '🥈', '🥉'][platz - 1] + ' ' + e.name : ''),
          el('div', { class: 'se-punkte' }, e ? `${e.punkte} Punkte` : ''),
          el('div', { class: 'se-block' }, String(platz)));
      };
      const stufen = { 2: stufe(2), 1: stufe(1), 3: stufe(3) };
      buehne.append(stufen[2], stufen[1], stufen[3]);
      const zeilen = liste.slice(3).map((e) => el('li', {}, wappen(e, 'se-wappen-klein'), el('span', {}, e.name), el('strong', {}, `${e.punkte} P.`)));
      rest.append(...zeilen);
      let timer = [];
      abspielen = () => {
        timer.forEach(clearTimeout); timer = [];
        [stufen[1], stufen[2], stufen[3], ...zeilen].forEach((x) => x.classList.remove('zeigen'));
        let t = 300;
        [...zeilen].reverse().forEach((z) => { timer.push(setTimeout(() => z.classList.add('zeigen'), t)); t += 250; });
        timer.push(setTimeout(() => stufen[3].classList.add('zeigen'), t + 300));
        timer.push(setTimeout(() => stufen[2].classList.add('zeigen'), t + 900));
        timer.push(setTimeout(() => { stufen[1].classList.add('zeigen'); konfetti(ov); }, t + 2700));
      };
      abspielen();
    }

    if (wahl.klasse) zeigen(wahl.klasse); else if (klassen.length === 1) zeigen(klassen[0]); else klasseWaehlen();
  }

  function konfetti(ziel) {
    const farben = ['#b4572a', '#1d7a46', '#1f3a5f', '#e8b923', '#c0392b', '#7a5bb5'];
    for (let i = 0; i < 140; i++) {
      const k = el('i', { class: 'se-konfetti', style: `left:${Math.random() * 100}%;background:${farben[i % farben.length]};` +
        `animation-delay:${Math.random() * 0.8}s;animation-duration:${2.5 + Math.random() * 2}s;transform:rotate(${Math.random() * 360}deg)` });
      ziel.append(k);
      setTimeout(() => k.remove(), 5500);
    }
  }

  /* ---------- Galeriegang: die Siegerwappen einer Klasse feierlich am Beamer ----------
     Vorhang auf, dann „läuft“ man an der Galeriewand entlang: Ein Kunstwerk nach dem anderen im Scheinwerferlicht,
     gerahmt, mit Namensschild; am Ende alle Werke im Saal. Gezeigt werden – wie bei der Siegerehrung – nur Wappen,
     die die Lehrkraft als angesehen markiert hat, aus allen ILS-Aufträgen der Klasse.
     „Neu“ = noch nie in einem Galeriegang dieser Klasse gezeigt (gemerkt nur in diesem Browser; neu gemalt = neu).
     Tasten: ← → blättern, Leertaste Pause, T Tempo, G Gesamtansicht, R von vorn, F Vollbild, Esc schließen. */
  const GALERIE_TEMPO = [['langsam', 9000], ['normal', 6500], ['schnell', 4000]];
  const RAHMEN = ['gold', 'nuss', 'silber'];
  const galerieMonat = (ms) => new Date(ms).toLocaleDateString('de-DE', { month: 'long', year: 'numeric' });
  const galerieAuftrag = (a) => 'ILS ' + a.titel.split(':')[0].split(' und ')[0];
  const mischen = (x) => { const a = x.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

  function galeriegang() {
    if (!stand) return;
    const klassen = [...new Set(stand.schueler.map((s) => s.klasse))].sort();
    const laden = Promise.all(AUFTRAEGE.filter((x) => x.challenge).map((a) => api('/api/lehrkraft/wappen?ils=' + encodeURIComponent(a.id))
      .then((r) => (r.status === 200 ? r.d.wappen.map((w) => ({ ...w, auftrag: a })) : []))
      .catch(() => []))).then((l) => l.flat());

    const ov = el('div', { class: 'se-overlay ga-overlay', id: 'ga-overlay', tabindex: '-1' });
    const vorhang = el('div', { class: 'ga-vorhang' }, el('div', { class: 'ga-vh links' }), el('div', { class: 'ga-vh rechts' }), el('div', { class: 'ga-volant' }));
    const karte = el('div', { class: 'ga-karte' });
    const kopf = el('div', { class: 'ga-kopf' });
    const gang = el('div', { class: 'ga-gang', 'aria-live': 'polite' });
    const zaehler = el('div', { class: 'ga-zaehler' });
    const knoepfe = el('div', { class: 'se-knoepfe ga-knoepfe' });
    ov.append(el('div', { class: 'ga-lampe' }), el('div', { class: 'ga-licht' }), el('div', { class: 'ga-boden' }), kopf, gang, zaehler, vorhang, karte, knoepfe);

    let klasse = null, werke = [], figuren = [], pos = 0, pause = false, tempo = 1, timer = null, phase = 'wahl';
    // Welche Werke wurden in dieser Klasse schon gezeigt? null = noch nie ein Galeriegang
    const merkSchl = () => 'ils-lk-galerie:' + klasse;
    const kennung = (w) => `${w.auftrag.id}:${w.sid}:${w.um}`;
    let gezeigt = null;
    function gezeigtLaden() {
      try { const x = JSON.parse(merken.get(merkSchl())); return Array.isArray(x) ? new Set(x) : null; } catch (e) { return null; }
    }
    function alsGezeigt(liste) {
      gezeigt = gezeigt || new Set();
      liste.forEach((w) => gezeigt.add(kennung(w)));
      try { merken.set(merkSchl(), JSON.stringify([...gezeigt].slice(-2000))); } catch (e) { /* egal */ }
    }

    // Knöpfe blenden sich aus, wenn die Maus ruht (am Beamer stört nichts)
    let ruhe = null;
    const wach = () => { ov.classList.remove('still'); clearTimeout(ruhe); ruhe = setTimeout(() => ov.classList.add('still'), 3000); };
    ov.addEventListener('mousemove', wach);

    const schliessen = () => {
      clearTimeout(timer); clearTimeout(ruhe);
      document.removeEventListener('keydown', taste);
      if (document.fullscreenElement) document.exitFullscreen().catch(() => {});
      ov.remove();
    };
    const vollbild = () => { if (!document.fullscreenElement) ov.requestFullscreen && ov.requestFullscreen().catch(() => {}); else document.exitFullscreen().catch(() => {}); };
    function taste(ev) {
      if (ev.key === 'Escape') { schliessen(); return; }
      if (ev.key === 'f' || ev.key === 'F') { vollbild(); return; }
      if (phase === 'gang') {
        if (ev.key === 'ArrowRight') { ev.preventDefault(); gehe(pos + 1); } else if (ev.key === 'ArrowLeft') { ev.preventDefault(); gehe(pos - 1); } else if (ev.key === ' ') { ev.preventDefault(); pauseUmschalten(); } else if (ev.key === 't' || ev.key === 'T') tempoUmschalten();
      }
      if ((phase === 'gang' || phase === 'saal') && (ev.key === 'g' || ev.key === 'G')) saal();
      if ((phase === 'gang' || phase === 'saal') && (ev.key === 'r' || ev.key === 'R')) rundgang(werke);
    }
    document.addEventListener('keydown', taste);
    document.body.append(ov);
    ov.focus();
    wach();

    const knopf = (text, aktion, id) => el('button', { type: 'button', class: 'btn secondary', id: id || null, onclick: aktion }, text);
    function knoepfeSetzen(...liste) { knoepfe.innerHTML = ''; knoepfe.append(...liste.filter(Boolean)); }

    function werk(w, i) {
      return el('figure', { class: `ga-werk rahmen-${RAHMEN[i % RAHMEN.length]}` + (w.neu ? ' neu' : '') },
        el('div', { class: 'ga-rahmen' }, el('div', { class: 'ga-passepartout' }, el('img', { src: w.bild, alt: `Siegerwappen von ${w.name}` }))),
        w.neu ? el('div', { class: 'ga-neu' }, '✨ Neu') : null,
        el('figcaption', { class: 'ga-schild' }, el('strong', {}, w.name), el('span', {}, `${galerieAuftrag(w.auftrag)} · ${galerieMonat(w.um)}`)));
    }

    function kopfSetzen(unter) {
      kopf.innerHTML = '';
      kopf.append(el('div', { class: 'ga-titel' }, '✦ Galerie der Siegerwappen ✦'), el('div', { class: 'ga-unter' }, unter));
    }

    function vorhangZu(inhalt) {
      clearTimeout(timer);
      phase = 'karte';
      ov.classList.remove('offen', 'saal-an');
      gang.innerHTML = ''; zaehler.textContent = ''; kopf.innerHTML = '';
      karte.innerHTML = '';
      karte.append(...inhalt.filter(Boolean));
      karte.classList.remove('weg');
    }

    function klasseWaehlen() {
      vorhangZu([
        el('div', { class: 'ga-k-titel' }, 'Galeriegang'),
        el('div', { class: 'ga-k-unter' }, 'Welche Klasse besucht heute die Galerie?'),
        el('div', { class: 'ga-k-knoepfe' }, klassen.map((k) => el('button', { type: 'button', class: 'ga-gold-knopf', onclick: () => einlass(k) }, k)))]);
      phase = 'wahl';
      knoepfeSetzen(knopf('⛶ Vollbild (F)', vollbild), knopf('Schließen (Esc)', schliessen));
    }

    async function einlass(k) {
      klasse = k;
      vorhangZu([el('div', { class: 'ga-k-titel' }, 'Galeriegang'), el('div', { class: 'ga-k-unter' }, 'Die Kunstwerke werden aufgehängt …')]);
      const alle = await laden;
      const meine = alle.filter((w) => w.klasse === k);
      const frei = meine.filter((w) => w.gesehen);
      const wartet = meine.length - frei.length;
      gezeigt = gezeigtLaden();
      frei.forEach((w) => { w.neu = gezeigt !== null && !gezeigt.has(kennung(w)); });
      const neue = frei.filter((w) => w.neu).sort((x, y) => x.um - y.um);
      const alleWerke = [...neue, ...mischen(frei.filter((w) => !w.neu))];
      const dauerText = (n) => { const s = Math.round((n * GALERIE_TEMPO[tempo][1]) / 1000); return s < 60 ? `ca. ${Math.max(10, Math.round(s / 10) * 10)} Sekunden` : `ca. ${Math.round(s / 60)} Minute${Math.round(s / 60) === 1 ? '' : 'n'}`; };
      const hinweis = wartet ? el('p', { class: 'ga-k-hinweis' }, `${wartet} Wappen ${wartet === 1 ? 'wartet' : 'warten'} noch auf Ihre Freigabe (🛡️ Siegerwappen → ✓ Angesehen).`) : null;
      if (!frei.length) {
        vorhangZu([el('div', { class: 'ga-k-titel' }, 'Galeriegang'), el('div', { class: 'ga-k-unter' }, `Klasse ${k}`),
          el('p', { class: 'ga-k-text' }, 'Die Galerie ist noch leer – sobald Siegerwappen gemalt und freigegeben sind, hängen sie hier.'), hinweis]);
        knoepfeSetzen(klassen.length > 1 ? knopf('Klasse wechseln', klasseWaehlen) : null, knopf('Schließen (Esc)', schliessen));
        return;
      }
      vorhangZu([
        el('div', { class: 'ga-k-titel' }, 'Galeriegang'),
        el('div', { class: 'ga-k-unter' }, `Klasse ${k} · Siegerwappen aus den ILS-Aufträgen`),
        el('p', { class: 'ga-k-text' }, `${frei.length} Kunstwerk${frei.length === 1 ? '' : 'e'} hängen in der Galerie` + (neue.length ? `, davon ${neue.length} neu seit dem letzten Galeriegang.` : '.')),
        el('div', { class: 'ga-k-knoepfe' },
          neue.length ? el('button', { type: 'button', class: 'ga-gold-knopf', id: 'ga-start-neu', onclick: () => rundgang(neue) }, `▶ Nur die neuen (${neue.length}) · ${dauerText(neue.length)}`) : null,
          el('button', { type: 'button', class: 'ga-gold-knopf' + (neue.length ? ' zweit' : ''), id: 'ga-start-alle', onclick: () => rundgang(alleWerke) }, `▶ Alle ${frei.length} · ${dauerText(frei.length)}`)),
        hinweis]);
      knoepfeSetzen(klassen.length > 1 ? knopf('Klasse wechseln', klasseWaehlen) : null, knopf('⛶ Vollbild (F)', vollbild), knopf('Schließen (Esc)', schliessen));
    }

    function rundgang(liste) {
      werke = liste;
      phase = 'gang';
      pause = false;
      ov.classList.remove('saal-an');
      karte.classList.add('weg');
      kopfSetzen(`Klasse ${klasse}`);
      gang.innerHTML = '';
      figuren = werke.map((w, i) => werk(w, i));
      gang.append(...figuren);
      pos = 0;
      setzen();
      // Vorhang auf – dann beginnt der Rundgang
      requestAnimationFrame(() => ov.classList.add('offen'));
      knoepfeSetzen(knopf('◀', () => gehe(pos - 1)), knopf('⏸ Pause (Leertaste)', pauseUmschalten, 'ga-pause'), knopf('▶', () => gehe(pos + 1)),
        knopf(`Tempo: ${GALERIE_TEMPO[tempo][0]} (T)`, tempoUmschalten, 'ga-tempo'), knopf('▦ Alle Werke (G)', saal), knopf('⛶ Vollbild (F)', vollbild), knopf('Schließen (Esc)', schliessen));
      weiterNach(2600 + GALERIE_TEMPO[tempo][1]);   // erst der Vorhang, dann die volle Zeit für das erste Werk
    }

    function setzen() {
      figuren.forEach((f, i) => {
        const d = i - pos;
        f.style.setProperty('--d', String(d));
        f.classList.toggle('aktiv', d === 0);
        f.classList.toggle('weg', Math.abs(d) > 1);
      });
      if (werke[pos]) alsGezeigt([werke[pos]]);
      zaehler.textContent = `Werk ${pos + 1} von ${werke.length}` + (pause ? ' · ⏸ Pause' : '');
    }

    function weiterNach(ms) {
      clearTimeout(timer);
      if (pause) return;
      timer = setTimeout(() => (pos + 1 < werke.length ? gehe(pos + 1) : saal()), ms || GALERIE_TEMPO[tempo][1]);
    }

    function gehe(n) {
      if (phase !== 'gang') return;
      if (n >= werke.length) { saal(); return; }
      pos = Math.max(0, n);
      setzen();
      weiterNach();
    }

    function pauseUmschalten() {
      pause = !pause;
      const b = document.getElementById('ga-pause');
      if (b) b.textContent = pause ? '▶ Weiter (Leertaste)' : '⏸ Pause (Leertaste)';
      setzen();
      weiterNach();
    }

    function tempoUmschalten() {
      tempo = (tempo + 1) % GALERIE_TEMPO.length;
      const b = document.getElementById('ga-tempo');
      if (b) b.textContent = `Tempo: ${GALERIE_TEMPO[tempo][0]} (T)`;
      weiterNach();
    }

    // Gesamtansicht: alle Werke im Saal, dazu Dank und goldener Glanz
    function saal() {
      clearTimeout(timer);
      phase = 'saal';
      alsGezeigt(werke);
      ov.classList.add('offen', 'saal-an');
      karte.classList.add('weg');
      kopfSetzen(`Klasse ${klasse} · ${werke.length} Kunstwerk${werke.length === 1 ? '' : 'e'}`);
      gang.innerHTML = '';
      zaehler.textContent = '';
      gang.append(el('div', { class: 'ga-saal' }, werke.map((w, i) => { const f = werk({ ...w, neu: false }, i); f.style.setProperty('--i', String(i)); return f; })),
        el('div', { class: 'ga-dank' }, 'Danke an alle Künstlerinnen und Künstler!'));
      glanz(ov);
      knoepfeSetzen(knopf('↻ Rundgang von vorn (R)', () => rundgang(werke)), klassen.length > 1 ? knopf('Klasse wechseln', klasseWaehlen) : null,
        knopf('⛶ Vollbild (F)', vollbild), knopf('Schließen (Esc)', schliessen));
    }

    if (wahl.klasse) einlass(wahl.klasse); else if (klassen.length === 1) einlass(klassen[0]); else klasseWaehlen();
  }

  // Goldener Glanz (ruhiger als Konfetti)
  function glanz(ziel) {
    if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    for (let i = 0; i < 70; i++) {
      const g = el('i', { class: 'ga-funke', style: `left:${Math.random() * 100}%;top:${Math.random() * 85}%;animation-delay:${Math.random() * 2.5}s;` +
        `--g:${(6 + Math.random() * 10).toFixed(0)}px` });
      ziel.append(g);
      setTimeout(() => g.remove(), 6000);
    }
  }

  /* ---------- Live-Rennen am Beamer: Wer ist wo? Wer ist zuerst im Ziel? ---------- */
  const RENNEN_TAKT_MS = 5000;
  const dauer = (ms) => {
    const s = Math.max(0, Math.floor(ms / 1000));
    const h = Math.floor(s / 3600);
    const m = Math.floor((s % 3600) / 60);
    return (h ? `${h}:${String(m).padStart(2, '0')}` : String(m)) + ':' + String(s % 60).padStart(2, '0');
  };
  const uhrzeit = (ms) => new Date(ms).toLocaleTimeString('de-DE', { hour: '2-digit', minute: '2-digit' });
  const MEDAILLE = ['🥇', '🥈', '🥉', '👍'];   // Platz 1–3 Gold/Silber/Bronze, Platz 4 Daumen hoch, danach keins

  function rennen() {
    const a = auftrag();
    if (!a || !stand) return;
    const quiz = a.schritte.find((x) => x.abschluss);
    const klassen = [...new Set(stand.schueler.map((s) => s.klasse))].sort();
    let klasse = wahl.klasse || (klassen.length === 1 ? klassen[0] : '');
    let versatz = (stand.jetzt || Date.now()) - Date.now();   // Serveruhr minus eigene Uhr
    const serverJetzt = () => Date.now() + versatz;
    const startSchl = () => `ils-rennen-start|${a.id}|${klasse}`;
    const start = () => Number(merken.get(startSchl())) || 0;
    // „Keine Medaille“ (⛔): Namen auf der Bahn antippen (z. B. zu früh losgelegt) – bekommt keinen Platz, die anderen rücken nach.
    const ohneSchl = () => `ils-rennen-ohne-medaille|${a.id}|${klasse}`;
    const ohneMedaille = () => { try { return JSON.parse(merken.get(ohneSchl()) || '{}') || {}; } catch (e) { return {}; } };
    function medailleUmschalten(sid, name) {
      const ohne = ohneMedaille();
      const schon = !!ohne[sid];
      if (!window.confirm(schon ? `${name} darf wieder eine Medaille bekommen?` : `${name} bekommt keine Medaille (⛔)?`)) return;
      if (schon) delete ohne[sid]; else ohne[sid] = Date.now();
      merken.set(ohneSchl(), JSON.stringify(ohne));
      aktualisieren();
    }
    const ov = el('div', { class: 'se-overlay rennen', id: 'rennen-overlay', tabindex: '-1' });
    // Pixel-Krankenschwester aus „Diabetes Run!“ (assets/schwester.js); ohne sie läuft ein Emoji
    const figur = window.ILSSchwester ? { lauf: ILSSchwester.lauf(), jubel: ILSSchwester.jubel() } : null;
    if (figur) {
      ov.style.setProperty('--rb-lauf', `url("${figur.lauf.url}")`);
      ov.style.setProperty('--rb-jubel', `url("${figur.jubel.url}")`);
    }
    const teile2 = {};
    let bahnen = new Map();
    let imZiel = null;          // sids, die im Rennen schon im Ziel sind (null = erster Durchlauf, keine Einblendung)
    let zielListe = [];
    let ehrung = null;
    let ehrungAbspielen = () => {};
    let nurTop10 = merken.get('ils-rennen-top10') === '1';   // Option: nur die ersten 10 Bahnen, dafür größer

    const takt = setInterval(holen, RENNEN_TAKT_MS);
    const sekunde = setInterval(uhrStellen, 1000);
    const beiGroesse = () => aktualisieren();
    window.addEventListener('resize', beiGroesse);
    function schliessen() {
      clearInterval(takt); clearInterval(sekunde);
      window.removeEventListener('resize', beiGroesse);
      document.removeEventListener('keydown', taste);
      if (document.fullscreenElement) document.exitFullscreen().catch(() => {});
      ov.remove();
      zeichnen();
    }
    function taste(ev) {
      if (ev.key === 'Escape') { if (ehrung) ehrungSchliessen(); else schliessen(); }
      else if (ev.key === 'f' || ev.key === 'F') { if (!document.fullscreenElement) ov.requestFullscreen && ov.requestFullscreen().catch(() => {}); else document.exitFullscreen().catch(() => {}); }
      else if ((ev.key === 'r' || ev.key === 'R') && ehrung) ehrungAbspielen();
      else if ((ev.key === 't' || ev.key === 'T') && !ehrung) top10Umschalten();
    }
    document.addEventListener('keydown', taste);
    document.body.append(ov);

    // Wo steht eine Person? wert = erledigte Schritte + Anteil am aktuellen Schritt (laut Live-Meldung vom Handy)
    function lage(s) {
      const p = (s.fortschritt || {})[a.id] || {};
      const fertig = a.schritte.filter((x) => p[x.id]).length;
      const ziel = quiz && p[quiz.id] ? p[quiz.id].um : null;
      const l = (s.live || {})[a.id];
      const jetzt = stand.jetzt || serverJetzt();
      let teil = 0;
      let status;
      const aktiv = !!(l && !p[l.schritt] && jetzt - l.um < 15 * 60000);
      if (aktiv) {
        const x = a.schritte.find((y) => y.id === l.schritt);
        const kurz = x ? x.kurz : '';
        if (l.phase === 'karten' && l.n) { teil = 0.8 * (l.i / l.n); status = `${kurz} · Aufgabe ${Math.min(l.i + 1, l.n)}/${l.n}`; }
        else if (l.phase === 'pause') { teil = l.n ? 0.8 * (l.i / l.n) : 0; status = `${kurz} · ⏸ Lesepause`; }
        else if (l.phase === 'schreiben' || l.phase === 'checkliste') { teil = 0.9; status = `${kurz} · ✍️ schreibt`; }
        else { teil = 0.03; status = `${kurz} · 📖 liest`; }
      } else if (fertig) status = `${fertig} von ${a.schritte.length} erledigt`;
      else status = s.ersteAnmeldung ? 'am Start' : 'nicht angemeldet';
      return { wert: Math.min(a.schritte.length, fertig + teil), ziel, status, aktiv };
    }

    function klasseWaehlen() {
      ov.innerHTML = '';
      ov.append(el('div', { class: 'se-wahl' }, el('h2', {}, '🏁 Live-Rennen – welche Klasse?'),
        el('div', { class: 'se-klassen' }, klassen.map((k) => el('button', { type: 'button', class: 'btn', onclick: () => { klasse = k; aufbauen(); } }, k))),
        el('button', { type: 'button', class: 'btn secondary', onclick: schliessen }, 'Schließen')));
    }

    function aufbauen() {
      ov.innerHTML = '';
      bahnen = new Map();
      imZiel = null;
      teile2.uhr = el('span', { class: 'rb-uhr' });
      teile2.live = el('span', { class: 'rb-live', title: 'aktualisiert sich alle 5 Sekunden' }, '● live');
      teile2.strecke = el('div', { class: 'rb-strecke' });
      teile2.ziel = el('div', { class: 'rb-ziel', id: 'rb-ziel' });
      teile2.toast = el('div', { class: 'rb-toast', 'aria-live': 'polite' });
      teile2.startKnopf = el('button', { type: 'button', class: 'btn secondary', id: 'rb-start', onclick: starten });
      teile2.stoppKnopf = el('button', { type: 'button', class: 'btn secondary', id: 'rb-stopp', onclick: beenden }, '⏹ Rennen beenden');
      teile2.top10Knopf = el('button', { type: 'button', class: 'btn secondary', id: 'rb-top10', onclick: top10Umschalten });
      teile2.ehrungKnopf = el('button', { type: 'button', class: 'btn secondary', id: 'rb-ehrung', onclick: siegerehrungTop5 }, '🏆 Siegerehrung Top 5');
      const n = a.schritte.length;
      const marken = el('div', { class: 'rb-raster rb-marken' }, el('span', {}), el('span', {}),
        el('div', { class: 'rb-marken-spur' }, el('span', { style: 'left:0%' }, 'Start'),
          a.schritte.map((x, i) => el('span', { style: `left:${((i + 1) / n) * 100}%` }, x.abschluss ? '🏁 Ziel' : x.kurz))),
        el('span', {}));
      teile2.box = el('div', { class: 'rb-strecke-box' }, teile2.strecke);
      teile2.links = el('div', { class: 'rb-links' }, marken, teile2.box);
      ov.append(
        // einzeiliger Kopf, damit die Bahnen möglichst viel Höhe bekommen
        el('div', { class: 'rb-kopf' }, el('span', { class: 'rb-titel' }, '🏁 ILS-Rennen'),
          el('span', { class: 'rb-unter' }, `${a.titel} · ${klasse}`), teile2.uhr, teile2.live),
        el('div', { class: 'rb-haupt' }, teile2.links,
          el('div', { class: 'rb-rechts' }, teile2.ziel,
            el('div', { class: 'rb-knoepfe' }, teile2.startKnopf, teile2.stoppKnopf, teile2.top10Knopf, teile2.ehrungKnopf,
              el('button', { type: 'button', class: 'btn secondary', onclick: () => taste({ key: 'f' }) }, '⛶ Vollbild (F)'),
              klassen.length > 1 ? el('button', { type: 'button', class: 'btn secondary', onclick: klasseWaehlen }, 'Klasse wechseln') : null,
              el('button', { type: 'button', class: 'btn secondary', onclick: schliessen }, 'Schließen (Esc)')))),
        teile2.toast);
      uhrStellen();
      aktualisieren();
    }

    function uhrStellen() {
      if (!teile2.uhr) return;
      teile2.uhr.textContent = start() ? `⏱ ${dauer(serverJetzt() - start())}` : `🕒 ${uhrzeit(serverJetzt())} Uhr – Rennen noch nicht gestartet`;
      if (teile2.startKnopf) teile2.startKnopf.textContent = start() ? '↻ Rennen neu starten' : '▶ Rennen starten';
      if (teile2.stoppKnopf) teile2.stoppKnopf.classList.toggle('hidden', !start());
    }

    function starten() {
      if (start() && !window.confirm('Rennen neu starten? Die Zeit beginnt wieder bei 0. Wer schon im Ziel ist, zählt dann als „vorher fertig“.')) return;
      merken.set(startSchl(), String(serverJetzt()));
      imZiel = null;
      teile2.toast.textContent = '🏁 Los geht’s!';
      teile2.toast.classList.remove('zeigen'); void teile2.toast.offsetWidth; teile2.toast.classList.add('zeigen');
      uhrStellen();
      aktualisieren();
    }

    // Rennen beenden: Startzeit löschen – die Uhr steht wieder auf „noch nicht gestartet“
    function beenden() {
      if (!window.confirm('Rennen beenden? Die Uhr wird zurückgesetzt. Beim nächsten „Rennen starten“ beginnt sie wieder bei 0.')) return;
      merken.set(startSchl(), '');
      imZiel = null;
      uhrStellen();
      aktualisieren();
    }

    function top10Umschalten() {
      nurTop10 = !nurTop10;
      merken.set('ils-rennen-top10', nurTop10 ? '1' : '');
      aktualisieren();
    }

    async function holen() {
      try {
        const r = await api('/api/lehrkraft/stand');
        if (r.status !== 200) throw new Error(String(r.status));
        stand = r.d;
        versatz = (stand.jetzt || Date.now()) - Date.now();
        if (teile2.live) teile2.live.classList.remove('aus');
        if (klasse && teile2.strecke) aktualisieren();
      } catch (e) {
        if (teile2.live) teile2.live.classList.add('aus');
      }
    }

    function aktualisieren() {
      if (!teile2.strecke || !teile2.strecke.isConnected) return;
      const st = start();
      const liste = stand.schueler.filter((s) => s.klasse === klasse).map((s) => ({ s, ...lage(s) }));
      const ohne = ohneMedaille();
      const imRennen = (x) => !!x.ziel && (!st || x.ziel >= st) && !ohne[x.s.sid];
      liste.sort((x, y) => (imRennen(y) - imRennen(x)) || (imRennen(x) && imRennen(y) ? x.ziel - y.ziel : 0)
        || (!!y.ziel - !!x.ziel) || (y.wert - x.wert) || x.s.name.localeCompare(y.s.name, 'de'));
      zielListe = liste.filter(imRennen);
      // neue Zieleinläufe groß einblenden
      if (imZiel) zielListe.forEach((x, i) => { if (!imZiel.has(x.s.sid)) einlauf(x, i + 1); });
      imZiel = new Set(zielListe.map((x) => x.s.sid));
      // Bahnen: jede Person behält ihr Element, damit Überholen weich animiert wird
      // Bahnhöhe: die ganze freie Höhe nutzen; Schrift und Figur wachsen mit (CSS-Variable --zeile).
      // „Nur Top 10“: nur die ersten 10 Bahnen sind zu sehen – entsprechend größer.
      const anzahl = nurTop10 ? Math.min(10, liste.length) : liste.length;
      let hoehe = 0;
      // zweimal messen: die Kopfzeile der Strecke wächst mit, danach bleibt etwas weniger Höhe übrig
      for (let runde = 0; runde < 3; runde++) {
        const frei = (teile2.box && teile2.box.clientHeight) || window.innerHeight * 0.7;
        const neu = Math.max(28, Math.min(nurTop10 ? 120 : 96, Math.floor(frei / Math.max(1, anzahl))));
        if (neu === hoehe) break;
        hoehe = neu;
        teile2.links.style.setProperty('--zeile', `${hoehe}px`);
        teile2.strecke.style.height = `${anzahl * hoehe}px`;
      }
      teile2.strecke.classList.toggle('top10', nurTop10);
      teile2.top10Knopf.textContent = nurTop10 ? '👥 Alle anzeigen (T)' : '🔟 Nur Top 10 (T)';
      teile2.top10Knopf.classList.toggle('hidden', liste.length <= 10 && !nurTop10);
      const n = a.schritte.length;
      liste.forEach((x, idx) => {
        let b = bahnen.get(x.s.sid);
        if (!b) {
          const sid = x.s.sid, nameText = x.s.name;
          b = { platz: el('span', { class: 'rb-platz' }),
            name: el('span', { class: 'rb-name', title: 'Antippen: keine Medaille (⛔) – nochmal antippen hebt es auf', style: 'cursor:pointer', onclick: () => medailleUmschalten(sid, nameText) }, x.s.name),
            fuellung: el('div', { class: 'rb-fuellung' }),
            figur: el('span', { class: 'rb-figur' + (figur ? ' rb-sprite' : '') }), status: el('span', { class: 'rb-status' }) };
          b.el = el('div', { class: 'rb-raster rb-bahn', 'data-sid': x.s.sid }, b.platz, b.name,
            el('div', { class: 'rb-spur' }, a.schritte.map((_, i) => el('i', { class: 'rb-linie', style: `left:${((i + 1) / n) * 100}%` })), b.fuellung, b.figur),
            b.status);
          bahnen.set(x.s.sid, b);
          teile2.strecke.append(b.el);
        }
        const pct = (x.wert / n) * 100;
        const platz = imRennen(x) ? zielListe.indexOf(x) + 1 : 0;
        const weg = idx >= anzahl;   // außerhalb der Top 10: unsichtbar unten „in der Warteschlange“
        b.el.style.height = `${hoehe}px`;
        b.el.style.transform = `translateY(${Math.min(idx, anzahl) * hoehe}px)`;
        b.el.classList.toggle('weg', weg);
        b.el.classList.toggle('im-ziel', !!x.ziel);
        b.el.classList.toggle('vorher', !!x.ziel && !platz);
        b.fuellung.style.width = `${pct}%`;
        b.figur.style.left = `${pct}%`;
        if (figur) {
          // läuft (4 Bilder wie im Spiel), steht still (noch nicht dabei) oder jubelt (im Ziel)
          const g = x.ziel ? figur.jubel : figur.lauf;
          const mass = Math.max(1, Math.floor(((hoehe * 0.92) / figur.lauf.hoehe) * 4) / 4);
          b.figur.classList.toggle('ziel', !!x.ziel);
          b.figur.classList.toggle('steht', !x.ziel && !x.aktiv);
          b.figur.style.width = `${g.breite * mass}px`;
          b.figur.style.height = `${g.hoehe * mass}px`;
        } else {
          b.figur.textContent = x.ziel ? '🏁' : '🏃';
          b.figur.classList.toggle('laeuft', !x.ziel);   // 🏃 schaut nach links – gespiegelt läuft sie Richtung Ziel
        }
        b.platz.textContent = platz ? (MEDAILLE[platz - 1] || `${platz}.`) : ohne[x.s.sid] ? '⛔' : x.ziel ? '✓' : `${idx + 1}.`;
        b.status.textContent = platz ? `Platz ${platz} · ${st ? dauer(x.ziel - st) : uhrzeit(x.ziel) + ' Uhr'}` : ohne[x.s.sid] ? (x.ziel ? 'im Ziel · keine Medaille' : `${x.status} · keine Medaille`) : x.ziel ? 'schon vorher fertig' : x.status;
      });
      for (const [sid, b] of bahnen) if (!liste.some((x) => x.s.sid === sid)) { b.el.remove(); bahnen.delete(sid); }
      // Zieleinlauf-Liste rechts
      teile2.ziel.innerHTML = '';
      teile2.ziel.append(el('div', { class: 'rb-ziel-titel' }, '🏁 Im Ziel'),
        zielListe.length
          ? el('ol', {}, zielListe.slice(0, 10).map((x, i) => el('li', {}, el('span', {}, `${MEDAILLE[i] || `${i + 1}.`} ${x.s.name}`),
            el('strong', {}, st ? dauer(x.ziel - st) : uhrzeit(x.ziel)))))
          : el('p', { class: 'rb-leer' }, 'Noch niemand – wer ist zuerst da?'),
        el('p', { class: 'rb-anzahl' }, `${zielListe.length} von ${liste.length} im Ziel`),
        nurTop10 && liste.length > 10 ? el('p', { class: 'rb-anzahl' }, `Angezeigt: die ersten 10 von ${liste.length}`) : null);
      teile2.ehrungKnopf.disabled = !zielListe.length;
    }

    function einlauf(x, platz) {
      teile2.toast.textContent = `🎉 ${x.s.name} ist im Ziel – Platz ${platz}!`;
      teile2.toast.classList.remove('zeigen'); void teile2.toast.offsetWidth; teile2.toast.classList.add('zeigen');
      konfetti(ov);
    }

    // Siegerehrung der schnellsten 5 (Treppchen 2–1–3, dann Plätze 4 und 5)
    function siegerehrungTop5() {
      const st = start();
      const top = zielListe.slice(0, 5);
      if (!top.length) return;
      const zeitText = (x) => (st ? `nach ${dauer(x.ziel - st)}` : `um ${uhrzeit(x.ziel)} Uhr`);
      const buehne = el('div', { class: 'se-treppchen' });
      const stufe = (platz) => {
        const x = top[platz - 1];
        return el('div', { class: `se-stufe se-p${platz}` + (x ? '' : ' leer') },
          figur && x ? el('img', { class: 'rb-sieger-figur', src: figur.jubel.url, alt: '' }) : null,
          el('div', { class: 'se-name' }, x ? MEDAILLE[platz - 1] + ' ' + x.s.name : ''),
          el('div', { class: 'se-punkte' }, x ? zeitText(x) : ''),
          el('div', { class: 'se-block' }, String(platz)));
      };
      const stufen = { 2: stufe(2), 1: stufe(1), 3: stufe(3) };
      buehne.append(stufen[2], stufen[1], stufen[3]);
      const zeilen = top.slice(3).map((x, i) => el('li', {}, el('span', {}, `${MEDAILLE[3 + i] || `${4 + i}.`} ${x.s.name}`), el('strong', {}, zeitText(x))));
      ehrung = el('div', { class: 'rb-ehrung', id: 'rb-ehrung-ebene' },
        el('div', { class: 'se-kopf' }, el('div', { class: 'se-titel' }, '🏆 Siegerehrung'),
          el('div', { class: 'se-unter' }, `ILS-Rennen „${a.titel}“ · ${klasse} · die schnellsten ${top.length}`)),
        buehne, el('ol', { class: 'se-rest rb-rest', start: '4' }, zeilen),
        el('div', { class: 'se-knoepfe' },
          el('button', { type: 'button', class: 'btn secondary', onclick: () => ehrungAbspielen() }, '↻ Nochmal (R)'),
          el('button', { type: 'button', class: 'btn secondary', onclick: () => taste({ key: 'f' }) }, '⛶ Vollbild (F)'),
          el('button', { type: 'button', class: 'btn secondary', id: 'rb-zurueck', onclick: ehrungSchliessen }, '← Zurück zum Rennen (Esc)')));
      ov.append(ehrung);
      let timer = [];
      ehrungAbspielen = () => {
        timer.forEach(clearTimeout); timer = [];
        [stufen[1], stufen[2], stufen[3], ...zeilen].forEach((z) => z.classList.remove('zeigen'));
        let t = 300;
        [...zeilen].reverse().forEach((z) => { timer.push(setTimeout(() => z.classList.add('zeigen'), t)); t += 400; });
        timer.push(setTimeout(() => stufen[3].classList.add('zeigen'), t + 300));
        timer.push(setTimeout(() => stufen[2].classList.add('zeigen'), t + 1100));
        timer.push(setTimeout(() => { stufen[1].classList.add('zeigen'); konfetti(ehrung); }, t + 2600));
      };
      ehrungAbspielen();
    }
    function ehrungSchliessen() {
      if (ehrung) ehrung.remove();
      ehrung = null;
      aktualisieren();
    }

    if (klasse) aufbauen(); else klasseWaehlen();
    holen();
  }

  /* ---------- Siegerwappen: ansehen, löschen, Person vom Malen ausschließen ---------- */
  async function wappenGalerie() {
    const a = auftrag();
    if (!a || !stand) return;
    const box = teile.wappenBox;
    const titel = `🛡️ Siegerwappen – ${a.titel}` + (wahl.klasse ? ` · ${wahl.klasse}` : '');
    if (box.classList.contains('hidden')) {
      box.innerHTML = '';
      box.append(el('div', { class: 'q-text' }, titel), el('p', { class: 'small' }, 'wird geladen …'));
      box.classList.remove('hidden');
    }
    const r = await api('/api/lehrkraft/wappen?ils=' + encodeURIComponent(a.id)).catch(() => null);
    box.innerHTML = '';
    const schliessen = el('button', { type: 'button', class: 'btn secondary', onclick: () => box.classList.add('hidden') }, 'Schließen');
    if (!r || r.status !== 200) {
      box.append(el('div', { class: 'q-text' }, titel), el('div', { class: 'fb show bad' }, 'Die Siegerwappen konnten nicht geladen werden.'), schliessen);
      return;
    }
    const personen = new Map(stand.schueler.map((s) => [s.sid, s]));
    const liste = r.d.wappen.filter((w) => !wahl.klasse || w.klasse === wahl.klasse);
    const gesperrt = r.d.gesperrt.map((sid) => personen.get(sid)).filter((s) => s && (!wahl.klasse || s.klasse === wahl.klasse)).sort(vergleich);
    const neu = liste.filter((w) => !w.gesehen);
    const fb = el('div', { class: 'fb' });
    const aktion = async (weg, daten, frage) => {
      if (frage && !window.confirm(frage)) return;
      const x = await api(weg, daten).catch(() => null);
      if (!x || x.status !== 200) { fb.className = 'fb show bad'; fb.textContent = 'Das hat nicht geklappt. Bitte erneut versuchen.'; return; }
      await wappenGalerie();
      await laden(false);
    };
    const gesehen = (sids) => aktion('/api/lehrkraft/wappen-gesehen', { ils: a.id, sids });
    const loeschen = (w) => aktion('/api/lehrkraft/wappen-loeschen', { sid: w.sid, ils: a.id }, `Siegerwappen von ${w.name} löschen? ${w.name} kann danach ein neues malen.`);
    const sperre = (sid, name, an) => aktion('/api/lehrkraft/wappen-sperre', { sid, gesperrt: an },
      an ? `${name} vom Malen ausschließen? Alle Siegerwappen von ${name} werden gelöscht und ${name} kann keine neuen malen.` : null);

    box.append(...[
      el('div', { class: 'q-text' }, titel),
      el('p', { class: 'small' }, 'Neue Siegerwappen erscheinen sofort in der Bestenliste der Klasse auf den Handys. ' +
        'In der 🏆 Siegerehrung am Beamer erscheinen nur Wappen, die Sie hier als angesehen markiert haben.'),
      neu.length ? el('button', { type: 'button', class: 'btn', id: 'lk-wappen-alle', onclick: () => gesehen(neu.map((w) => w.sid)) },
        neu.length === 1 ? '✓ Das neue Wappen als angesehen markieren' : `✓ Alle ${neu.length} neuen als angesehen markieren`) : null,
      liste.length
        ? el('div', { class: 'wappen-galerie' }, liste.map((w) => el('figure', { class: 'wappen-kachel' + (w.gesehen ? '' : ' neu'), 'data-sid': w.sid },
          el('img', { src: w.bild, alt: `Siegerwappen von ${w.name}` }),
          el('figcaption', {}, el('strong', {}, w.name), ` · ${w.klasse}`, el('br'),
            el('span', { class: 'small' }, (w.gesehen ? '' : '🆕 neu · ') + zeit(w.um))),
          el('div', { class: 'wappen-aktionen' },
            w.gesehen ? null : el('button', { type: 'button', class: 'btn secondary', onclick: () => gesehen([w.sid]) }, '✓ Angesehen'),
            el('button', { type: 'button', class: 'btn secondary gefahr', onclick: () => loeschen(w) }, 'Löschen'),
            el('button', { type: 'button', class: 'btn secondary gefahr', onclick: () => sperre(w.sid, w.name, true) }, 'Vom Malen ausschließen')))))
        : el('p', {}, 'Noch keine Siegerwappen' + (wahl.klasse ? ' in dieser Klasse.' : '.')),
      gesperrt.length ? el('div', {}, el('h3', {}, 'Vom Malen ausgeschlossen'),
        el('ul', { class: 'wappen-gesperrt' }, gesperrt.map((s) => el('li', {}, `${s.name} (${s.klasse}) `,
          el('button', { type: 'button', class: 'btn secondary', onclick: () => sperre(s.sid, s.name, false) }, 'Wieder zulassen'))))) : null,
      el('div', { class: 'lk-knoepfe' }, el('button', { type: 'button', class: 'btn secondary', onclick: wappenGalerie }, '↻ Neu laden'), schliessen),
      fb].filter(Boolean));
  }

  /* ---------- Anonyme Fehlerstatistik je Aufgabe ----------
     Der Server kennt nur Kennungen (ILS.aufgabeId) und Zahlen. Den Klartext der Aufgaben holt diese Seite aus den
     Übungsseiten selbst (const POOL = […]) – so steht kein Aufgabentext auf dem Server. */
  const ohneTags = (x) => String(x == null ? '' : x).replace(/<br\s*\/?>/gi, ' ').replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
  const kuerzen = (x, n) => { const t = ohneTags(x); return t.length > n ? t.slice(0, n - 1) + '…' : t; };
  const TYPNAME = { wahl: 'Auswahl', rf: 'Richtig/Falsch', mehrfach: 'Mehrfachauswahl', reihe: 'Reihenfolge', sortieren: 'Sortieren',
    zahl: 'Zahl', luecke: 'Lückentext', bild: 'Bild', dialog: 'Gespräch' };
  const poolSpeicher = {};
  async function poolLaden(pfad) {
    if (!poolSpeicher[pfad]) {
      poolSpeicher[pfad] = fetch(new URL(pfad, WURZEL).href, { cache: 'no-store' })
        .then((r) => r.text())
        .then((html) => { const m = /const POOL = (\[[\s\S]*?\]);\n/.exec(html); return m ? JSON.parse(m[1]) : []; })
        .catch(() => []);
    }
    return poolSpeicher[pfad];
  }

  // Fehlklick-Kennung (z. B. „e2>1“) in Klartext übersetzen
  function fehlklickText(a, k) {
    let m;
    const z = (t, n = 60) => `„${kuerzen(t, n)}“`;
    if (!a) return k;
    if (a.typ === 'wahl' && (m = /^o(\d+)$/.exec(k)) && a.optionen[m[1]] != null) return `${z(a.optionen[m[1]])} gewählt`;
    if (a.typ === 'mehrfach' && (m = /^o(\d+)([+-])$/.exec(k)) && a.optionen[m[1]] != null) return `${z(a.optionen[m[1]])} ${m[2] === '+' ? 'fälschlich angekreuzt' : 'nicht angekreuzt'}`;
    if (a.typ === 'rf' && k === 'rf') return `„${a.richtig ? 'Falsch' : 'Richtig'}“ gewählt`;
    if (a.typ === 'rf' && (m = /^b(\d+)$/.exec(k)) && a.begruendung) return `Begründung ${z(a.begruendung.optionen[m[1]])}`;
    if (a.typ === 'zahl' && k === 'zahl') return 'falsche Zahl eingegeben';
    if (a.typ === 'reihe' && (m = /^s(\d+)>(\d+)$/.exec(k))) return `als ${+m[1] + 1}. Schritt: ${z(a.schritte[m[2]])}`;
    if (a.typ === 'sortieren' && (m = /^e(\d+)>(\d+)$/.exec(k)) && a.elemente[m[1]]) {
      const e = a.elemente[m[1]];
      return `${z(e.t)} → ${kuerzen(a.kategorien[m[2]], 40)} (richtig: ${kuerzen(a.kategorien[e.k], 40)})`;
    }
    if (a.typ === 'luecke' && (m = /^l(\d+)>(\d+)$/.exec(k))) {
      const w = [...a.text.matchAll(/\{\{([^}]+)\}\}/g)].map((x) => x[1]);
      return `Lücke ${+m[1] + 1} (${z(w[m[1]] || '?', 30)}): ${z([...w, ...(a.extra || [])][m[2]] || '?', 30)}`;
    }
    if (a.typ === 'bild' && (m = /^z(\d+)>([a-z0-9_]+)$/.exec(k))) {
      const ziel = a.ziele[m[1]] || {};
      const getippt = m[2] === 'x' ? 'daneben' : ((a.ziele.find((y) => y.id === m[2]) || {}).name || (a.namen || {})[m[2]] || m[2]);
      return `${ziel.name || '?'} gesucht – getippt: ${getippt}`;
    }
    if (a.typ === 'dialog' && (m = /^k(\d+)>(\d+)$/.exec(k)) && a.knoten[m[1]]) return `Schritt ${+m[1] + 1}: ${z((a.knoten[m[1]].optionen[m[2]] || {}).t || '?')}`;
    return k;
  }

  async function fehlerStatistik(umschalten) {
    const a = auftrag();
    if (!a) return;
    const box = teile.statistikBox;
    if (umschalten && !box.classList.contains('hidden')) { box.classList.add('hidden'); return; }
    const titel = `📊 Schwierige Aufgaben – ${a.titel}`;
    box.innerHTML = '';
    box.append(el('div', { class: 'q-text' }, titel), el('p', { class: 'small' }, 'wird geladen …'));
    box.classList.remove('hidden');
    const r = await api('/api/lehrkraft/statistik?ils=' + encodeURIComponent(a.id)).catch(() => null);
    const schliessen = el('button', { type: 'button', class: 'btn secondary', onclick: () => box.classList.add('hidden') }, 'Schließen');
    if (!r || r.status !== 200) {
      box.innerHTML = '';
      box.append(el('div', { class: 'q-text' }, titel), el('div', { class: 'fb show bad' }, 'Die Statistik konnte nicht geladen werden.'), schliessen);
      return;
    }
    const zeilen = [];
    for (const schritt of a.schritte) {
      const st = r.d.statistik[schritt.id] || {};
      if (!Object.keys(st).length) continue;
      const pool = await poolLaden(schritt.pfad);
      const nachId = new Map(pool.map((x, i) => [ILS.aufgabeId(x), { x, i }]));
      for (const [id, w] of Object.entries(st)) {
        const treffer = nachId.get(id);
        const bearbeitet = w.n + w.x;
        if (!bearbeitet && !w.f) continue;
        zeilen.push({
          schritt, w, bearbeitet, alt: !treffer && pool.length > 0,
          aufgabe: treffer ? treffer.x : null,
          nr: treffer ? treffer.i + 1 : w.i + 1,
          quote: w.f / Math.max(1, bearbeitet)
        });
      }
    }
    zeilen.sort((x, y) => Number(x.alt) - Number(y.alt) || y.quote - x.quote || y.w.f - x.w.f);
    const summe = zeilen.reduce((s2, z) => s2 + z.bearbeitet, 0);
    const prozent = (x, y) => (y ? Math.round((100 * x) / y) + ' %' : '–');
    const tabelle = el('table', { class: 'lk lk-stat' },
      el('thead', {}, el('tr', {}, ['Übung', 'Aufgabe', 'bearbeitet', 'ohne Fehler', 'Fehler je Bearb.', 'Neustarts', 'häufigste Fehlklicks'].map((t) => el('th', {}, t)))),
      el('tbody', {}, zeilen.map((z) => {
        const top = Object.entries(z.w.d || {}).sort((x, y) => y[1] - x[1]).slice(0, 4);
        const text = z.aufgabe
          ? `${TYPNAME[z.aufgabe.typ] || z.aufgabe.typ}: ${kuerzen(z.aufgabe.typ === 'rf' ? z.aufgabe.aussage : z.aufgabe.frage || z.aufgabe.aussage, 110)}`
          : `Aufgabe Nr. ${z.nr}` + (z.alt ? ' (frühere Fassung – inzwischen geändert)' : '');
        return el('tr', { class: (z.quote >= 1 ? 'warn' : '') + (z.alt ? ' alt' : '') },
          el('td', {}, z.schritt.kurz || z.schritt.titel),
          el('td', { class: 'stat-aufgabe' }, text),
          el('td', {}, String(z.bearbeitet)),
          el('td', {}, prozent(z.w.ok, z.w.n)),
          el('td', { class: 'stat-quote' }, z.quote.toFixed(1).replace('.', ',')),
          el('td', {}, z.w.x ? String(z.w.x) : '–'),
          el('td', { class: 'stat-details' }, top.length ? el('ul', {}, top.map(([k, n]) => el('li', {}, `${n}× ${fehlklickText(z.aufgabe, k)}`))) : '–'));
      })));
    const fb = el('div', { class: 'fb' });
    const zuruecksetzen = el('button', { type: 'button', class: 'btn secondary gefahr', id: 'lk-statistik-loeschen', onclick: async () => {
      if (!window.confirm(`Fehlerstatistik für „${a.titel}“ zurücksetzen? (z. B. nachdem Aufgaben überarbeitet wurden)`)) return;
      const x = await api('/api/lehrkraft/statistik-loeschen', { ils: a.id }).catch(() => null);
      if (!x || x.status !== 200) { fb.className = 'fb show bad'; fb.textContent = 'Das hat nicht geklappt.'; return; }
      fehlerStatistik(false);
    } }, 'Statistik zurücksetzen');
    box.innerHTML = '';
    box.append(...[
      el('div', { class: 'q-text' }, titel),
      el('p', { class: 'small' }, 'Anonym und für alle Klassen zusammen: Wie oft wurde jede Aufgabe bearbeitet, wie viele Fehler (❤️) gab es dabei, ' +
        'und welche falschen Antworten wurden am häufigsten gewählt? Oben stehen die Aufgaben mit den meisten Fehlern je Bearbeitung. ' +
        'Viele gleiche Fehlklicks bei einer Aufgabe sind ein Hinweis auf eine missverständliche Formulierung oder eine falsche Lösung. ' +
        'Gezählt wird erst seit dem 17.11.2026; wird eine Aufgabe geändert, beginnt ihre Zählung neu.'),
      zeilen.length ? el('p', { class: 'small' }, `${summe} Bearbeitungen in ${zeilen.length} Aufgaben.`) : null,
      zeilen.length ? el('div', { class: 'lk-tabelle' }, tabelle) : el('p', {}, 'Noch keine Daten – sobald SuS Übungen bearbeiten, erscheinen sie hier.'),
      el('div', { class: 'lk-knoepfe' }, schliessen, zeilen.length ? zuruecksetzen : null), fb].filter(Boolean));
  }

  /* ---------- CSV für Excel ---------- */
  function csv() {
    const a = auftrag();
    if (!a || !stand) return;
    const feld = (v) => { const t = String(v ?? ''); return /[;"\n]/.test(t) ? '"' + t.replace(/"/g, '""') + '"' : t; };
    const zeilen = [['Klasse', 'Name', ...a.schritte.map((x) => x.titel), 'Abgeschlossen', ...(a.challenge ? ['Challenge (beste Punkte)'] : [])].map(feld).join(';')];
    stand.schueler.filter((s) => !wahl.klasse || s.klasse === wahl.klasse).sort(vergleich).forEach((s) => {
      const w = auswerten(s, a);
      zeilen.push([s.klasse, s.name, ...a.schritte.map((x) => {
        const e = w.p[x.id];
        if (!e) return '';
        return datum(e.um) + (e.quelle === 'lehrkraft' ? ' (von Hand)' : '') + (x.abschluss && e.max ? ` (${e.punkte}/${e.max})` : '') +
          (e.neustarts ? ` Neustarts: ${e.neustarts}` : '') + (e.zuSchnell ? ` Zu schnell: ${e.zuSchnell}` : '') + (e.selbstMax ? ` Selbstkontrolle: ${e.selbst}/${e.selbstMax}` : '');
      }), w.fertig ? 'ja' : 'nein', ...(a.challenge ? [((s.challenge || {})[a.id] || {}).punkte ?? ''] : [])].map(feld).join(';'));
    });
    const blob = new Blob(['﻿' + zeilen.join('\r\n') + '\r\n'], { type: 'text/csv;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const heute = new Date().toISOString().slice(0, 10);
    const link = el('a', { href: url, download: `ILS_${a.id}_${(wahl.klasse || 'alle').replace(/[^A-Za-z0-9]+/g, '-')}_${heute}.csv` });
    document.body.append(link);
    link.click();
    link.remove();
    setTimeout(() => URL.revokeObjectURL(url), 5000);
  }

  /* ---------- Verwaltung ---------- */
  function verwaltung() {
    const meldung = (ziel, text, art) => { ziel.className = 'fb show ' + (art || 'ok'); ziel.textContent = text; };
    const fehlerText = (r) => (!r ? 'Server nicht erreichbar.' : `Das hat nicht geklappt (${r.status}${r.d && r.d.grund ? ', ' + r.d.grund : ''}).`);

    // Klassenliste
    const importFeld = el('textarea', { id: 'lk-import', rows: '6', placeholder: '3BFP2/1;Lena M.;05.09.2004\n3BFP2/1;Mohamed A.;01.02.2003' });
    const importFb = el('div', { class: 'fb' });
    const importKnopf = el('button', { type: 'button', class: 'btn', id: 'lk-import-knopf' }, 'Übernehmen');
    importKnopf.addEventListener('click', async () => {
      if (!importFeld.value.trim()) return meldung(importFb, 'Bitte zuerst die Liste einfügen.', 'hint');
      importKnopf.disabled = true;
      const r = await api('/api/lehrkraft/import', { text: importFeld.value }).catch(() => null);
      importKnopf.disabled = false;
      if (!r || r.status !== 200) return meldung(importFb, fehlerText(r), 'bad');
      const f = r.d.fehler || [];
      meldung(importFb, `${r.d.neu} neu eingetragen, ${r.d.aktualisiert} aktualisiert.` +
        (f.length ? ` Nicht übernommen: ${f.map((x) => `Zeile ${x.zeile} (${x.text})`).join(', ')}.` : ''), f.length ? 'hint' : 'ok');
      if (!f.length) importFeld.value = '';   // Geburtsdaten nicht unnötig stehen lassen
      laden(false);
    });

    // Person
    const personFb = el('div', { class: 'fb' });
    const person = () => stand && stand.schueler.find((s) => s.sid === teile.personWahl.value);
    const personAktion = async (weg, frage, erfolg) => {
      const s = person();
      if (!s) return meldung(personFb, 'Bitte zuerst eine Person wählen.', 'hint');
      if (!window.confirm(frage(s))) return;
      const r = await api(weg, { sid: s.sid }).catch(() => null);
      if (!r || r.status !== 200) return meldung(personFb, fehlerText(r), 'bad');
      meldung(personFb, erfolg(s, r.d));
      laden(false);
    };

    // Auftrag
    const auftragFb = el('div', { class: 'fb' });
    // Alles
    const allesFeld = el('input', { id: 'lk-alles', placeholder: 'ALLES LÖSCHEN', autocomplete: 'off' });
    const allesFb = el('div', { class: 'fb' });

    return el('details', { class: 'card lk-verwaltung', id: 'lk-verwaltung' },
      el('summary', {}, 'Verwaltung (Klassenliste, Personen, Löschen)'),

      el('h3', {}, 'Klassenliste einfügen'),
      el('p', { class: 'small' }, 'Eine Zeile pro Person: Klasse; Vorname + 1. Buchstabe Nachname; Geburtsdatum. Spalten aus Excel (mit Tabulator) gehen auch. ' +
        'Bekannte Personen (gleiche Klasse und gleicher Name) werden aktualisiert, ihr Fortschritt bleibt erhalten. Geburtsdaten werden nicht gespeichert, nur ein Prüfwert. ' +
        'Bei der Anmeldung tippen die SuS ihren Namen in einer Liste an – diese Namen (Vorname + Anfangsbuchstabe) kann jeder sehen, der eine ILS-Seite öffnet.'),
      importFeld, importKnopf, importFb,

      el('h3', {}, 'Einzelne Person'),
      teile.personWahl,
      el('div', { class: 'lk-knoepfe' },
        el('button', { type: 'button', class: 'btn secondary', onclick: () => personAktion('/api/lehrkraft/abmelden',
          (s) => `Alle Geräte von ${s.name} abmelden? (z. B. bei verlorenem Handy – die Person meldet sich einfach neu an.)`,
          (s, d) => `${s.name}: ${d.abgemeldet} Gerät(e) abgemeldet.`) }, 'Alle Geräte abmelden'),
        el('button', { type: 'button', class: 'btn secondary gefahr', onclick: () => personAktion('/api/lehrkraft/schueler-loeschen',
          (s) => `${s.name} (${s.klasse}) mit dem gesamten Fortschritt löschen? Das lässt sich nicht rückgängig machen.`,
          (s) => `${s.name} wurde gelöscht.`) }, 'Person löschen'),
        el('button', { type: 'button', class: 'btn secondary', id: 'lk-person-malen', onclick: async () => {
          const s = person();
          if (!s) return meldung(personFb, 'Bitte zuerst eine Person wählen.', 'hint');
          const an = !s.malenGesperrt;
          if (an && !window.confirm(`${s.name} vom Malen eines Siegerwappens ausschließen? Vorhandene Wappen von ${s.name} werden gelöscht.`)) return;
          const r = await api('/api/lehrkraft/wappen-sperre', { sid: s.sid, gesperrt: an }).catch(() => null);
          if (!r || r.status !== 200) return meldung(personFb, fehlerText(r), 'bad');
          meldung(personFb, an ? `${s.name} darf kein Siegerwappen mehr malen.` : `${s.name} darf wieder ein Siegerwappen malen.`);
          laden(false);
        } }, 'Siegerwappen: Malen aus/an')),
      personFb,

      el('h3', {}, 'Fortschritt eines ILS-Auftrags löschen'),
      el('p', { class: 'small' }, 'Löscht die Haken aller Personen für diesen Auftrag. Die Klassenliste bleibt.'),
      teile.auftragWahl,
      el('button', { type: 'button', class: 'btn secondary gefahr', onclick: async () => {
        const a = AUFTRAEGE.find((x) => x.id === teile.auftragWahl.value);
        if (!a || !window.confirm(`Den gesamten Fortschritt für „${a.titel}“ löschen? Das lässt sich nicht rückgängig machen.`)) return;
        const r = await api('/api/lehrkraft/auftrag-loeschen', { ils: a.id }).catch(() => null);
        if (!r || r.status !== 200) return meldung(auftragFb, fehlerText(r), 'bad');
        meldung(auftragFb, `Fortschritt für „${a.titel}“ gelöscht (${r.d.betroffen} Personen betroffen).`);
        laden(false);
      } }, 'Fortschritt löschen'),
      auftragFb,

      el('h3', {}, 'Alles löschen'),
      el('p', { class: 'small' }, 'Löscht Klassenlisten, Anmeldungen und den gesamten Fortschritt aller ILS-Aufträge – z. B. am Schuljahresende. Tippen Sie zur Bestätigung ALLES LÖSCHEN ein.'),
      allesFeld,
      el('button', { type: 'button', class: 'btn secondary gefahr', onclick: async () => {
        if (allesFeld.value.trim() !== 'ALLES LÖSCHEN') return meldung(allesFb, 'Bitte genau ALLES LÖSCHEN eintippen.', 'hint');
        const r = await api('/api/lehrkraft/alles-loeschen', { bestaetigung: 'ALLES LÖSCHEN' }).catch(() => null);
        if (!r || r.status !== 200) return meldung(allesFb, fehlerText(r), 'bad');
        allesFeld.value = '';
        meldung(allesFb, 'Alle Daten wurden gelöscht.');
        laden(false);
      } }, 'Alles löschen'),
      allesFb,

      el('h3', {}, 'Abmelden'),
      el('button', { type: 'button', class: 'btn secondary', onclick: () => { sitzung.set('ils-lk-pw', null); passwort = ''; stand = null; anmeldung(); } }, 'Von der Lehrkraft-Seite abmelden'));
  }

  setInterval(() => {
    if (stand && document.visibilityState === 'visible') laden(false);
  }, 30000);

  if (passwort) laden(false); else anmeldung();
})();
