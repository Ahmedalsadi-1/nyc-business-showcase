"""Find a site and pair it with its local pitch kit in KronOS."""
import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
BASE = "https://ahmedalsadi-1.github.io/nyc-business-showcase/sites/"


def catalog(root):
    for site in sorted((root / "sites").iterdir()):
        kit = root / "pitch-kits" / (site.name + ".md")
        if (site / "index.html").is_file() and kit.is_file() and not kit.is_symlink():
            yield site.name, kit


def main(root=ROOT, argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('query', help="name, slug or part of a name")
    parser.add_argument('--open', action='store_true', help="open one matching pair with wsh")
    args = parser.parse_args(argv)
    needle = '-'.join(args.query.lower().split())
    choices = dict(catalog(root))
    matches = [needle] if needle in choices else [s for s in choices if needle in s]
    if not matches:
        print("No matching site with a pitch kit.", file=sys.stderr)
        return 1
    if len(matches) != 1:
        print(*matches, sep="\n")
        if args.open:
            parser.error("Use one exact slug to open a pair")
        return 0
    slug = matches[0]
    url = BASE + slug + "/"
    kit = str(choices[slug])
    print(url, kit, sep="\n", flush=True)
    if args.open:
        for request in (["web", "open", url], ["view", kit]):
            try:
                subprocess.run(["wsh", *request], check=True, timeout=15)
            except (OSError, subprocess.SubprocessError) as err:
                print(f"Workspace request failed ({err}). Use the paths printed above.", file=sys.stderr)
                return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
