from pathlib import Path

import pytest

from ojs_scraper import scrape_article
from ojs_scraper.models.article import Article
from tests.helpers.mocks import MockWithHTMLClient

SNAPSHOT_DATA_DIR = Path(__file__).parent / "data" / "articles"


def _load_html(journal_name: str) -> list[str]:
    htmls = []
    for html_path in sorted(
        (SNAPSHOT_DATA_DIR / f"journal={journal_name}").glob("*.html")
    ):
        with html_path.open() as fp:
            htmls.append(fp.read())

    return htmls


@pytest.mark.parametrize(("journal_name",), [("estudios_de_filosofia",)])
def test__issues_snapshot__matches_snapshot(journal_name: str):
    htmls = _load_html(journal_name)
    mock_client = MockWithHTMLClient(htmls)

    res = scrape_article("test.url", client=mock_client)

    with (
        SNAPSHOT_DATA_DIR / f"journal={journal_name}" / "2026_11_20_results.json"
    ).open() as fp:
        expected = Article.model_validate_json(fp.read())

    assert res.journal == expected.journal
    assert res.formats == expected.formats
    assert res.url_to_raw_files == expected.url_to_raw_files
    assert res.metadata == expected.metadata
