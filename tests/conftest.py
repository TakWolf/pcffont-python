from pathlib import Path

import pytest
from bdffont import BdfFont
from pytest import FixtureRequest

from pcffont import PcfFont


@pytest.fixture(scope='session')
def project_root_dir() -> Path:
    return Path(__file__).parents[1]


@pytest.fixture(scope='session')
def assets_dir(project_root_dir: Path) -> Path:
    return project_root_dir.joinpath('assets')


@pytest.fixture(
    params=[
        ('demo', 'demo.pcf'),
        ('demo', 'demo-lsbyte-lsbit-p1-u1.pcf'),
        ('demo', 'demo-lsbyte-lsbit-p1-u2.pcf'),
        ('demo', 'demo-lsbyte-lsbit-p1-u4.pcf'),
        ('demo', 'demo-lsbyte-lsbit-p2-u1.pcf'),
        ('demo', 'demo-lsbyte-lsbit-p2-u2.pcf'),
        ('demo', 'demo-lsbyte-lsbit-p2-u4.pcf'),
        ('demo', 'demo-lsbyte-lsbit-p4-u1.pcf'),
        ('demo', 'demo-lsbyte-lsbit-p4-u2.pcf'),
        ('demo', 'demo-lsbyte-lsbit-p4-u4.pcf'),
        ('demo', 'demo-lsbyte-msbit-p1-u1.pcf'),
        ('demo', 'demo-lsbyte-msbit-p1-u2.pcf'),
        ('demo', 'demo-lsbyte-msbit-p1-u4.pcf'),
        ('demo', 'demo-lsbyte-msbit-p2-u1.pcf'),
        ('demo', 'demo-lsbyte-msbit-p2-u2.pcf'),
        ('demo', 'demo-lsbyte-msbit-p2-u4.pcf'),
        ('demo', 'demo-lsbyte-msbit-p4-u1.pcf'),
        ('demo', 'demo-lsbyte-msbit-p4-u2.pcf'),
        ('demo', 'demo-lsbyte-msbit-p4-u4.pcf'),
        ('demo', 'demo-msbyte-lsbit-p1-u1.pcf'),
        ('demo', 'demo-msbyte-lsbit-p1-u2.pcf'),
        ('demo', 'demo-msbyte-lsbit-p1-u4.pcf'),
        ('demo', 'demo-msbyte-lsbit-p2-u1.pcf'),
        ('demo', 'demo-msbyte-lsbit-p2-u2.pcf'),
        ('demo', 'demo-msbyte-lsbit-p2-u4.pcf'),
        ('demo', 'demo-msbyte-lsbit-p4-u1.pcf'),
        ('demo', 'demo-msbyte-lsbit-p4-u2.pcf'),
        ('demo', 'demo-msbyte-lsbit-p4-u4.pcf'),
        ('demo', 'demo-msbyte-msbit-p1-u1.pcf'),
        ('demo', 'demo-msbyte-msbit-p1-u2.pcf'),
        ('demo', 'demo-msbyte-msbit-p1-u4.pcf'),
        ('demo', 'demo-msbyte-msbit-p2-u1.pcf'),
        ('demo', 'demo-msbyte-msbit-p2-u2.pcf'),
        ('demo', 'demo-msbyte-msbit-p2-u4.pcf'),
        ('demo', 'demo-msbyte-msbit-p4-u1.pcf'),
        ('demo', 'demo-msbyte-msbit-p4-u2.pcf'),
        ('demo', 'demo-msbyte-msbit-p4-u4.pcf'),
        ('demo', 'demo-2.pcf'),
        ('spleen', 'spleen-5x8.pcf'),
        ('spleen', 'spleen-6x12.pcf'),
        ('spleen', 'spleen-8x16.pcf'),
        ('spleen', 'spleen-12x24.pcf'),
        ('spleen', 'spleen-16x32.pcf'),
        ('spleen', 'spleen-32x64.pcf'),
        ('unifont', 'unifont-18.0.02.pcf'),
    ],
    ids=repr,
)
def test_font_path(
        request: FixtureRequest,
        assets_dir: Path,
) -> Path:
    font_dir, font_file_name = request.param
    return assets_dir.joinpath(font_dir, font_file_name)


@pytest.fixture(scope='session')
def demo_bdf(assets_dir: Path) -> BdfFont:
    return BdfFont.load(assets_dir.joinpath('demo', 'demo.bdf'))


@pytest.fixture(scope='session')
def demo_pcf(assets_dir: Path) -> PcfFont:
    return PcfFont.load(assets_dir.joinpath('demo', 'demo.pcf'))


@pytest.fixture(
    params=[
        'demo-lsbyte-lsbit-p1-u1.pcf',
        'demo-lsbyte-lsbit-p1-u2.pcf',
        'demo-lsbyte-lsbit-p1-u4.pcf',
        'demo-lsbyte-lsbit-p2-u1.pcf',
        'demo-lsbyte-lsbit-p2-u2.pcf',
        'demo-lsbyte-lsbit-p2-u4.pcf',
        'demo-lsbyte-lsbit-p4-u1.pcf',
        'demo-lsbyte-lsbit-p4-u2.pcf',
        'demo-lsbyte-lsbit-p4-u4.pcf',
        'demo-lsbyte-msbit-p1-u1.pcf',
        'demo-lsbyte-msbit-p1-u2.pcf',
        'demo-lsbyte-msbit-p1-u4.pcf',
        'demo-lsbyte-msbit-p2-u1.pcf',
        'demo-lsbyte-msbit-p2-u2.pcf',
        'demo-lsbyte-msbit-p2-u4.pcf',
        'demo-lsbyte-msbit-p4-u1.pcf',
        'demo-lsbyte-msbit-p4-u2.pcf',
        'demo-lsbyte-msbit-p4-u4.pcf',
        'demo-msbyte-lsbit-p1-u1.pcf',
        'demo-msbyte-lsbit-p1-u2.pcf',
        'demo-msbyte-lsbit-p1-u4.pcf',
        'demo-msbyte-lsbit-p2-u1.pcf',
        'demo-msbyte-lsbit-p2-u2.pcf',
        'demo-msbyte-lsbit-p2-u4.pcf',
        'demo-msbyte-lsbit-p4-u1.pcf',
        'demo-msbyte-lsbit-p4-u2.pcf',
        'demo-msbyte-lsbit-p4-u4.pcf',
        'demo-msbyte-msbit-p1-u1.pcf',
        'demo-msbyte-msbit-p1-u2.pcf',
        'demo-msbyte-msbit-p1-u4.pcf',
        'demo-msbyte-msbit-p2-u1.pcf',
        'demo-msbyte-msbit-p2-u2.pcf',
        'demo-msbyte-msbit-p2-u4.pcf',
        'demo-msbyte-msbit-p4-u1.pcf',
        'demo-msbyte-msbit-p4-u2.pcf',
        'demo-msbyte-msbit-p4-u4.pcf',
    ],
)
def demo_pcf_variant(
        request: FixtureRequest,
        assets_dir: Path,
) -> PcfFont:
    font_file_name = request.param
    return PcfFont.load(assets_dir.joinpath('demo', font_file_name))
