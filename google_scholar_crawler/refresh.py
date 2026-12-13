"""Update only the stats branch from a local connection or a saved Scholar page."""
import argparse
from datetime import datetime, timezone
from pathlib import Path
import subprocess
import tempfile

import main as crawler


BRANCH = "google-scholar-stats"
ROOT = Path(__file__).resolve().parents[1]


def read_profile(html):
    if not html:
        return crawler._refresh()
    data, more = crawler._parse_profile(html.read_text(encoding="utf-8-sig"))
    if more or not data["publications"]:
        raise ValueError("Expand all articles in Scholar before saving the page.")
    saved = datetime.fromtimestamp(html.stat().st_mtime, timezone.utc)
    if saved > datetime.now(timezone.utc):
        raise ValueError("File timestamp is in the future.")
    data["updated"] = saved.strftime("%Y-%m-%d %H:%M:%S")
    return data


def publish(data, remote):
    with tempfile.TemporaryDirectory() as directory:
        work = Path(directory)

        def git(*args):
            subprocess.run(["git", *args], cwd=work, check=True)

        git("clone", "--depth=1", "--single-branch", "--branch", BRANCH, remote, ".")
        previous = crawler._load_existing_data(work)
        if previous["scholar_id"] != data["scholar_id"]:
            raise ValueError("Unexpected Scholar profile.")
        if data["updated"] <= previous["updated"]:
            raise ValueError("The published snapshot is already as recent or newer.")
        if len(data["publications"]) < len(previous["publications"]):
            raise ValueError("Fewer papers than last time. Check that all articles are visible.")
        crawler._write_results(data, work)
        git("add", "gs_data.json", "gs_data_shieldsio.json")
        git("-c", "user.name=Citation updater", "-c", "user.email=lkq1220@users.noreply.github.com",
            "commit", "-m", "Refresh Scholar citations from local profile")
        git("push", "origin", "HEAD:" + BRANCH)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", nargs="?", type=Path)
    parser.add_argument("--publish", action="store_true")
    args = parser.parse_args()
    try:
        data = read_profile(args.html)
        print(f"{data['citedby']} citations, {len(data['publications'])} papers, {data['updated']} UTC")
        if args.publish:
            remote = subprocess.check_output(["git", "remote", "get-url", "origin"],
                                             cwd=ROOT, text=True).strip()
            publish(data, remote)
            print("Published to google-scholar-stats.")
        else:
            crawler._write_results(data, crawler.RESULTS_DIR)
            print("Local preview only. Use --publish to update the site.")
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as error:
        raise SystemExit(f"Update failed: {error}")
