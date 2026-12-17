/* Nails by Eliene: shared demo data (website + dashboard) */
window.NBE = (function () {
  const SERVICES = [
    { id: 'gel-h', name: 'Gellak handen', desc: 'Verzorgde nagelriemen, vijlen en een glanzende gellak die weken mooi blijft.', min: 45, price: 35 },
    { id: 'biab-n', name: 'BIAB nieuwe set', desc: 'Versteviging van je eigen nagels, natuurlijk en sterk.', min: 75, price: 50 },
    { id: 'biab-r', name: 'BIAB refill', desc: 'Uitgroei bijwerken, opnieuw opbouwen en een nieuwe kleur.', min: 60, price: 42 },
    { id: 'acr-n', name: 'Acryl nieuwe set', desc: 'Verlenging in de vorm en lengte die bij jou past.', min: 90, price: 60 },
    { id: 'acr-r', name: 'Acryl refill', desc: 'Je set weer als nieuw, binnen drie tot vier weken.', min: 75, price: 48 },
    { id: 'gel-v', name: 'Gellak voeten', desc: 'Zachte voeten en een gellak die lang blijft zitten.', min: 45, price: 35 },
  ];
  const HOURS = { 0: null, 1: null, 2: ['09:30', '18:00'], 3: ['09:30', '18:00'], 4: ['09:30', '20:00'], 5: ['09:30', '18:00'], 6: ['09:00', '16:00'] };
  const DAYS = ['zondag', 'maandag', 'dinsdag', 'woensdag', 'donderdag', 'vrijdag', 'zaterdag'];
  const DAYS_S = ['zo', 'ma', 'di', 'wo', 'do', 'vr', 'za'];
  const MONTHS = ['januari', 'februari', 'maart', 'april', 'mei', 'juni', 'juli', 'augustus', 'september', 'oktober', 'november', 'december'];
  const CARD = { stamps: 8, reward: '€15 korting op je 8e behandeling' };

  const pad = n => String(n).padStart(2, '0');
  const iso = d => d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate());
  const addDays = (d, n) => { const x = new Date(d); x.setDate(x.getDate() + n); return x; };
  const toMin = t => { const [h, m] = t.split(':').map(Number); return h * 60 + m; };
  const toTime = m => pad(Math.floor(m / 60)) + ':' + pad(m % 60);
  const nice = d => DAYS[d.getDay()] + ' ' + d.getDate() + ' ' + MONTHS[d.getMonth()];
  const svc = id => SERVICES.find(s => s.id === id);

  function store(key, val) {
    try {
      if (val === undefined) return JSON.parse(localStorage.getItem(key) || 'null');
      localStorage.setItem(key, JSON.stringify(val));
    } catch (e) { return null; }
  }

  /* Demo customers */
  const PEOPLE = [
    ['Sanne de Vries', 6, 9], ['Fatima El Amrani', 7, 12], ['Lotte Jansen', 3, 4], ['Noor Bakker', 5, 13], ['Yara Visser', 2, 2],
    ['Emma Smit', 4, 12], ['Amira Hassan', 1, 1], ['Lisa Mulder', 7, 15], ['Julia de Boer', 0, 8], ['Sophie Meijer', 3, 3],
    ['Ilse Bos', 5, 5], ['Mila Peters', 6, 14], ['Zoë Hendriks', 2, 10], ['Nadia Yilmaz', 4, 4]
  ].map((p, i) => ({
    id: 'c' + i, name: p[0], stamps: p[1], visits: p[2],
    phone: '06 ' + (12345678 + i * 734213).toString().slice(0, 8).replace(/(\d{2})(\d{2})(\d{2})(\d{2})/, '$1 $2 $3 $4'),
    email: p[0].split(' ')[0].toLowerCase().replace('ë', 'e') + '@voorbeeld.nl',
    wallet: i % 5 !== 3
  }));

  /* Deterministic demo appointments around today */
  function demoAppointments() {
    const out = [];
    const today = new Date(); today.setHours(0, 0, 0, 0);
    let k = 0;
    for (let d = -7; d <= 14; d++) {
      const day = addDays(today, d); const h = HOURS[day.getDay()];
      if (!h) continue;
      let t = toMin(h[0]); const end = toMin(h[1]);
      let seed = (day.getDate() * 7 + day.getMonth() * 3) % 11;
      while (t < end - 45) {
        seed = (seed * 5 + 3) % 11;
        const s = SERVICES[seed % SERVICES.length];
        if (t + s.min > end) break;
        if (seed % 3 !== 0 || d < 0) {
          const c = PEOPLE[(k++ * 5 + seed) % PEOPLE.length];
          out.push({ id: 'd' + k, service: s.id, date: iso(day), time: toTime(t), name: c.name, phone: c.phone, email: c.email, cust: c.id, demo: true });
        }
        t += s.min + (seed % 4 === 0 ? 30 : 0);
        t = Math.ceil(t / 15) * 15;
      }
    }
    return out;
  }

  function bookings() { return store('nbe_bookings') || []; }
  function allAppointments() {
    const removed = store('nbe_removed') || [];
    return demoAppointments().concat(bookings()).filter(a => !removed.includes(a.id))
      .sort((a, b) => (a.date + a.time).localeCompare(b.date + b.time));
  }
  function addBooking(b) { const l = bookings(); l.push(b); store('nbe_bookings', l); }

  function slotsFor(dateIso, serviceId) {
    const d = new Date(dateIso + 'T00:00'); const h = HOURS[d.getDay()]; if (!h) return [];
    const s = svc(serviceId); const taken = allAppointments().filter(a => a.date === dateIso)
      .map(a => [toMin(a.time), toMin(a.time) + svc(a.service).min]);
    const now = new Date(); const out = [];
    for (let t = toMin(h[0]); t + s.min <= toMin(h[1]); t += 15) {
      if (iso(now) === dateIso && t < now.getHours() * 60 + now.getMinutes() + 60) continue;
      if (taken.some(([a, b]) => t < b && t + s.min > a)) continue;
      out.push(toTime(t));
    }
    return out;
  }

  function customers() {
    const extra = bookings().filter(b => !PEOPLE.some(p => p.email === b.email))
      .map((b, i) => ({ id: 'n' + i, name: b.name, phone: b.phone, email: b.email, stamps: 0, visits: 0, wallet: true, isNew: true }));
    const seen = new Set(); const list = PEOPLE.concat(extra).filter(c => !seen.has(c.email) && seen.add(c.email));
    const st = store('nbe_stamps') || {};
    return list.map(c => Object.assign({}, c, st[c.email] || {}));
  }
  function setStamps(email, data) { const st = store('nbe_stamps') || {}; st[email] = Object.assign(st[email] || {}, data); store('nbe_stamps', st); }

  return { SERVICES, HOURS, DAYS, DAYS_S, MONTHS, CARD, pad, iso, addDays, toMin, toTime, nice, svc, store, allAppointments, addBooking, slotsFor, customers, setStamps };
})();
