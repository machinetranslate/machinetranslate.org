from pathlib import Path

from bs4 import BeautifulSoup


def test_german_article_before_generated_api_list():
    page = Path(__file__).resolve().parents[2] / '_site' / 'german.html'
    soup = BeautifulSoup(page.read_text(encoding='utf-8'), 'html.parser')

    api_list = soup.find(id='machine-translation')
    assert api_list is not None
    for section in ('history', 'direct-models', 'datasets'):
        assert api_list.find_previous_sibling(id=section) is not None, section

    # The theme can reuse the last article heading's link on generated headings.
    for heading in soup.select('main section > h2'):
        assert heading.find('a', href='#datasets') is None, heading
