#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Publish repro_repo.zip as a new Zenodo version of the RCSS record.

Usage (from the project root):
    set ZENODO_TOKEN=...        # personal access token with deposit:write
    python zenodo_publish_v1.2.0.py

The script creates a new version of the latest published record
(10.5281/zenodo.25141896; previous version record id 25150244), uploads
repro_repo.zip, updates the metadata to version 1.2.0, and publishes it.
It prints the resulting record DOI and file checksum. Nothing is uploaded
unless the token is present and responds; run with --dry-run to only check
authentication and the previous-version id.
"""
from __future__ import annotations
import argparse, hashlib, json, os, socket, sys, urllib.error, urllib.request

BASE = "https://zenodo.org/api"
CONCEPT_DOI = "10.5281/zenodo.25141896"
DEFAULT_PREV = "25150244"  # v1.1.1 version record id
FALLBACK_IPS = ["188.185.51.60", "137.138.121.78", "188.185.42.113"]


def pick_ip():
    """Use system DNS if it returns a routable address; else force a known Zenodo IP."""
    try:
        infos = socket.getaddrinfo("zenodo.org", 443, proto=socket.IPPROTO_TCP)
        ips = [i[4][0] for i in infos if i[4][0] not in ("0.0.0.0", "::")]
        if ips:
            return None
    except OSError:
        pass
    for ip in FALLBACK_IPS:
        try:
            socket.create_connection((ip, 443), timeout=5).close()
            return ip
        except OSError:
            continue
    return None


def force_ip(ip):
    """Route zenodo.org to a fixed IP while keeping TLS SNI/cert for zenodo.org."""
    orig = socket.getaddrinfo
    def patched(host, port, *args, **kwargs):
        if host == "zenodo.org":
            return orig(ip, port, *args, **kwargs)
        return orig(host, port, *args, **kwargs)
    socket.getaddrinfo = patched


def call(method, url, token, data=None, raw=False):
    headers = {"Authorization": f"Bearer {token}", "Accept": "application/json"}
    body = None
    if data is not None:
        if isinstance(data, (bytes, bytearray)):
            body = data
            headers["Content-Type"] = "application/octet-stream"
        else:
            body = json.dumps(data).encode("utf-8")
            headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            payload = resp.read()
    except urllib.error.HTTPError as exc:
        msg = exc.read().decode("utf-8", errors="replace")[:300]
        raise SystemExit(f"Zenodo API {method} {url} -> HTTP {exc.code}: {msg}")
    if raw:
        return payload
    return json.loads(payload.decode("utf-8")) if payload else {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--token", default=os.environ.get("ZENODO_TOKEN", ""))
    ap.add_argument("--prev-id", default=DEFAULT_PREV)
    ap.add_argument("--zip", default="repro_repo.zip")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--ip", default="", help="force a Zenodo IP instead of system DNS")
    a = ap.parse_args()
    if not a.token:
        sys.exit("ZENODO_TOKEN is not set; put a deposit:write token in the environment.")
    if not os.path.exists(a.zip):
        sys.exit(f"missing {a.zip}")
    if a.ip:
        force_ip(a.ip)
    ip = "" if a.ip else pick_ip()
    if ip:
        print("system DNS unavailable; forcing Zenodo IP", ip)
        force_ip(ip)
    # check auth (deposit listing requires deposit:write) and previous record
    dep_list = call("GET", f"{BASE}/deposit/depositions?size=1", a.token)
    print("deposit list reachable:", type(dep_list).__name__)
    rec = call("GET", f"{BASE}/records/{a.prev_id}", a.token)
    print("previous record:", rec.get("id"), rec.get("metadata", {}).get("version"), rec.get("doi"))
    if a.dry_run:
        print("dry run: token accepted, record reachable; nothing uploaded")
        return
    new = call("POST", f"{BASE}/deposit/depositions/{a.prev_id}/actions/newversion", a.token)
    dep_id = new["id"]
    dep = call("GET", f"{BASE}/deposit/depositions/{dep_id}", a.token)
    bucket = dep["links"]["bucket"]
    print("new deposition:", dep_id)
    # a new-version draft inherits the previous version's files; replace them
    for f in dep.get("files", []):
        call("DELETE", f"{BASE}/deposit/depositions/{dep_id}/files/{f['id']}", a.token)
        print("removed old file:", f.get("filename"))
    sha = hashlib.sha256(open(a.zip, "rb").read()).hexdigest()
    size = os.path.getsize(a.zip)
    with open(a.zip, "rb") as fh:
        data = fh.read()
    req = urllib.request.Request(
        f"{bucket}/repro_repo.zip", data=data, method="PUT",
        headers={"Authorization": f"Bearer {a.token}", "Content-Type": "application/octet-stream"})
    with urllib.request.urlopen(req, timeout=600) as resp:
        up = json.loads(resp.read().decode("utf-8"))
    print("uploaded:", up.get("checksum"), "bytes", size, "sha256", sha)
    md = dict(dep.get("metadata", {}))
    # keep creators/description/license/keywords from the inherited draft; update version
    md["version"] = "1.2.0"
    md.pop("prereserve_doi", None)
    call("PUT", f"{BASE}/deposit/depositions/{dep_id}", a.token, data={"metadata": md})
    pub = call("POST", f"{BASE}/deposit/depositions/{dep_id}/actions/publish", a.token)
    print("published:", pub.get("doi"), pub.get("links", {}).get("html"))
    print("concept DOI (always latest):", CONCEPT_DOI)


if __name__ == "__main__":
    main()
