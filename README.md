# Tikko and the Harvest Grudge

An original mobile boss-fight game in one HTML file (HTML5 Canvas, no build step).

**Play:** https://chudinhchi-ai.github.io/tikko/

- Seven bosses and four run-and-gun levels on a farm world map, plus Drumstone Isle across the sea.
- Bramble's shop sells guns, charms, special moves (Orb Rain, Bubble Guard, Star Swarm) and items (Honey Jar, Spark Candy, Tin Lid, Spare Key).
- *Setup* on the title screen picks the starting HP (1-9, for every player in co-op) and the coins for a new game.
- **Online co-op, up to 3 phones:** P1 taps *Co-op (online) → Host a game* and gets a 4-digit code. Friends tap *Join with code* and type it. They play Pip (P2) and Fizz (P3).
- **Same Wi-Fi co-op, 2 phones, no server:** *Co-op → Same Wi-Fi (QR)*. P1 hosts, Pip joins, then each phone scans the other's QR code.

## Online co-op server

The `server/` folder is a small Node.js WebSocket relay. P1's phone runs the game; the server only passes messages between the phones in the same room (max 3 per room).

- Run it on your own computer: `cd server && npm install && npm start` (port 8080, or `PORT`).
- Host it for free on Render.com: the `render.yaml` blueprint makes one free web service named `tikko-coop`.
- The game connects to `wss://tikko-coop.onrender.com` by default. To use another address, tap *Change server* in the co-op screen, or open the game with `?server=your-host` at the end of the link.
- A free Render service sleeps after a while with no players. The first player of the day waits up to about a minute while it wakes.

Health check: `GET /health` answers `tikko server ok`.

Bundled libraries: QR Code Generator by Kazuhiko Arase (MIT) and jsQR (Apache-2.0). The server uses `ws` (MIT).
