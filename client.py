import socket
import argparse

def run_client(host='127.0.0.1', port=9999, cmd=None, interactive=False):
    def send_and_receive(cmd_text):
        s = socket.create_connection((host, port), timeout=10)
        s.sendall(cmd_text.encode())
        resp = s.recv(65536).decode()
        s.close()
        return resp

    if interactive:
        print(f"Conectado a {host}:{port}. Digite comandos (PRIME <n>, FACT <n>, STATS, EXIT). Ctrl+D/Ctrl+Z para sair.")
        try:
            while True:
                line = input("> ").strip()
                if not line:
                    continue
                if line.upper() == "EXIT":
                    print("[CLIENT] bye")
                    break
                print(send_and_receive(line))
        except (EOFError, KeyboardInterrupt):
            print("\n[CLIENT] bye")
    else:
        if cmd is None:
            raise ValueError("Use --cmd ou --interactive")
        print(send_and_receive(cmd))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Distributed demo client")
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=9999)
    parser.add_argument('--cmd', default=None)
    parser.add_argument('--interactive', action='store_true')
    args = parser.parse_args()

    run_client(host=args.host, port=args.port, cmd=args.cmd, interactive=args.interactive)
