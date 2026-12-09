from pathlib import Path

from pcffont import PcfFont


def test_load_save(test_font_path: Path, tmp_path: Path) -> None:
    save_path = tmp_path.joinpath(test_font_path.name)
    font = PcfFont.load(test_font_path)
    font.save(save_path)
    assert test_font_path.read_bytes() == save_path.read_bytes()


def test_parse_dump(test_font_path: Path) -> None:
    data = test_font_path.read_bytes()
    font = PcfFont.parse(data)
    assert font.dump_to_bytes() == data
