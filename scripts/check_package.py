import argparse
import json
import os
import re
import sys
import zipfile
from pathlib import Path

PACKAGE = "anka_ontologia_mercado"
PRIVATE_FOLDERS = ("infra/", "tests/", "scripts/", "docs/")
REQUIRED_LICENSES = ("LICENSE", "LICENSE-DATA")
POST_SUFFIX = re.compile(r"\.post\d+$")


class CheckError(Exception):
    pass


def release_tag(environment: dict[str, str]) -> str:
    if environment.get("GITHUB_EVENT_NAME") == "workflow_dispatch":
        event = json.loads(Path(environment["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
        tag = event.get("inputs", {}).get("tag", "")
    else:
        tag = environment.get("GITHUB_REF_NAME", "")
    if not tag:
        raise CheckError("nenhuma tag informada: o Release ou a entrada `tag` do disparo manual está vazio")
    return tag


def data_package_version(meta: Path) -> str:
    year, month, day = (int(part) for part in json.loads(meta.read_text(encoding="utf-8"))["data_version"].split("-"))
    return f"{year}.{month}.{day}"


def find_distributions(dist: Path) -> tuple[Path, Path]:
    wheels = sorted(dist.glob("*.whl"))
    sdists = sorted(dist.glob("*.tar.gz"))
    if len(wheels) != 1 or len(sdists) != 1:
        raise CheckError(f"esperava 1 wheel e 1 .tar.gz em {dist}, achei {len(wheels)} e {len(sdists)}")
    return wheels[0], sdists[0]


def wheel_version(wheel: Path) -> str:
    return wheel.name.split("-")[1]


def sdist_version(sdist: Path) -> str:
    return sdist.name.removeprefix(f"{PACKAGE}-").removesuffix(".tar.gz")


def check_wheel_contents(wheel: Path, data_dir: Path) -> None:
    with zipfile.ZipFile(wheel) as archive:
        names = archive.namelist()
    prefix = f"{PACKAGE}/data/"
    packaged = {name.removeprefix(prefix) for name in names if name.startswith(prefix)}
    expected = {path.name for path in data_dir.iterdir() if path.is_file()}
    if packaged != expected:
        missing = ", ".join(sorted(expected - packaged)) or "nenhum"
        extra = ", ".join(sorted(packaged - expected)) or "nenhum"
        raise CheckError(f"o data/ do wheel difere do data/ do repositório: faltam {missing}; sobram {extra}")
    for license_name in REQUIRED_LICENSES:
        if not any(name.endswith(f".dist-info/licenses/{license_name}") for name in names):
            raise CheckError(f"o wheel não traz o {license_name}")
    private = [name for name in names if name.startswith(PRIVATE_FOLDERS)]
    if private:
        raise CheckError(f"o wheel traz pastas que não podem ir ao PyPI: {', '.join(private)}")


def check(dist: Path, meta: Path, environment: dict[str, str]) -> str:
    tag = release_tag(environment)
    wheel, sdist = find_distributions(dist)
    version = wheel_version(wheel)
    tag_version = tag.removeprefix("v")
    if tag_version != version:
        raise CheckError(f"a tag do Release ({tag_version}) difere da versão do pacote ({version})")
    if sdist_version(sdist) != version:
        raise CheckError(f"o .tar.gz ({sdist_version(sdist)}) difere do wheel ({version})")
    data_version = data_package_version(meta)
    if POST_SUFFIX.sub("", version) != data_version:
        raise CheckError(f"a versão do pacote ({version}) difere da do data/meta.json ({data_version})")
    check_wheel_contents(wheel, meta.parent)
    return version


def main() -> int:
    parser = argparse.ArgumentParser(description="Confere o pacote montado antes de publicar no PyPI.")
    parser.add_argument("--dist", type=Path, default=Path("dist"))
    parser.add_argument("--meta", type=Path, default=Path("data/meta.json"))
    arguments = parser.parse_args()
    try:
        version = check(arguments.dist, arguments.meta, dict(os.environ))
    except CheckError as error:
        print(f"falha: {error}", file=sys.stderr)
        return 1
    print(f"pacote conferido: versão {version}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
