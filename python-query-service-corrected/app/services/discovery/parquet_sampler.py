"""Bounded Common Crawl columnar-index sample.

Reads only the `url_host_registered_domain` column from a few row groups of a
few Parquet files, so it is cheap but incomplete (it can miss domains).
"""
import gzip
import logging
import httpx
from app.core.config import Settings

log = logging.getLogger(__name__)
BASE = "https://data.commoncrawl.org/"


def _parquet_urls(settings: Settings) -> list[str]:
    paths_url = f"{BASE}crawl-data/{settings.cc_crawl_id}/cc-index-table.paths.gz"
    r = httpx.get(paths_url, timeout=30, follow_redirects=True)
    r.raise_for_status()
    lines = gzip.decompress(r.content).decode().splitlines()
    files = [l for l in lines if "subset=warc" in l and l.endswith(".parquet")]
    return [BASE + p for p in files[: settings.parquet_max_files]]


def sample_domains(keywords: list[str], settings: Settings) -> list[str]:
    """Blocking; call via run_in_threadpool."""
    import fsspec
    import pyarrow.parquet as pq

    kws = [k.replace(" ", "") for k in keywords if len(k) > 2]
    if not kws:
        return []
    found: dict[str, int] = {}
    fs = fsspec.filesystem("https")
    for url in _parquet_urls(settings):
        try:
            with fs.open(url, "rb") as fh:
                pf = pq.ParquetFile(fh)
                n = min(pf.num_row_groups, settings.parquet_max_row_groups_per_file)
                for rg in range(n):
                    col = pf.read_row_group(
                        rg, columns=["url_host_registered_domain"]
                    ).column(0).to_pylist()
                    for d in set(filter(None, col)):
                        low = d.lower()
                        if any(k in low for k in kws):
                            found[d] = found.get(d, 0) + 1
        except Exception as e:  # network/format issues -> degrade gracefully
            log.warning("parquet sample failed for %s: %s", url, e)
    # shortest names first: usually closer to the keyword itself
    return sorted(found, key=lambda d: (len(d), d))
