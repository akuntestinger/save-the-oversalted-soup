"""Save the Oversalted Soup: write the rescue plan to entry.txt."""

import os
import stat
import tempfile
from pathlib import Path

ENTRY = """1. Ladle out one-third of the broth only, about 4 cups, into a heatproof bowl, leaving the vegetables in the pot. Refrigerate once cool for tomorrow's diluted stock.
2. Add 4 cups hot water. Stir and simmer 3 minutes, then taste.
3. Still too salty? Swap another 1 cup broth for 1 cup hot water, simmer 2 minutes, and repeat once more if needed.
4. Stir in 1 tablespoon lemon juice or vinegar, 1 teaspoon olive oil, black pepper, and chopped parsley if you have it. Simmer 1 minute and serve.
Why it works: replacing salty broth with water truly lowers the salt in every spoonful, while lemon and herbs restore brightness."""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    # Write atomically: a crash mid-write must not leave a truncated entry.txt.
    fd, tmp_name = tempfile.mkstemp(
        dir=output_dir, prefix=".entry-", suffix=".tmp"
    )
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as tmp_file:
            tmp_file.write(ENTRY + "\n")
            tmp_file.flush()
            os.fsync(tmp_file.fileno())
        os.chmod(tmp_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        os.replace(tmp_path, entry_path)
    except BaseException:
        tmp_path.unlink(missing_ok=True)
        raise


if __name__ == "__main__":
    main()
