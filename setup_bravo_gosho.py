# setup_bravo_gosho.py
# Napravi "Bravo Gosho" mini-app (HTML/CSS) + osnovne fajlove u folderu gde se pokrene.
# Usage: python setup_bravo_gosho.py

from __future__ import annotations
import os
import sys
import time
from pathlib import Path

INDEX_HTML = """<!doctype html>
<html lang="sr">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>Bravo Gosho</title>
  <link rel="stylesheet" href="style.css" />
</head>
<body>
  <main class="wrap">
    <h1>Bravo Gosho 🎉</h1>

    <button id="btn">Pokreni zastavu</button>

    <div class="stage" aria-label="Zastava">
      <div class="pole"></div>

      <div class="flag" id="flag">
        <div class="flag-text">bravo Gosho</div>
      </div>
    </div>

    <p class="hint">Klikni dugme → zastava maše.</p>
  </main>

  <script>
    const btn = document.getElementById("btn");
    const flag = document.getElementById("flag");

    btn.addEventListener("click", () => {
      flag.classList.toggle("wave");
      btn.textContent = flag.classList.contains("wave") ? "Zaustavi" : "Pokreni zastavu";
    });
  </script>
</body>
</html>
"""

STYLE_CSS = """* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: system-ui, Arial, sans-serif;
  background: #0b1220;
  color: #eaf0ff;
  display: grid;
  place-items: center;
  min-height: 100vh;
}

.wrap { text-align: center; padding: 24px; max-width: 520px; }
h1 { margin: 0 0 16px; font-size: 34px; }

button {
  border: 0;
  padding: 12px 18px;
  border-radius: 12px;
  font-size: 16px;
  cursor: pointer;
}

.stage {
  margin: 22px auto 10px;
  width: 360px;
  height: 190px;
  position: relative;
  display: grid;
  align-items: center;
  justify-items: start;
}

.pole {
  width: 10px;
  height: 180px;
  background: #cbd5e1;
  border-radius: 999px;
  box-shadow: 0 0 0 2px rgba(255,255,255,0.12) inset;
}

.flag {
  width: 250px;
  height: 140px;
  margin-left: 8px;
  background: linear-gradient(90deg, #1e3a8a, #2563eb, #38bdf8);
  border-radius: 10px;
  position: absolute;
  left: 18px;
  top: 20px;
  transform-origin: left center;
  box-shadow: 0 14px 40px rgba(0,0,0,0.45);
  display: grid;
  place-items: center;
  overflow: hidden;
}

.flag::before {
  content: "";
  position: absolute;
  inset: 0;
  background: repeating-linear-gradient(
    120deg,
    rgba(255,255,255,0.22) 0px,
    rgba(255,255,255,0.22) 10px,
    rgba(0,0,0,0.05) 10px,
    rgba(0,0,0,0.05) 20px
  );
  mix-blend-mode: soft-light;
  opacity: 0.6;
}

.flag-text {
  position: relative;
  font-weight: 800;
  letter-spacing: 0.6px;
  text-transform: uppercase;
  font-size: 24px;
  color: white;
  text-shadow: 0 2px 10px rgba(0,0,0,0.55);
  padding: 10px 16px;
  border-radius: 12px;
  background: rgba(0,0,0,0.18);
}

.wave {
  animation: wave 1.2s ease-in-out infinite;
}

@keyframes wave {
  0%   { transform: perspective(700px) rotateY(0deg)   skewY(0deg); }
  25%  { transform: perspective(700px) rotateY(-10deg) skewY(1deg); }
  50%  { transform: perspective(700px) rotateY(8deg)  skewY(-1deg); }
  75%  { transform: perspective(700px) rotateY(-12deg) skewY(1deg); }
  100% { transform: perspective(700px) rotateY(0deg)  skewY(0deg); }
}

.hint { opacity: 0.85; margin-top: 8px; }
"""

README_MD = """# Bravo Gosho

Mini web app: zastava koja maše i piše **bravo Gosho**.

## Run
Otvorite `index.html` u browseru (dupli klik).
"""

GITIGNORE = """# OS / editors
.DS_Store
Thumbs.db
*.log
.vscode/
.idea/
"""

def write_text(path: Path, content: str, overwrite: bool = False) -> str:
    if path.exists() and not overwrite:
        return f"SKIP  {path.name} (already exists)"
    path.write_text(content, encoding="utf-8")
    return f"WRITE {path.name}"

def ensure_dir(path: Path) -> str:
    path.mkdir(parents=True, exist_ok=True)
    return f"DIR   {path.name}/"

def main() -> int:
    root = Path.cwd()

    plan = [
        ("create", root / "src", None),
        ("create", root / "assets", None),
        ("write",  root / "index.html", INDEX_HTML),
        ("write",  root / "style.css", STYLE_CSS),
        ("write",  root / "README.md", README_MD),
        ("write",  root / ".gitignore", GITIGNORE),
    ]

    total = len(plan)
    t0 = time.time()

    print(f"[OK] Target folder: {root}")
    print(f"[OK] Steps: {total}")
    print("--------------------------------------------------")

    for i, (kind, p, content) in enumerate(plan, start=1):
        step_t0 = time.time()

        if kind == "create":
            msg = ensure_dir(p)
        elif kind == "write":
            msg = write_text(p, content, overwrite=False)
        else:
            msg = f"UNKNOWN {p}"

        elapsed = time.time() - t0
        avg = elapsed / i
        eta = max(0.0, avg * (total - i))

        step_dt = time.time() - step_t0
        print(f"[{i}/{total}] {msg} | step={step_dt:.3f}s | elapsed={elapsed:.2f}s | ETA~{eta:.2f}s")

    print("--------------------------------------------------")
    print("[DONE] Created app files. Open index.html to test.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
