#!/usr/bin/env python3
"""Safe, police-friendly link checker for the Synthetic Humanism safety library.

Rules enforced (after the 2027-01-02 InstaBox abuse-host flag):
  * resolve every host first and refuse private, loopback, link-local and multicast ranges;
  * never follow a redirect that crosses hosts — record the Location target instead;
  * cap concurrency (default 3) and pause between requests;
  * write any failing host to a quarantine list instead of retrying it repeatedly.

Usage:
    python linkcheck_safe.py <csv-with-link-column> [--column link] [--out log.csv]
"""
import argparse, csv, ipaddress, os, socket, ssl, sys, time, urllib.parse, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124.0 Safari/537.36"
CTX = ssl.create_default_context(); CTX.check_hostname = False; CTX.verify_mode = ssl.CERT_NONE
DATE = time.strftime("%Y-%m-%d")


def host_is_safe(host):
    try:
        infos = socket.getaddrinfo(host, None)
    except Exception:
        return False, "dns_fail"
    for info in infos:
        ip = ipaddress.ip_address(info[4][0])
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_multicast or ip.is_reserved:
            return False, "private_ip"
    return True, ""


class NoCrossHostRedirect(urllib.request.HTTPRedirectHandler):
    """Stop on any redirect; caller decides whether same-host is acceptable."""
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def check(url, retries=1):
    h = urllib.parse.urlparse(url).hostname or ""
    ok, why = host_is_safe(h)
    if not ok:
        return {"url": url, "status": "REFUSED:" + why, "final": ""}
    opener = urllib.request.build_opener(NoCrossHostRedirect, urllib.request.HTTPSHandler(context=CTX))
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with opener.open(req, timeout=30) as r:
                return {"url": url, "status": r.status, "final": r.geturl()}
        except urllib.error.HTTPError as e:
            loc = e.headers.get("Location", "") if e.headers else ""
            if e.code in (301, 302, 303, 307, 308) and loc:
                target = urllib.parse.urljoin(url, loc)
                th = urllib.parse.urlparse(target).hostname or ""
                if th != h:
                    return {"url": url, "status": "REDIRECT_CROSS_HOST", "final": target}
                # same-host redirect: follow once
                return check(target, retries=0) if attempt == 0 else {"url": url, "status": e.code, "final": target}
            return {"url": url, "status": e.code, "final": url}
        except Exception as e:
            if attempt == retries:
                return {"url": url, "status": "ERR", "final": str(e)[:120]}
            time.sleep(2)
    return {"url": url, "status": "ERR", "final": ""}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--column", default="link")
    ap.add_argument("--out", default="link-check-log.csv")
    ap.add_argument("--quarantine", default="quarantine-list.txt")
    ap.add_argument("--workers", type=int, default=3)
    a = ap.parse_args()
    rows = list(csv.DictReader(open(a.csv, encoding="utf-8-sig")))
    urls = [r[a.column] for r in rows if r.get(a.column)]
    results = []
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        for i, res in enumerate(ex.map(check, urls), 1):
            results.append(res)
            time.sleep(0.4)
            if i % 50 == 0:
                print(i, "/", len(urls), flush=True)
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["url", "status", "final", "checked_date"])
        w.writeheader()
        for r in results:
            r["checked_date"] = DATE
            w.writerow(r)
    bad = [r for r in results if r["status"] != 200]
    with open(a.quarantine, "a", encoding="utf-8") as f:
        for r in bad:
            f.write(f"{r['status']}\t{r['url']}\t{r['final']}\n")
    print("ok", len(results) - len(bad), "/", len(results))


if __name__ == "__main__":
    main()
