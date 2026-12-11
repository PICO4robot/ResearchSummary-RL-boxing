#!/usr/bin/env python3
"""Static server bound to loopback with Range support for video seeking."""
from __future__ import annotations

import argparse
import os
import re
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote, urlsplit

RANGE_RE = re.compile(r"bytes=(\d*)-(\d*)")


class RangeHandler(SimpleHTTPRequestHandler):
    server_version = "BoxingDemo/1.0"
    protocol_version = "HTTP/1.1"

    def send_head(self):
        path = self.translate_path(urlsplit(self.path).path)
        if os.path.isdir(path):
            return super().send_head()

        try:
            file = open(path, "rb")
        except OSError:
            self.send_error(HTTPStatus.NOT_FOUND, "File not found")
            return None

        try:
            stat = os.fstat(file.fileno())
        except OSError:
            file.close()
            self.send_error(HTTPStatus.NOT_FOUND, "File not found")
            return None

        size = stat.st_size
        ctype = self.guess_type(path)
        start, end = 0, size - 1
        status = HTTPStatus.OK

        match = RANGE_RE.fullmatch(self.headers.get("Range", "").strip())
        if match and size:
            first, last = match.groups()
            if first:
                start = int(first)
                if last:
                    end = min(int(last), size - 1)
            elif last:
                start = max(size - int(last), 0)
            if start > end or start >= size:
                self.send_response(HTTPStatus.REQUESTED_RANGE_NOT_SATISFIABLE)
                self.send_header("Content-Range", f"bytes */{size}")
                self.end_headers()
                file.close()
                return None
            status = HTTPStatus.PARTIAL_CONTENT

        length = end - start + 1
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(length))
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Last-Modified", self.date_time_string(stat.st_mtime))
        if status == HTTPStatus.PARTIAL_CONTENT:
            self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.end_headers()

        if self.command == "HEAD":
            file.close()
            return None
        file.seek(start)
        self._copy_limited(file, length)
        file.close()
        return None

    def _copy_limited(self, file, length: int) -> None:
        remaining = length
        while remaining > 0:
            chunk = file.read(min(64 * 1024, remaining))
            if not chunk:
                break
            try:
                self.wfile.write(chunk)
            except (BrokenPipeError, ConnectionResetError):
                return
            remaining -= len(chunk)

    def log_message(self, fmt, *args):
        pass


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("port", nargs="?", type=int, default=8765)
    parser.add_argument("--dir", default=os.path.dirname(os.path.abspath(__file__)))
    args = parser.parse_args()
    os.chdir(args.dir)
    server = ThreadingHTTPServer(("127.0.0.1", args.port), RangeHandler)
    print(f"本地地址: http://127.0.0.1:{args.port}/")
    print("只监听 127.0.0.1，按 Ctrl+C 停止。")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
