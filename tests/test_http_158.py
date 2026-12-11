"""以本机 HTTP 服务和故障注入验证 2.0.158 的请求与下载契约。"""

import gzip
import importlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import io
import json
import os
from pathlib import Path
import socket
import stat
import subprocess
from tempfile import TemporaryDirectory
import threading
import unittest
from unittest.mock import MagicMock, patch
from urllib.parse import urlsplit

import requests
from zfx import http, 网页协议


class 回环服务(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def handle(self):
        try:
            super().handle()
        except (ConnectionAbortedError, ConnectionResetError, BrokenPipeError):
            pass  # 客户端在超时或拒绝部分下载后可主动结束连接。

    def log_message(self, *args):
        pass

    def do_POST(self):
        self.do_GET()

    def do_GET(self):
        路径 = urlsplit(self.path).path
        负载 = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        with self.server.锁:
            self.server.记录.append((self.command, self.path, self.headers, 负载))
            次数 = sum(urlsplit(行[1]).path == 路径 for 行 in self.server.记录)
        状态, 内容, 头 = 200, b'{"count": 7}', {}
        if 路径 == "/short":
            self.send_response(200)
            self.send_header("Content-Length", "200")
            self.end_headers()
            self.wfile.write(b"short")
            self.wfile.flush()
            self.close_connection = True
            self.connection.shutdown(socket.SHUT_WR)
            return
        if 路径 in {"/temporary", "/post-flaky"} and 次数 < 3:
            状态 = 503
        elif 路径 == "/too-long":
            状态, 头 = 429, {"Retry-After": "7200"}
        elif 路径 == "/missing":
            状态 = 404
        elif 路径 in {"/307", "/308"}:
            状态, 头 = int(路径[1:]), {"Location": "/final"}
        elif 路径 == "/cross-origin":
            状态, 头 = 302, {"Location": "http://localhost:" + str(self.server.server_port) + "/final"}
        elif 路径 == "/set-cookie":
            头 = {"Set-Cookie": "reader=123; Path=/"}
        elif 路径 == "/empty":
            内容 = b""
        elif 路径 == "/partial":
            状态, 内容, 头 = 206, b"ab", {"Content-Range": "bytes 0-1/9"}
        elif 路径 == "/bad-json":
            内容 = b"not JSON"
        elif 路径 == "/compressed":
            内容, 头 = gzip.compress(b"body" * 100), {"Content-Encoding": "gzip"}
        elif 路径 == "/wait":
            self.server.开始.set()
            self.server.放行.wait(8)
        self.send_response(状态)
        self.send_header("Content-Length", str(len(内容)))
        for 键, 值 in 头.items():
            self.send_header(键, 值)
        self.end_headers()
        try:
            self.wfile.write(内容)
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            pass


class 请求测试(unittest.TestCase):
    def setUp(self):
        本地直连 = patch.dict(os.environ, {"NO_PROXY": "127.0.0.1,localhost", "no_proxy": "127.0.0.1,localhost"})
        本地直连.start()
        self.addCleanup(本地直连.stop)
        self.服务 = ThreadingHTTPServer(("127.0.0.1", 0), 回环服务)
        self.服务.记录 = []
        self.服务.锁 = threading.Lock()
        self.服务.放行 = threading.Event()
        self.服务.开始 = threading.Event()
        工作 = threading.Thread(target=self.服务.serve_forever, args=(0.01,), daemon=True)
        工作.start()
        self.addCleanup(工作.join, 8)
        self.addCleanup(self.服务.server_close)
        self.addCleanup(self.服务.shutdown)
        self.addCleanup(self.服务.放行.set)
        self.网址 = "http://127.0.0.1:" + str(self.服务.server_port)
        目录 = TemporaryDirectory()
        self.addCleanup(目录.cleanup)
        self.目录 = Path(目录.name)
        self.文件 = self.目录 / "订单"

    def test_两个分类都指向同一实现(self):
        for 名称 in ("GET", "POST", "发送请求", "创建会话", "批量请求", "下载文件", "获取JSON"):
            self.assertIs(getattr(网页协议, 名称), getattr(http, 名称))

    def test_有限重试_含首次_透传异常和状态(self):
        self.assertEqual(http.GET(self.网址 + "/temporary", 重试间隔=0).json(), {"count": 7})
        self.assertEqual(len(self.服务.记录), 3)
        with self.assertRaises(requests.HTTPError) as 捕获:
            http.GET(self.网址 + "/missing", 重试间隔=0)
        self.assertEqual(捕获.exception.response.status_code, 404)
        self.assertEqual(捕获.exception.request.method, "GET")
        self.assertEqual(len(self.服务.记录), 4)
        self.assertEqual(http.GET(self.网址 + "/missing", 检查状态=False).status_code, 404)

    def test_会话复用cookie和请求头_JSON解析错误(self):
        with http.创建会话({"X-Customer": "example"}) as 会话:
            http.GET(self.网址 + "/set-cookie", 会话=会话)
            self.assertEqual(http.获取JSON(self.网址, 会话=会话)["count"], 7)
        self.assertIn("reader=123", self.服务.记录[-1][2]["Cookie"])
        self.assertEqual(self.服务.记录[-1][2]["X-Customer"], "example")
        with self.assertRaises(requests.exceptions.JSONDecodeError):
            http.获取JSON(self.网址 + "/bad-json")

    def test_POST默认不重放_显式开启后可重试(self):
        with self.assertRaises(ValueError):
            http.POST(self.网址, 最多尝试次数=2)
        with self.assertRaises(requests.HTTPError):
            http.POST(self.网址 + "/post-flaky", json={"qty": 2})
        self.assertEqual(len(self.服务.记录), 1)
        响应 = http.POST(self.网址 + "/post-flaky", json={"qty": 2}, 允许重发=True, 最多尝试次数=2, 重试间隔=0)
        self.assertEqual(响应.status_code, 200)
        self.assertEqual(len(self.服务.记录), 3)
        self.assertTrue(all(json.loads(行[3]) == {"qty": 2} for 行 in self.服务.记录))

    def test_会话和重定向时按域限定cookie(self):
        饼干 = requests.cookies.RequestsCookieJar()
        饼干.set("reader", "123", domain="127.0.0.1", path="/")
        with http.创建会话(cookies=饼干) as 客户端:
            http.GET(self.网址 + "/cross-origin", 会话=客户端)
        self.assertEqual(self.服务.记录[0][2]["Cookie"], "reader=123")
        self.assertIsNone(self.服务.记录[1][2].get("Cookie"))
        with self.assertRaises(ValueError):
            http.GET(self.网址 + "/cross-origin", cookies={"reader": "123"})
        首次 = http.GET(self.网址 + "/cross-origin", cookies={"reader": "123"}, 跟随重定向=False, 检查状态=False)
        self.assertEqual(首次.status_code, 302)
        self.assertEqual(len(self.服务.记录), 3)
        self.assertEqual(self.服务.记录[-1][2]["Cookie"], "reader=123")

    def test_拒绝无域会话cookie_明确域覆盖子域(self):
        with self.assertRaises(TypeError):
            http.创建会话(cookies={"lang": "zh"})
        with self.assertRaises(ValueError):
            http.创建会话({"cookie": "bad=1"})
        无域 = requests.cookies.cookiejar_from_dict({"lang": "zh"})
        with self.assertRaises(ValueError):
            http.创建会话(cookies=无域)
        with requests.Session() as 客户端:
            客户端.cookies.update(无域)
            with self.assertRaises(ValueError):
                http.GET(self.网址, 会话=客户端)
        有域 = requests.cookies.RequestsCookieJar()
        有域.set("lang", "zh", domain="a.example.invalid", path="/")
        with http.创建会话(cookies=有域) as 客户端:
            for 主机, 值 in [("a.example.invalid", "lang=zh"), ("sub.a.example.invalid", "lang=zh"),
                          ("b.example.invalid", None)]:
                就绪 = 客户端.prepare_request(requests.Request("GET", "https://" + 主机))
                self.assertEqual(就绪.headers.get("Cookie"), 值)

    def test_POST默认拒绝307_308_明确授权才转发(self):
        for 路径 in ("/307", "/308"):
            with self.subTest(路径=路径):
                with self.assertRaises(requests.HTTPError):
                    http.POST(self.网址 + 路径, data=b"body")
                self.assertEqual(self.服务.记录[-1][1], 路径)
                with self.assertRaises(ValueError):
                    http.POST(self.网址 + 路径, 跟随重定向=True)
                self.assertEqual(http.POST(self.网址 + 路径, data=b"body", 跟随重定向=True, 允许重发=True).status_code, 200)
                self.assertEqual((self.服务.记录[-1][0], self.服务.记录[-1][1], self.服务.记录[-1][3]),
                                 ("POST", "/final", b"body"))

    def test_服务器要求等待过久立即报告(self):
        with patch("time.sleep") as 等待:
            with self.assertRaises(requests.HTTPError):
                http.GET(self.网址 + "/too-long")
        等待.assert_not_called()
        self.assertEqual(len(self.服务.记录), 1)

    def test_重试响应在下一次前关闭_连接超时_读取超时(self):
        临时 = MagicMock(status_code=503, headers={"Retry-After": "2"})
        正常 = MagicMock(status_code=200)
        with patch("requests.request", side_effect=[临时, 正常]) as 发送, patch("time.sleep", side_effect=lambda _: 临时.close.assert_called_once()) as 等待:
            self.assertIs(http.GET(self.网址, 连接超时=2, 读取超时=8), 正常)
            self.assertEqual(发送.call_args.kwargs["timeout"], (2, 8))
            等待.assert_called_once_with(2)
        with self.assertRaises(requests.Timeout):
            http.GET(self.网址 + "/wait", 最多尝试次数=1, 读取超时=0.05)

    def test_网络错误及次数上限_证书错误不重试(self):
        with patch("requests.request", side_effect=requests.ConnectionError("断线")) as 发送:
            with self.assertRaisesRegex(requests.ConnectionError, "断线"):
                http.GET(self.网址, 最多尝试次数=2, 重试间隔=0)
            self.assertEqual(发送.call_count, 2)
        with patch("requests.request", side_effect=requests.exceptions.SSLError("证书错误")) as 发送:
            with self.assertRaises(requests.exceptions.SSLError):
                http.GET(self.网址)
            self.assertEqual(发送.call_count, 1)

    def test_输入错误不应发送_限制一次性请求体(self):
        with patch("requests.request") as 发送:
            for 项 in ({"连接超时": 0}, {"读取超时": float("nan")}, {"最多尝试次数": True},
                      {"重试间隔": -1}, {"跟随重定向": "是"}, {"data": io.BytesIO(b"body")},
                      {"files": {"file": io.BytesIO(b"file")}}, {"timeout": 1}):
                with self.subTest(项=list(项)), self.assertRaises((ValueError, TypeError)):
                    http.GET(self.网址, **项)
            发送.assert_not_called()

    def test_批量输入逐项返回成功和异常(self):
        请求 = [{"方法": "GET", "网址": self.网址}, {"方法": "GET", "网址": self.网址 + "/missing"},
              {"方法": "GET", "网址": self.网址, "stream": True}, None]
        结果 = sorted(http.批量请求(iter(请求), 并发数=2), key=lambda 行: 行["序号"])
        self.assertEqual([项["成功"] for 项 in 结果], [True, False, False, False])
        self.assertEqual(结果[0]["结果"].json()["count"], 7)
        self.assertIsInstance(结果[1]["异常"], requests.HTTPError)
        self.assertIsInstance(结果[2]["异常"], ValueError)
        self.assertIsInstance(结果[3]["异常"], TypeError)

    def test_下载请求头及查询_分块_完成后返回路径(self):
        self.assertEqual(http.下载文件(self.网址, self.文件, headers={"X-Test": "yes"}, params={"page": 2}, 块大小=3), self.文件)
        self.assertEqual(json.loads(self.文件.read_bytes()), {"count": 7})
        self.assertEqual(self.服务.记录[-1][1], "/?page=2")
        self.assertEqual(self.服务.记录[-1][2]["X-Test"], "yes")
        http.下载文件(self.网址 + "/compressed", self.文件)
        self.assertEqual(self.文件.read_bytes(), b"body" * 100)

    def test_空和206响应时保护原件_可显式允许空文件(self):
        self.文件.write_bytes(b"original")
        for 路径 in ("/empty", "/partial"):
            with self.assertRaises(ValueError):
                http.下载文件(self.网址 + 路径, self.文件)
            self.assertEqual(self.文件.read_bytes(), b"original")
            self.assertEqual(list(self.目录.iterdir()), [self.文件])
        self.assertEqual(http.下载文件(self.网址 + "/empty", self.文件, 允许空文件=True).stat().st_size, 0)

    def test_真实传输中断时清理临时文件并保留旧内容(self):
        self.文件.write_bytes(b"original")
        with self.assertRaises((requests.RequestException, OSError)):
            http.下载文件(self.网址 + "/short", self.文件, 块大小=2)
        self.assertEqual(self.文件.read_bytes(), b"original")
        self.assertEqual(list(self.目录.iterdir()), [self.文件])

    @unittest.skipUnless(os.name == "nt", "检查 Windows ACL")
    def test_覆盖下载在写首字节前继承DACL(self):
        self.文件.write_bytes(b"original")
        subprocess.run(["icacls", str(self.文件), "/inheritance:d"], capture_output=True, check=True)
        权限清单 = self.目录 / "acl-list"
        def 读权限(文件):
            subprocess.run(["icacls", str(文件), "/save", str(权限清单)], capture_output=True, check=True)
            return 权限清单.read_text(encoding="utf-16-le").splitlines()[1]
        旧权限 = 读权限(self.文件)
        self.assertIn("D:P", 旧权限)
        模块 = importlib.import_module("zfx.http.下载文件")
        复制权限 = 模块.复制Windows访问权限
        def 检查暂存(源, 暂存):
            self.assertEqual(暂存.stat().st_size, 0)
            复制权限(源, 暂存)
            self.assertEqual(读权限(暂存), 旧权限)
        with patch.object(模块, "复制Windows访问权限", side_effect=检查暂存) as 复制:
            http.下载文件(self.网址, self.文件)
        复制.assert_called_once()
        self.assertEqual(读权限(self.文件), 旧权限)
        self.assertEqual(json.loads(self.文件.read_bytes()), {"count": 7})

    @unittest.skipUnless(os.name == "nt", "注入 Windows ACL 拒绝")
    def test_拒绝权限复制保留原件(self):
        self.文件.write_bytes(b"original")
        模块 = importlib.import_module("zfx.http.下载文件")
        with patch.object(模块, "复制Windows访问权限", side_effect=PermissionError("权限复制失败")):
            with self.assertRaises(PermissionError):
                http.下载文件(self.网址, self.文件)
        self.assertEqual(self.文件.read_bytes(), b"original")
        self.assertEqual(list(self.目录.iterdir()), [self.文件])

    @unittest.skipUnless(os.name == "posix", "检查 POSIX 访问权限位")
    def test_覆盖下载保留读写执行权限(self):
        self.文件.write_bytes(b"original")
        self.文件.chmod(0o640)
        http.下载文件(self.网址, self.文件)
        self.assertEqual(stat.S_IMODE(self.文件.stat().st_mode), 0o640)

    def test_并发下载先完成者保留_已有文件不再发送(self):
        错误 = []
        def 慢下载():
            try:
                http.下载文件(self.网址 + "/wait", self.文件, 覆盖=False)
            except Exception as exc:
                错误.append(exc)
        工作者 = threading.Thread(target=慢下载)
        工作者.start()
        try:
            self.assertTrue(self.服务.开始.wait(3))
            http.下载文件(self.网址 + "/compressed", self.文件, 覆盖=False)
        finally:
            self.服务.放行.set()
            工作者.join(8)
        self.assertFalse(工作者.is_alive())
        self.assertEqual(len(错误), 1)
        self.assertIsInstance(错误[0], FileExistsError)
        self.assertEqual(self.文件.read_bytes(), b"body" * 100)
        with self.assertRaises(FileExistsError):
            http.下载文件(self.网址, self.文件, 覆盖=False)
        self.assertEqual(len(self.服务.记录), 2)
        self.assertEqual(list(self.目录.iterdir()), [self.文件])

