"""Local link audit. Extract unique HTTPS links from a sample page. No requests."""

from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit

class Links(HTMLParser):
    def handle_starttag(self, tag, attrs):
        href = dict(attrs).get('href')
        if tag == 'a' and href:
            url = urljoin('https://example.org/',href)
            if urlsplit(url).scheme == 'https':
                urls.add(url)

urls = set()
Links().feed('<a href="/shows">Shows</a><a href="shows">Again</a><a href="mailto:sample@example.org">Mail</a>')
print(*sorted(urls))
