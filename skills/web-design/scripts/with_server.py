#!/usr/bin/env python3
"""
Start one or more servers, wait for them to be ready, run a command, then clean up.

Usage:
    # Single server
    python3 scripts/with_server.py --server "npm run dev" --port 5173 -- python3 test.py

    # Stream server logs instead of suppressing them
    python3 scripts/with_server.py --verbose --server "npm start" --port 3000 -- python3 test.py

    # Multiple servers
    python3 scripts/with_server.py \
      --server "cd backend && python3 server.py" --port 3000 \
      --server "cd frontend && npm run dev" --port 5173 \
      -- python3 test.py
"""

import argparse
import os
import signal
import socket
import subprocess
import sys
import time


def is_server_ready(port: int, timeout: int = 30, process=None) -> bool:
    """Wait for server port to accept connections, failing early if the process exits."""
    start_time = time.time()
    while time.time() - start_time < timeout:
        if process is not None and process.poll() is not None:
            return False
        try:
            with socket.create_connection(("localhost", port), timeout=1):
                return True
        except (socket.error, ConnectionRefusedError, OSError):
            time.sleep(0.25)
    return False


def _stop_process(process) -> None:
    """Terminate a server process (and its process group on POSIX)."""
    if process.poll() is not None:
        return
    try:
        if os.name == "posix":
            os.killpg(os.getpgid(process.pid), signal.SIGTERM)
        else:
            process.terminate()
        process.wait(timeout=5)
    except subprocess.TimeoutExpired:
        if os.name == "posix":
            os.killpg(os.getpgid(process.pid), signal.SIGKILL)
        else:
            process.kill()
        process.wait()
    except ProcessLookupError:
        pass


def main() -> int:
    parser = argparse.ArgumentParser(description="Run command with one or more servers")
    parser.add_argument("--server", action="append", dest="servers", required=True, help="Server command (repeatable)")
    parser.add_argument("--port", action="append", dest="ports", type=int, required=True, help="Port per server")
    parser.add_argument("--timeout", type=int, default=30, help="Timeout in seconds per server (default: 30)")
    parser.add_argument("--verbose", action="store_true", help="Stream server stdout/stderr instead of discarding")
    parser.add_argument("command", nargs=argparse.REMAINDER, help="Command to run after server(s) ready")

    args = parser.parse_args()
    if args.command and args.command[0] == "--":
        args.command = args.command[1:]

    if not args.command:
        print("Error: No command specified to run", file=sys.stderr)
        return 1

    if len(args.servers) != len(args.ports):
        print("Error: Number of --server and --port arguments must match", file=sys.stderr)
        return 1

    out_target = None if args.verbose else subprocess.DEVNULL
    server_processes = []

    try:
        for i, (cmd, port) in enumerate(zip(args.servers, args.ports)):
            print(f"Starting server {i+1}/{len(args.servers)}: {cmd}")
            process = subprocess.Popen(
                cmd,
                shell=True,
                stdout=out_target,
                stderr=out_target,
                start_new_session=(os.name == "posix"),
            )
            server_processes.append(process)

            print(f"Waiting for server on port {port}...")
            if not is_server_ready(port, timeout=args.timeout, process=process):
                if process.poll() is not None:
                    raise RuntimeError(f"Server exited early with code {process.returncode} before opening port {port}")
                raise RuntimeError(f"Server failed to start on port {port} within {args.timeout}s")

            print(f"Server ready on port {port}")

        print(f"\nAll {len(server_processes)} server(s) ready")
        print(f"Running: {' '.join(args.command)}\n")
        result = subprocess.run(args.command)
        return result.returncode

    finally:
        print(f"\nStopping {len(server_processes)} server(s)...")
        for i, process in enumerate(server_processes):
            _stop_process(process)
            print(f"Server {i+1} stopped")
        print("All servers stopped")


if __name__ == "__main__":
    sys.exit(main())
