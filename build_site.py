import html
import os
import re
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "_site"
EMAIL_PATTERN = re.compile(
    r"^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@"
    r"(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+"
    r"[A-Za-z]{2,63}$"
)
TEMPLATES = ("index.html", "support.html", "privacy.html", "terms.html")
STATIC_FILES = ("styles.css", "favicon.svg", ".nojekyll")


def get_support_email() -> str:
    email = os.getenv("MELOREZON_SUPPORT_EMAIL", "").strip()
    if not EMAIL_PATTERN.fullmatch(email):
        raise SystemExit(
            "Set MELOREZON_SUPPORT_EMAIL to a valid public email address "
            "in GitHub Actions Variables."
        )
    return email


def main() -> None:
    support_email = html.escape(get_support_email(), quote=True)

    OUTPUT.mkdir(exist_ok=True)
    for template_name in TEMPLATES:
        source = (ROOT / template_name).read_text(encoding="utf-8")
        rendered = source.replace("{{MELOREZON_SUPPORT_EMAIL}}", support_email)
        if re.search(r"\{\{MELOREZON_[A-Z_]+\}\}", rendered):
            raise SystemExit(f"Unresolved template variable in {template_name}.")
        (OUTPUT / template_name).write_text(rendered, encoding="utf-8")

    for file_name in STATIC_FILES:
        shutil.copyfile(ROOT / file_name, OUTPUT / file_name)

    print(f"Built static site in {OUTPUT}")


if __name__ == "__main__":
    main()
