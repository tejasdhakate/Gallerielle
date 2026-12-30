import base64
import functools
import http.server
import json
import os
import shutil
import socket
import socketserver
import struct
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request
import zipfile


CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


class SimpleWS:
    """Minimal RFC 6455 WebSocket client for Chrome DevTools Protocol."""

    def __init__(self, ws_url: str):
        assert ws_url.startswith("ws://")
        rest = ws_url[5:]
        host_port, path = rest.split("/", 1)
        host, port = host_port.split(":")
        self.sock = socket.create_connection((host, int(port)), timeout=25)
        key = base64.b64encode(os.urandom(16)).decode()
        req = (
            f"GET /{path} HTTP/1.1\r\n"
            f"Host: {host_port}\r\n"
            f"Upgrade: websocket\r\n"
            f"Connection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {key}\r\n"
            f"Sec-WebSocket-Version: 13\r\n\r\n"
        )
        self.sock.sendall(req.encode())
        buf = b""
        while b"\r\n\r\n" not in buf:
            buf += self.sock.recv(4096)
        self.msg_id = 0

    def _send_frame(self, text: str):
        payload = text.encode("utf-8")
        header = bytearray([0x81])
        length = len(payload)
        if length < 126:
            header.append(0x80 | length)
        elif length < 65536:
            header.append(0x80 | 126)
            header.extend(struct.pack("!H", length))
        else:
            header.append(0x80 | 127)
            header.extend(struct.pack("!Q", length))
        mask = os.urandom(4)
        header.extend(mask)
        masked = bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
        self.sock.sendall(bytes(header) + masked)

    def _recv_exact(self, n: int) -> bytes:
        chunks = []
        rem = n
        while rem > 0:
            c = self.sock.recv(rem)
            if not c:
                raise EOFError("WebSocket closed")
            chunks.append(c)
            rem -= len(c)
        return b"".join(chunks)

    def _recv_frame(self) -> str:
        while True:
            b1, b2 = self._recv_exact(2)
            opcode = b1 & 0x0F
            masked = (b2 & 0x80) != 0
            length = b2 & 0x7F
            if length == 126:
                length = struct.unpack("!H", self._recv_exact(2))[0]
            elif length == 127:
                length = struct.unpack("!Q", self._recv_exact(8))[0]
            mask = self._recv_exact(4) if masked else b""
            data = self._recv_exact(length)
            if masked:
                data = bytes(b ^ mask[i % 4] for i, b in enumerate(data))
            if opcode == 0x8:
                raise EOFError("WebSocket closed")
            if opcode == 0x9:
                continue
            if opcode in (0x1, 0x0):
                return data.decode("utf-8")

    def call(self, method: str, params: dict = None) -> dict:
        self.msg_id += 1
        cid = self.msg_id
        self._send_frame(json.dumps({"id": cid, "method": method, "params": params or {}}))
        while True:
            msg = json.loads(self._recv_frame())
            if msg.get("id") == cid:
                if "error" in msg:
                    raise RuntimeError(msg["error"])
                return msg.get("result", {})

    def wait_event(self, name: str, timeout: float = 10.0):
        end = time.time() + timeout
        self.sock.settimeout(timeout)
        while time.time() < end:
            msg = json.loads(self._recv_frame())
            if msg.get("method") == name:
                return msg
        return None

    def close(self):
        try:
            self.sock.close()
        except Exception:
            pass


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


SETTLE_JS = """
(async () => {
  const st = document.createElement('style');
  st.textContent = 'html,body{scrollbar-width:none!important;}::-webkit-scrollbar{display:none!important;}';
  document.head.appendChild(st);
  document.querySelectorAll('.anim-item').forEach(el => el.classList.add('in-view'));
  const imgs = Array.from(document.images).map(img => {
    if (img.complete && img.naturalWidth > 0) return Promise.resolve();
    return new Promise(res => {
      const t = setTimeout(res, 3500);
      img.addEventListener('load', () => { clearTimeout(t); res(); }, { once: true });
      img.addEventListener('error', () => { clearTimeout(t); setTimeout(res, 250); }, { once: true });
    });
  });
  await Promise.all([
    Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 1500))]),
    Promise.all(imgs)
  ]);
  await new Promise(r => setTimeout(r, 140));
})()
"""


