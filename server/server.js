// Tikko co-op server: passes messages between the phones in a room.
// P1 hosts a room with a 4-digit code; up to 2 friends join it (P2, P3).
// The host's phone runs the game; this server only relays.
// Each phone has a small "presence" object; changes go to the others in the room.
const http = require('http');
const { WebSocketServer } = require('ws');

const PORT = process.env.PORT || 8080;
const MAX_GUESTS = 2, MAX_ROOMS = 500, MAX_MSG = 64 * 1024, MAX_RATE = 120;   // messages per second per phone
const rooms = new Map();          // code -> { host, guests: Map(slot -> client) }
let nextId = 1;

const server = http.createServer((req, res) => {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Cache-Control', 'no-store');
  if (req.url === '/' || req.url.startsWith('/health')) {
    res.writeHead(200, { 'Content-Type': 'text/plain' });
    res.end('tikko server ok');
  } else { res.writeHead(404); res.end(); }
});
const wss = new WebSocketServer({ server, maxPayload: MAX_MSG });

const send = (c, m) => { if (c.ws.readyState === 1) c.ws.send(JSON.stringify(m)); };
const members = room => [room.host, ...room.guests.values()].filter(Boolean);
const info = c => ({ id: c.id, slot: c.slot, p: c.presence });
const fail = (c, code, msg) => send(c, { t: 'err', code, msg });

wss.on('connection', ws => {
  const c = ws.c = { ws, id: nextId++, slot: -1, room: null, code: '', presence: {}, alive: true, n: 0, sec: 0 };
  ws.on('pong', () => { c.alive = true; });
  ws.on('message', raw => {
    const now = Math.floor(Date.now() / 1000);
    if (now !== c.sec) { c.sec = now; c.n = 0; }
    if (++c.n > MAX_RATE) return;                      // too many messages: skip
    let m; try { m = JSON.parse(raw); } catch (e) { return; }
    if (!m || typeof m !== 'object') return;
    if (m.t === 'join' && !c.room) {
      const code = String(m.room || ''), host = m.role === 'host';
      if (!/^\d{4}$/.test(code)) return fail(c, 'bad', 'That code is not 4 digits.');
      let room = rooms.get(code);
      if (host) {
        if (room) return fail(c, 'taken', 'That code is in use.');
        if (rooms.size >= MAX_ROOMS) return fail(c, 'busy', 'The server is busy. Try again later.');
        room = { host: c, guests: new Map() }; rooms.set(code, room); c.slot = 0;
      } else {
        if (!room || !room.host) return fail(c, 'none', 'No game with that code. Check it with P1.');
        let s = 1; while (s <= MAX_GUESTS && room.guests.has(s)) s++;
        if (s > MAX_GUESTS) return fail(c, 'full', 'That game is full (3 players).');
        room.guests.set(s, c); c.slot = s;
      }
      c.room = room; c.code = code;
      if (m.p && typeof m.p === 'object' && !Array.isArray(m.p)) c.presence = m.p;
      send(c, { t: 'hello', id: c.id, slot: c.slot, peers: members(room).filter(o => o !== c).map(info) });
      for (const o of members(room)) if (o !== c) send(o, { t: 'join', ...info(c) });
      return;
    }
    if (m.t === 'p' && c.room && m.d && typeof m.d === 'object' && !Array.isArray(m.d)) {   // presence change
      Object.assign(c.presence, m.d);
      const out = JSON.stringify({ t: 'p', id: c.id, d: m.d });
      // the host's data goes to every guest; a guest's buttons only go to the host
      const to = c === c.room.host ? [...c.room.guests.values()] : [c.room.host];
      for (const o of to) if (o && o.ws.readyState === 1) o.ws.send(out);
    }
  });
  ws.on('close', () => {
    const room = c.room; if (!room) return;
    c.room = null;
    if (room.host === c) room.host = null; else if (room.guests.get(c.slot) === c) room.guests.delete(c.slot);
    for (const o of members(room)) send(o, { t: 'bye', id: c.id });
    if (!room.host) {                 // the host left: the game is over for everyone in it
      for (const o of members(room)) o.ws.close();
      if (rooms.get(c.code) === room) rooms.delete(c.code);
    }
  });
});
setInterval(() => {                  // drop phones that stopped answering
  for (const ws of wss.clients) {
    const c = ws.c; if (!c) continue;
    if (!c.alive) { ws.terminate(); continue; }
    c.alive = false; try { ws.ping(); } catch (e) {}
  }
}, 20000);
server.listen(PORT, () => console.log('tikko server on port ' + PORT));
