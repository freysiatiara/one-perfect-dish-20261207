"""Write the One Perfect Dish recipe entry to entry.txt.

Stdlib only, fully deterministic. The output path resolves in this
order: the ENTRY_OUTPUT environment variable, then OUTPUT_DIR /
MAKEFUN_OUTPUT_DIR joined with ``entry.txt``, then
``/output/entry.txt`` when that directory exists, then ``entry.txt``
in the current working directory.
"""

import os

RECIPE = (
    "RENDANG DAGING SAPI PADANG\n"
    "\n"
    "Bahan (4 porsi): 500 g daging sapi sengkel, potong 4 cm; 500 ml santan "
    "kental dari 1 butir kelapa; 2 lembar daun kunyit, simpulkan; 3 lembar "
    "daun jeruk; 1 batang serai, memarkan; 1 ruas lengkuas, memarkan; 1 sdm "
    "asam kandis; garam secukupnya.\n"
    "\n"
    "Bumbu halus: 8 cabai merah keriting, 6 bawang merah, 4 bawang putih, "
    "3 cm jahe, 3 cm kunyit, 1 sdt ketumbar sangrai, 1/2 sdt jintan.\n"
    "\n"
    "Cara: Tumis bumbu halus dengan sedikit minyak sampai harum dan "
    "berminyak, 5 menit di api sedang. Masukkan daging, aduk sampai berubah "
    "warna. Tuang santan, masukkan daun kunyit, daun jeruk, serai, lengkuas, "
    "dan asam kandis. Masak di api kecil 2,5-3 jam, aduk sesekali agar santan "
    "tidak pecah, sampai kuah menyusut dan berminyak. Angkat saat daging "
    "empuk, berwarna cokelat gelap, dan bumbu mengering menempel.\n"
    "\n"
    "Aroma serai dan daun jeruk berpadu dengan santan mengental; dagingnya "
    "lembut berserat, gurih pedas, dan makin nikmat keesokan hari."
)


def resolve_output_path():
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def validate(text):
    """Guard the gate: 1-1000 UTF-8 characters, not whitespace only."""
    if not text.strip():
        raise ValueError("recipe must not be blank")
    if not 1 <= len(text) <= 1000:
        raise ValueError("recipe must be 1-1000 characters")
    for char in text:
        code = ord(char)
        if code < 0x20 and char not in ("\n", "\t"):
            raise ValueError(
                "recipe must not contain invisible control characters "
                "(only newline and tab are allowed)"
            )


def main():
    validate(RECIPE)
    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
