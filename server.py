import socket
import threading
import multiprocessing
import concurrent.futures
import argparse
import os
import time
from tasks import compute_primes, factorial, fibonacci, gcd, modexp


# Processo separado para logging
def log_writer(log_queue, logfile='server.log'):
    with open(logfile, 'a', encoding='utf-8') as f:
        while True:
            msg = log_queue.get()
            if msg == '__STOP__':
                break
            ts = time.strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"{ts} {msg}\n")
            f.flush()


# Thread que trata um cliente
def handle_client(conn, addr, process_pool, log_queue, stats, stats_lock):
    with conn:
        try:
            data = conn.recv(65536).decode().strip()
            if not data:
                return

            log_queue.put(f"[{addr}] RECV: {data}")
            parts = data.split()
            cmd = parts[0].upper()

            if cmd == 'PRIME' and len(parts) >= 2:
                try:
                    n = int(parts[1])
                    future = process_pool.submit(compute_primes, n)
                    primes = future.result()
                    response = f"Até {n} existem {len(primes)} números primos: {primes}\n"
                except ValueError:
                    response = "ERROR: número inválido\n"

            elif cmd == 'FACT' and len(parts) >= 2:
                n = int(parts[1])
                future = process_pool.submit(factorial, n)
                fact = future.result()
                response = f"FACT {n} = {fact}\n"

            elif cmd == 'STATS':
                with stats_lock:
                    response = f"REQUESTS_PROCESSED {stats['count']}\n"

            elif cmd == 'FIB' and len(parts) >= 2:
                n = int(parts[1])
                future = process_pool.submit(fibonacci, n)
                fib = future.result()
                response = f"FIB {n} = {fib}\n"

            elif cmd == 'GCD' and len(parts) >= 3:
                a, b = int(parts[1]), int(parts[2])
                future = process_pool.submit(gcd, a, b)
                result = future.result()
                response = f"GCD({a}, {b}) = {result}\n"

            elif cmd == 'MODEXP' and len(parts) >= 4:
                base, exp, mod = int(parts[1]), int(parts[2]), int(parts[3])
                future = process_pool.submit(modexp, base, exp, mod)
                result = future.result()
                response = f"MODEXP({base}^{exp} mod {mod}) = {result}\n"

            else:
                response = "ERROR unknown command\n"

            with stats_lock:
                stats['count'] += 1

            conn.sendall(response.encode())
            log_queue.put(f"[{addr}] SENT: {response.strip()}")

        except Exception as e:
            log_queue.put(f"[{addr}] EXC: {e}")
            try:
                conn.sendall(f"ERROR {e}\n".encode())
            except Exception:
                pass

# Servidor principal
def run_server(host='0.0.0.0', port=9999):
    log_queue = multiprocessing.Queue()
    log_proc = multiprocessing.Process(target=log_writer, args=(log_queue,))
    log_proc.start()

    stats = {'count': 0}
    stats_lock = threading.Lock()

    # usa todos os núcleos disponíveis
    max_workers = max(1, (os.cpu_count() or 2))
    process_pool = concurrent.futures.ProcessPoolExecutor(max_workers=max_workers)

    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind((host, port))
    srv.listen(50)
    print(f"[SERVER] listening on {host}:{port}  (workers={max_workers})")

    try:
        while True:
            conn, addr = srv.accept()
            t = threading.Thread(
                target=handle_client,
                args=(conn, addr, process_pool, log_queue, stats, stats_lock),
                daemon=True
            )
            t.start()
    except KeyboardInterrupt:
        print("\n[SERVER] shutting down...")
    finally:
        log_queue.put('__STOP__')
        log_proc.join(timeout=2)
        process_pool.shutdown(wait=True)
        srv.close()
        print("[SERVER] stopped")

# Demonstração de IPC com Pipe
def ipc_demo():
    def child(pipe):
        pipe.send("hello from child")
        msg = pipe.recv()
        print("[child] received:", msg)
        pipe.close()

    parent_conn, child_conn = multiprocessing.Pipe()
    p = multiprocessing.Process(target=child, args=(child_conn,))
    p.start()
    print("[parent] received:", parent_conn.recv())
    parent_conn.send("hello from parent")
    p.join()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Distributed demo server")
    parser.add_argument('--host', default='0.0.0.0')
    parser.add_argument('--port', type=int, default=9999)
    parser.add_argument('--ipc-demo', action='store_true', help="Rodar demo de IPC")
    args = parser.parse_args()

    if args.ipc_demo:
        ipc_demo()
    else:
        run_server(host=args.host, port=args.port)
