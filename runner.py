"""Generic batch runner: python runner.py <ticket>

Needs env BATCH_BUCKET and credentials from the standard boto3 chain.
Console output is limited to fixed status lines; everything a job prints goes to a file."""
import hashlib
import json
import logging
import os
import platform
import re
import shutil
import signal
import subprocess
import sys
import tarfile
import tempfile
import time
import warnings
from datetime import datetime, timezone

EXIT_USAGE, EXIT_ERROR, EXIT_DIGEST, EXIT_UNSAFE, EXIT_TIMEOUT = 2, 1, 3, 4, 124
TICKET_RE = re.compile(r"[0-9a-f]{32}")


class BundleMismatch(Exception):
    pass


class UnsafeBundle(Exception):
    pass


def say(ticket, text):
    print(f"ticket {ticket[:8]}: {text}", flush=True)


def safe_parts(name):
    """split a relative path into parts; refuse anything that could leave the target directory"""
    norm = name.replace("\\", "/")
    parts = [p for p in norm.split("/") if p not in ("", ".")]
    if norm.startswith("/") or ".." in parts or any(":" in p or "\0" in p for p in parts):
        raise UnsafeBundle()
    return parts


def safe_extract(archive, dest):
    with tarfile.open(archive, "r:gz") as tar:
        members = tar.getmembers()
        for m in members:                                   # validate everything before writing anything
            if not (m.isreg() or m.isdir()):                # links, devices, fifos
                raise UnsafeBundle()
            safe_parts(m.name)
        for m in members:
            parts = safe_parts(m.name)
            if not parts:
                continue
            target = os.path.join(dest, *parts)
            if m.isdir():
                os.makedirs(target, exist_ok=True)
                continue
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with tar.extractfile(m) as src, open(target, "wb") as out:
                shutil.copyfileobj(src, out)


def kill_tree(proc):
    try:
        if os.name == "nt":
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], stdin=subprocess.DEVNULL,
                           capture_output=True, encoding="utf-8", errors="replace")
        else:
            os.killpg(proc.pid, signal.SIGKILL)             # the job leads its own process group
    except OSError:
        pass


def run_job(entry, job_dir, out_dir, env, timeout_s):
    with open(os.path.join(out_dir, "job.log"), "ab") as log:
        proc = subprocess.Popen([sys.executable, entry], cwd=job_dir, env=env, stdin=subprocess.DEVNULL,
                                stdout=log, stderr=subprocess.STDOUT, start_new_session=(os.name != "nt"),
                                encoding="utf-8", errors="replace")
        try:
            rc, timed_out = proc.wait(timeout=timeout_s), False
        except subprocess.TimeoutExpired:
            kill_tree(proc)
            proc.wait()
            rc, timed_out = EXIT_TIMEOUT, True
        finally:
            if proc.poll() is None or os.name != "nt":      # also reap stragglers left in the group
                kill_tree(proc)
    if rc < 0:
        rc = 128 - rc                                       # killed by a signal
    return rc, timed_out


def put_status(s3, bucket, ticket, rc, seconds, timed_out, shard, n_shards):
    body = json.dumps({"rc": rc, "seconds": round(seconds, 2), "timed_out": timed_out,
                       "shard": shard, "n_shards": n_shards})
    s3.put_object(Bucket=bucket, Key=f"jobs/done/{ticket}/status.json", Body=body.encode("utf-8"))


def process(ticket, work):
    import boto3
    bucket = os.environ["BATCH_BUCKET"]
    s3 = boto3.client("s3")
    queued = f"jobs/queued/{ticket}"
    started_key = f"jobs/running/{ticket}/started.json"

    manifest = json.loads(s3.get_object(Bucket=bucket, Key=f"{queued}/manifest.json")["Body"].read())
    archive = os.path.join(work, "bundle.tar.gz")
    s3.download_file(bucket, f"{queued}/bundle.tar.gz", archive)
    say(ticket, "fetched")

    shard, n_shards = int(manifest.get("shard", 0)), int(manifest.get("n_shards", 1))
    timeout_s = float(manifest["timeout_s"])
    job_dir = os.path.join(work, "job")
    out_dir = os.path.join(job_dir, "out")
    try:
        digest = hashlib.sha256()
        with open(archive, "rb") as f:
            for block in iter(lambda: f.read(1 << 20), b""):
                digest.update(block)
        if digest.hexdigest() != manifest["bundle_sha256"]:
            raise BundleMismatch()
        os.makedirs(job_dir)
        safe_extract(archive, job_dir)
        entry = os.path.join(*safe_parts(manifest.get("entry", "run_sweep.py")))
    except (BundleMismatch, UnsafeBundle) as exc:
        code = EXIT_DIGEST if isinstance(exc, BundleMismatch) else EXIT_UNSAFE
        put_status(s3, bucket, ticket, code, 0.0, False, shard, n_shards)
        say(ticket, f"error {type(exc).__name__}")
        return code

    s3.put_object(Bucket=bucket, Key=started_key, Body=json.dumps(
        {"utc": datetime.now(timezone.utc).isoformat(), "platform": platform.platform()}).encode("utf-8"))
    try:
        os.makedirs(out_dir, exist_ok=True)
        env = dict(os.environ)
        env.update(JOB_SHARD=str(shard), JOB_N_SHARDS=str(n_shards), JOB_DEADLINE_TS=str(int(time.time() + timeout_s)),
                   JOB_OUT=out_dir, BATCH_BUCKET=bucket, PYTHONIOENCODING="utf-8", PYTHONUNBUFFERED="1")
        say(ticket, "started")
        t0 = time.monotonic()
        rc, timed_out = run_job(entry, job_dir, out_dir, env, timeout_s)
        seconds = time.monotonic() - t0
        say(ticket, f"finished rc={rc}")

        count = 0
        for base, _, files in os.walk(out_dir):
            for name in files:
                path = os.path.join(base, name)
                rel = os.path.relpath(path, out_dir).replace(os.sep, "/")
                if os.path.islink(path) or rel == "status.json":
                    continue
                s3.upload_file(path, bucket, f"jobs/done/{ticket}/{rel}")
                count += 1
        put_status(s3, bucket, ticket, rc, seconds, timed_out, shard, n_shards)     # last: marks completion
        say(ticket, f"uploaded {count + 1} files")
        return rc
    finally:
        s3.delete_object(Bucket=bucket, Key=started_key)


def main(argv):
    if len(argv) != 2 or not TICKET_RE.fullmatch(argv[1]):
        return EXIT_USAGE
    ticket = argv[1]
    warnings.filterwarnings("ignore")
    logging.disable(logging.CRITICAL)
    work = None
    try:
        work = tempfile.mkdtemp(prefix="job-")
        return process(ticket, work)
    except BaseException as exc:                            # never print a message or a traceback
        say(ticket, f"error {type(exc).__name__}")
        return EXIT_ERROR
    finally:
        if work:
            shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
