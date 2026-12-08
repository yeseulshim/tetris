import argparse
import functools
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Tetris SPA local server")
    parser.add_argument("--host", default="127.0.0.1", help="Host address (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8000, help="Port number (default: 8000)")
    args = parser.parse_args()

    cwd_index = Path.cwd() / "index.html"
    root_dir = Path.cwd() if cwd_index.exists() else Path(__file__).resolve().parents[2]

    handler = functools.partial(SimpleHTTPRequestHandler, directory=str(root_dir))
    server = ThreadingHTTPServer((args.host, args.port), handler)
    print(f"Serving Tetris SPA at http://{args.host}:{args.port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        server.server_close()
