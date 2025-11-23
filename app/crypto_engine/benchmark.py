from concurrent.futures import ProcessPoolExecutor, as_completed
from time import perf_counter

from .aes_engine import AESEngine


def _encrypt_task(args):
    key, data = args
    engine = AESEngine(key)
    # We only care about speed, not result
    _nonce, ciphertext = engine.encrypt(data)
    return len(ciphertext)


def run_benchmark(key: bytes, n: int = 1000, workers: int = 4, payload_size: int = 1024):
    """
    Parallel encryption benchmark using multiprocessing.
    Returns timing metrics.
    """
    data = b"a" * payload_size

    start = perf_counter()
    with ProcessPoolExecutor(max_workers=workers) as executor:
        futures = [executor.submit(_encrypt_task, (key, data)) for _ in range(n)]
        for f in as_completed(futures):
            _ = f.result()
    duration = perf_counter() - start

    return {
        "total_operations": n,
        "total_seconds": duration,
        "ops_per_second": n / duration if duration > 0 else None,
        "avg_ms_per_op": (duration / n) * 1000 if n > 0 else None,
        "workers": workers,
        "payload_size": payload_size,
    }
