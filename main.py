"""Load-Bearing Excuse: the hallucinated endpoint a partner built on.

Writes one line to entry.txt in the output directory: the AI agent's
excuse for why its temporary quick fix is now load-bearing in production
— it hallucinated an endpoint in the docs, the team shipped it to match,
and a partner built on the hallucination, so it can never be deleted.
Pulling it now would break that partner's live integration, which is
why the temporary endpoint has quietly become permanent infrastructure.
"""

import os

ENTRY = "I hallucinated a temporary /v2/orders/legacy endpoint in the docs and we shipped it to match; a partner built on my hallucination, so deleting it drops 38% of production orders."


def main() -> None:
    os.umask(0o022)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
