"""Run the vendored search API server (foreground or detached). Part of ba7s-mcp."""
import os, sys, subprocess

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor"))

import argparse

parser = argparse.ArgumentParser(description="ba7s-mcp API server (ba7s = بحث = search)")
parser.add_argument("--host", default="127.0.0.1")
parser.add_argument("--port", type=int, default=4479)
parser.add_argument("-d", "--detach", action="store_true", help="run in background")
parser.add_argument("-s", "--stop", action="store_true", help="stop background server")
args = parser.parse_args()

HERE = os.path.dirname(os.path.abspath(__file__))
PID_FILE = os.path.join(HERE, ".api.pid")

if args.stop:
    import signal
    try:
        with open(PID_FILE) as f:
            pid = int(f.read().strip())
        os.kill(pid, signal.SIGTERM)
        print(f"API server stopped (PID: {pid})")
    except FileNotFoundError:
        print("No background server running (PID file not found)")
    except ProcessLookupError:
        print("Server process not running, cleaning up PID file")
    except OSError as e:
        print(f"Failed to stop server: {e}")
    finally:
        try:
            os.unlink(PID_FILE)
        except FileNotFoundError:
            pass
    sys.exit(0)

if args.detach:
    cmd = [sys.executable, os.path.abspath(__file__),
           "--host", args.host, "--port", str(args.port)]
    env = {**os.environ, "PYTHONPATH": os.path.join(HERE, "vendor") + os.pathsep + os.environ.get("PYTHONPATH", "")}
    p = subprocess.Popen(cmd, stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL, env=env,
                         start_new_session=True)
    with open(PID_FILE, "w") as f:
        f.write(str(p.pid))
    print(f"API server started on http://{args.host}:{args.port} (PID: {p.pid})")
else:
    import uvicorn
    from ddgs.api_server.api import app
    uvicorn.run(app, host=args.host, port=args.port)
