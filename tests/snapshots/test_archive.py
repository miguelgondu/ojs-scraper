import json
from pathlib import Path

import pytest

from ojs_scraper import scrape_archive
from tests.helpers.mocks import MockWithHTMLClient

SNAPSHOT_DATA_DIR = Path(__file__).parent / "data" / "archives"


def _load_html(journal_name: str) -> list[str]:
    htmls = []
    for html_path in sorted(
        (SNAPSHOT_DATA_DIR / f"journal={journal_name}").glob("*.html")
    ):
        with html_path.open() as fp:
            htmls.append(fp.read())

    return htmls


@pytest.mark.parametrize(
    ("journal_name", "date"),
    [
        ("estudios_de_filosofia", "2026_11_20"),
        ("manuscrito", "2026_11_24"),
    ],
)
def test__archive_snapshot__matches_snapshot(journal_name: str, date: str):
    htmls = _load_html(journal_name)
    mock_client = MockWithHTMLClient(htmls)

    res = scrape_archive("test.url", client=mock_client)

    with (SNAPSHOT_DATA_DIR / f"journal={journal_name}" / f"{date}.json").open() as fp:
        expected = json.load(fp)

    assert set(res) == set(expected)
