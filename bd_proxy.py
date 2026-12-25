"""Free Bangladeshi proxies for stores that block Kaggle's IP addresses.

Source of truth: GroceryGOD-code/bd_proxy.py; godkit/sync.py copies it into the Foodi repos.
These proxies belong to strangers. TLS certificate checking must stay ON for every request sent through them:
it is the only thing that stops the proxy owner from reading tokens or changing prices.
"""
import asyncio
import random
import re
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

LIST_URL = 'https://raw.githubusercontent.com/hproxy-com/free-proxy-list/main/by-country/BD.txt'


def candidates():
    with urllib.request.urlopen(LIST_URL, timeout=20) as r:
        text = r.read().decode('utf-8', 'ignore')
    found = list(dict.fromkeys(re.findall(r'\b(\d{1,3}(?:\.\d{1,3}){3}:\d{2,5})\b', text)))
    random.shuffle(found)
    return found


async def _handshake(addr, host, port=443):
    """'http' or 'socks5h' if the proxy opens a tunnel to host, else None. Sends nothing else."""
    ip, prt = addr.split(':')
    for kind in ('http', 'socks5h'):
        w = None
        try:
            r, w = await asyncio.wait_for(asyncio.open_connection(ip, int(prt)), 5)
            if kind == 'http':
                w.write(f'CONNECT {host}:{port} HTTP/1.1\r\nHost: {host}:{port}\r\n\r\n'.encode())
                if b' 200' in await asyncio.wait_for(r.readline(), 8):
                    return kind
            else:
                w.write(b'\x05\x01\x00')
                if await asyncio.wait_for(r.readexactly(2), 5) == b'\x05\x00':
                    return kind
        except (OSError, asyncio.TimeoutError, asyncio.IncompleteReadError, ValueError):
            if w is None:
                return None  # port closed: no point trying the other protocol
        finally:
            if w is not None:
                w.close()
    return None


def _open_tunnels(addrs, host):
    async def run():
        gate = asyncio.Semaphore(100)

        async def one(a):
            async with gate:
                return a, await _handshake(a, host)
        return await asyncio.gather(*[one(a) for a in addrs])
    # Own thread: the caller may already be inside an event loop
    with ThreadPoolExecutor(1) as ex:
        return [f'{k}://{a}' for a, k in ex.submit(lambda: asyncio.run(run())).result() if k]


def pick(host, test, want=4, budget=90, log=print):
    """Working proxies for host, fastest first. test(proxy_url) makes one real request and returns True if the answer is good."""
    t0 = time.monotonic()
    try:
        addrs = candidates()
    except Exception as e:
        log(f'[bd-proxy] could not fetch the proxy list: {type(e).__name__}: {e}')
        return []
    tunnels = _open_tunnels(addrs, host)

    def timed(p):
        s = time.monotonic()
        return (time.monotonic() - s, p) if test(p) else None
    good, ex = [], ThreadPoolExecutor(20)
    jobs = [ex.submit(timed, p) for p in tunnels]
    try:
        for j in as_completed(jobs, timeout=max(5, budget - (time.monotonic() - t0))):
            try:
                if j.result():
                    good.append(j.result())
            except Exception:
                pass
            if len(good) >= want:
                break
    except TimeoutError:
        pass
    ex.shutdown(wait=False, cancel_futures=True)
    log(f'[bd-proxy] {host}: {len(addrs)} listed, {len(tunnels)} accept connections, {len(good)} work '
        f'({time.monotonic() - t0:.0f}s): {", ".join(f"{p} {s:.1f}s" for s, p in sorted(good)) or "none"}')
    return [p for _, p in sorted(good)]
