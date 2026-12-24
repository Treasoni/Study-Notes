"""Opt-in end-to-end check with a local HTTP server, Trafilatura and Chromium."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread

from test_research import PAGE, BODY, fetch

ARTICLE = "<article><h1>连接策略</h1>" + "".join(
    f"<p>步骤 {n}。{BODY[7:]} 注意根据场景设计并测试超时恢复行为。</p>" for n in range(8)) + "</article>"
DYNAMIC = """<html><body><script>
setTimeout(() => {
  const el=document.createElement('article');
  el.id='loaded';
  el.textContent='动态心跳测试。'.repeat(12);
  document.body.appendChild(el)
}, 180)
</script></body></html>"""


class Page(BaseHTTPRequestHandler):
    def do_GET(self):
        html = {"/article":ARTICLE, "/dynamic":DYNAMIC, "/structured":PAGE}.get(self.path,"")
        self.send_response(200)
        self.send_header("Content-Type","text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode())


if __name__ == "__main__":
    with TemporaryDirectory() as folder, ThreadingHTTPServer(("127.0.0.1",0),Page) as server:
        fetch.CACHE = Path(folder)
        Thread(target=server.serve_forever,daemon=True).start()
        base = f"http://127.0.0.1:{server.server_port}"
        article,body = fetch.fetch(base+"/article")
        assert article["method"]=="trafilatura",article
        structured,body = fetch.fetch(base+"/structured")
        assert "heartbeat" in body and "interval" in body,structured
        dynamic,body = fetch.fetch(base+"/dynamic",selector="#loaded")
        assert dynamic["method"]=="crawl4ai" and "动态心跳测试" in body,dynamic
        server.shutdown()
        print("Local HTML, code/table and dynamic browser checks passed.")