def worker(tab_ws_url: str, base_url: str, items: list, out_dir: str):
    ws = SimpleWS(tab_ws_url)
    ws.call("Page.enable")
    ws.call("Emulation.setDeviceMetricsOverride", {
        "width": 1280, "height": 960, "deviceScaleFactor": 1, "mobile": False
    })
    for p in items:
        out_file = os.path.join(out_dir, f"portfolio-{p['code']}.jpg")
        url = f"{base_url}/templates/{p['filename']}"
        ws.call("Page.navigate", {"url": url})
        ws.wait_event("Page.loadEventFired", timeout=10.0)
        ws.call("Runtime.evaluate", {"expression": SETTLE_JS, "awaitPromise": True})
        res = ws.call("Page.captureScreenshot", {"format": "jpeg", "quality": 85})
        with open(out_file, "wb") as f:
            f.write(base64.b64decode(res["data"]))
    ws.close()


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 500
    clean = "--clean" in sys.argv
    base_dir = r"C:\Users\tejas\.gemini\antigravity\scratch\portfolio-templates-100"
    out_dir = os.path.join(base_dir, "previews")
    zip_path = os.path.join(base_dir, "gallerielle-template-previews.zip")
    if clean and os.path.isdir(out_dir):
        shutil.rmtree(out_dir, ignore_errors=True)
    os.makedirs(out_dir, exist_ok=True)

    with open(os.path.join(base_dir, "data", "portfolios.json"), encoding="utf-8") as f:
        portfolios = json.load(f)[:limit]

    http_port = free_port()
    handler = functools.partial(QuietHandler, directory=base_dir)
    httpd = socketserver.ThreadingTCPServer(("127.0.0.1", http_port), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    base_url = f"http://127.0.0.1:{http_port}"

    cdp_port = free_port()
    user_data = tempfile.mkdtemp(prefix="gallerielle_cdp_")
    proc = subprocess.Popen(
        [
            CHROME_PATH,
            "--headless=new",
            "--no-sandbox",
            "--disable-gpu",
            "--disable-dev-shm-usage",
            "--remote-allow-origins=*",
            "--no-first-run",
            "--no-default-browser-check",
            f"--remote-debugging-port={cdp_port}",
            f"--user-data-dir={user_data}",
            "--window-size=1280,960",
            "about:blank",
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )

    try:
        ready = False
        for _ in range(30):
            if proc.poll() is not None:
                err = proc.stderr.read().decode(errors="ignore")
                raise RuntimeError(f"Chrome exited early ({proc.returncode}): {err}")
            try:
                urllib.request.urlopen(f"http://127.0.0.1:{cdp_port}/json/version", timeout=1)
                ready = True
                break
            except Exception:
                time.sleep(0.25)
        if not ready:
            raise RuntimeError("Timed out waiting for Chrome CDP port")

        num_workers = min(8, len(portfolios))
        tab_urls = []
        for _ in range(num_workers):
            req = urllib.request.Request(f"http://127.0.0.1:{cdp_port}/json/new?about:blank", method="PUT")
            with urllib.request.urlopen(req, timeout=5) as r:
                info = json.loads(r.read().decode())
                tab_urls.append(info["webSocketDebuggerUrl"])

        chunks = [portfolios[i::num_workers] for i in range(num_workers)]
        threads = [
            threading.Thread(target=worker, args=(tab_urls[i], base_url, chunks[i], out_dir))
            for i in range(num_workers)
        ]
        t0 = time.time()
        for t in threads:
            t.start()
        for t in threads:
            t.join()

        elapsed = time.time() - t0
        captured = sorted(f for f in os.listdir(out_dir) if f.endswith(".jpg"))
        print(f"Captured {len(captured)}/{len(portfolios)} preview images in {elapsed:.1f}s -> {out_dir}")

        with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_STORED) as zf:
            for fn in captured:
                zf.write(os.path.join(out_dir, fn), arcname=f"gallerielle-previews/{fn}")
        size_mb = os.path.getsize(zip_path) / (1024 * 1024)
        print(f"Created ZIP: {zip_path} ({size_mb:.2f} MB, {len(captured)} images)")
    finally:
        proc.terminate()
        httpd.shutdown()
        shutil.rmtree(user_data, ignore_errors=True)


if __name__ == "__main__":
    main()
