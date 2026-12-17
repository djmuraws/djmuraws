#!/usr/bin/env python3
"""Acquire the two allowlisted USGS historical maps; no third-party scans."""
import datetime, hashlib, json, pathlib, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent / "originals"
BASE = "https://prd-tnm.s3.amazonaws.com/StagedProducts/Maps/HistoricalTopo/PDF/MI/24000/"
SOURCES = {"MAP-001": BASE + "MI_Bay%20City_275619_1967_24000_geo.pdf",
           "MAP-002": BASE + "MI_Bay%20City_275620_1967_24000_geo.pdf"}
RIGHTS = "https://www.usgs.gov/faqs/are-usgs-topographic-maps-copyrighted"
def main():
    ROOT.mkdir(exist_ok=True)
    failed = []
    for sid, url in SOURCES.items():
        path = ROOT / (sid + ".pdf")
        receipt = ROOT / (sid + ".json")
        try:
            if path.exists() or receipt.exists():
                if not path.exists() or not receipt.exists():
                    raise ValueError("Partial acquisition exists; inspect before replacing")
                record = json.loads(receipt.read_text())
                if hashlib.sha256(path.read_bytes()).hexdigest() != record["sha256"]:
                    raise ValueError("Existing file does not match receipt")
                print(sid, "existing verified hash")
                continue
            with urllib.request.urlopen(url, timeout=60) as response:
                data = response.read(50_000_001)
                final_url = response.geturl()
            if not data.startswith(b"%PDF-") or len(data) > 50_000_000:
                raise ValueError("Unexpected response format or size")
            record = {"source_id": sid, "download_url": url, "resolved_url": final_url,
                      "retrieved_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                      "sha256": hashlib.sha256(data).hexdigest(), "byte_size": len(data),
                      "mime_type": "application/pdf", "rights_evidence_url": RIGHTS,
                      "status": "acquired; review map collar and credits before redistribution",
                      "archive_path": path.name}
            path.write_bytes(data)
            receipt.write_text(json.dumps(record, indent=2) + "\n")
            print(sid, record["sha256"])
        except Exception as exc:
            print(sid, "FAILED", exc)
            failed.append(sid)
    return int(bool(failed))
if __name__ == "__main__":
    raise SystemExit(main())
