from http.server import BaseHTTPRequestHandler

PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#111820">
  <meta name="description" content="Toyota Avalon — winter edition.">
  <title>Toyota Avalon | Winter Edition</title>
  <style>
    :root { color-scheme: dark; --ink:#eef3f7; --muted:#aab7c4; }
    * { box-sizing: border-box; }
    html { min-height:100%; background:#101820; }
    body {
      margin:0; min-height:100vh; color:var(--ink);
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, "Segoe UI", sans-serif;
      background:
        radial-gradient(ellipse at 50% -20%, rgba(145,170,197,.22), transparent 55%),
        linear-gradient(145deg,#18232e 0%,#0c1219 65%,#111b24 100%);
    }
    .page { width:min(1440px,100%); margin:auto; padding:clamp(20px,4vw,54px); }
    header { display:flex; align-items:center; justify-content:space-between; gap:18px; margin-bottom:clamp(22px,4vw,42px); }
    .brand { display:flex; align-items:center; gap:12px; letter-spacing:.18em; font-size:12px; font-weight:700; }
    .mark { width:34px; height:34px; border:1px solid rgba(255,255,255,.35); border-radius:50%; display:grid; place-items:center; color:#dbe7f2; font-size:15px; }
    .edition { color:var(--muted); font-size:11px; letter-spacing:.2em; text-transform:uppercase; }
    .intro { text-align:center; margin:0 auto 26px; }
    .eyebrow { color:#b7c9d9; letter-spacing:.34em; text-transform:uppercase; font-size:10px; font-weight:700; }
    h1 { margin:12px 0 8px; font-size:clamp(34px,6vw,72px); line-height:1; letter-spacing:.12em; font-weight:500; }
    .subtitle { margin:0; color:var(--muted); font-size:clamp(12px,1.6vw,15px); letter-spacing:.08em; }
    .frame {
      position:relative; overflow:hidden; border-radius:22px;
      border:1px solid rgba(220,235,248,.22);
      background:linear-gradient(135deg,#293746,#101820);
      box-shadow:0 30px 90px rgba(0,0,0,.48), 0 1px 0 rgba(255,255,255,.08) inset;
    }
    .photo { display:block; width:100%; height:auto; max-height: min(70vh, 820px); object-fit:contain; margin:auto; }
    .photo-label { position:absolute; left:18px; bottom:16px; padding:9px 13px; border-radius:30px; background:rgba(9,16,23,.66); border:1px solid rgba(255,255,255,.2); color:#edf4fa; font-size:10px; letter-spacing:.16em; backdrop-filter:blur(12px); }
    .actions { display:flex; justify-content:center; flex-wrap:wrap; gap:12px; margin:24px 0 0; }
    .btn { appearance:none; border:1px solid rgba(225,238,249,.3); border-radius:999px; padding:12px 20px; color:#f4f8fb; background:rgba(255,255,255,.07); text-decoration:none; font:600 11px inherit; letter-spacing:.12em; cursor:pointer; transition:.2s ease; }
    .btn:hover { background:rgba(255,255,255,.15); transform:translateY(-1px); }
    .btn.primary { color:#111a22; background:#e5edf4; border-color:#e5edf4; }
    footer { text-align:center; margin-top:34px; color:#81909e; font-size:10px; letter-spacing:.18em; text-transform:uppercase; }
    @media (max-width:600px) {
      .page { padding:20px 14px 28px; }
      header { margin-bottom:34px; }
      .edition { font-size:9px; text-align:right; }
      .frame { border-radius:14px; }
      .photo { max-height:none; }
      .photo-label { left:10px; bottom:10px; font-size:9px; }
    }
  </style>
</head>
<body>
  <main class="page">
    <header>
      <div class="brand"><span class="mark">A</span><span>AVALON</span></div>
      <div class="edition">Winter Edition · 2026</div>
    </header>
    <section class="intro">
      <div class="eyebrow">Elegance in every season</div>
      <h1>TOYOTA AVALON</h1>
      <p class="subtitle">A quiet moment above the clouds.</p>
    </section>
    <section class="frame" aria-label="Toyota Avalon in a snowy mountain landscape">
      <img class="photo" src="/avalon.webp" alt="White Toyota Avalon parked on a snowy mountain road in winter">
      <span class="photo-label">WINTER · MOUNTAIN ROAD</span>
    </section>
    <nav class="actions" aria-label="Photo actions">
      <button class="btn primary" id="full">VIEW FULL SCREEN</button>
      <a class="btn" href="/avalon.webp" target="_blank" rel="noopener">OPEN ORIGINAL PHOTO</a>
    </nav>
    <footer>TOYOTA AVALON · WINTER MOMENTS</footer>
  </main>
  <script>
    const photo = document.querySelector(".photo");
    document.querySelector("#full").addEventListener("click", async () => {
      try {
        if (!document.fullscreenElement) await photo.requestFullscreen();
        else await document.exitFullscreen();
      } catch (_) { window.open("/avalon.webp", "_blank", "noopener"); }
    });
  </script>
</body>
</html>"""

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = PAGE.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "public, max-age=0, must-revalidate")
        self.end_headers()
        self.wfile.write(body)
