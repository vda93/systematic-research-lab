"""Publication boundary for the small, buildless research website."""

from __future__ import annotations

from collections import Counter
from html.parser import HTMLParser
import re


PAGES = {f'docs/{slug}.html' for slug in ('index', 'us500-breakout-timing', 'orbindex', 'macroimpulse', 'orb-setup-filters',
                                     'ror-retest', 'noise-band-momentum', 'usdjpy-london-orb')}
CSS = 'docs/site.css'
MARKER = 'docs/.nojekyll'
REPOSITORY = 'https://github.com/vda93/systematic-research-lab'
SOURCE_PREFIX = REPOSITORY + '/blob/main/'
LINKEDIN = 'https://www.linkedin.com/in/andrew-vu-4861b9191/'
SITE_BASE = 'https://vda93.github.io/systematic-research-lab/'
SOCIAL_IMAGE_URL = SITE_BASE + 'social-preview.png'
SOCIAL_IMAGE_FILE = 'docs/social-preview.png'

# These exact original public SVGs were approved for inclusion in the website.
# A directly navigable SVG is a document. Its path alone cannot authorize it.
PLOT_HASHES = {
    'docs/plots/orb-cash-history.svg': '669dd99ae866957cdca054da565b2bf6ed5211b60bbd377535a03ed5381900c1',
    'docs/plots/orb-timing-history.svg': '3963e2fde672dc89d38abaa221a0706edff9d58c7b2dabb5b5ca4df309c6caf5',
    'docs/plots/orbindex-history.svg': 'a883cbd344f5257a96dc9423bcea3cf10370e109f14955f032cf23d375e2687e',
    'docs/plots/macro-history.svg': 'a3e4e021be59029e2cf75e9296ec0ff0d2eec9fea883d283e7f96c0550da0ce1',
    'docs/plots/ror-retest-entry.svg': 'fa3a42a6335114d2224232b84a9bd6dadd18b6eedd9449732466ca5f64ca1f40',
    'docs/plots/ror-retest-coverage.svg': '8fb8201a7ecc4d2cae3ea9ac871f7da3e320da3786fe2ca3886eb3af8e93c3fe',
    'docs/plots/ror-retest-control.svg': '16c914683199000621685a8256884d48aec6707a6f865beb6bfd8328cb35195e',
    'docs/plots/ror-retest-months.svg': '8c0969944f26218794c2b0c6b00037f94b30d34fae93eb2cac9659ce8e952425',
    'docs/plots/ror-retest-attribution.svg': '5d3368a22a04913392b9fe25dec071c859f6112167fb50184a15f224ccd342fc',
    'docs/plots/fx-history.svg': 'f638487438c1cc82346924a0ff117710409434b30dcf094f652b72736a2a5a60',
    'docs/plots/noise-band-momentum-entry.svg': '174f88623c90b2c1e85a46a8fc94eaa64982cc8358b2534af1a8b598aabe32c3',
    'docs/plots/noise-band-momentum-years.svg': 'd49299bc39ddb2433cf06e288725b29f21305ef0775dea4f62d8ae163c51c57b',
    'docs/plots/noise-band-momentum-timing.svg': 'ea63d206259e9713960c4a94affd810f00d5cc7bddf6a5d88fcbb6dc10d11564',
    'docs/plots/nasdaq-history.svg': '8d469fda765ca3d82b5454c7d45c089b862a8dab61bb6cdc3d052c07a8fd4117',
    'docs/plots/usdjpy-london-orb-entry.svg': '89d925f6c38bb66398352b7d9ec61068d5b0f7ee00f6a3f992911046a0a0d2ac',
    'docs/plots/usdjpy-london-orb-tail.svg': 'e96f9e2ed51f9be1b39fb7f2f9818e020685a2e9185d0c3addbf7a8b7c2600a5',
    'docs/plots/london-history.svg': '2fda1d429a21621bdd4f9b1b8157b67285f0ec32f41e99df2ddc281a2c50f1c3',
    'docs/plots/ror-retest.svg': '994206867e93c4771a0219f97e5e912b1b94edf94c92b2e15ba8a645294bbacc',
    'docs/plots/noise-band-momentum.svg': '4fb1260d4daa5239c64a4d563617993eb1f23ce33afce491f8773d9cb42ed211',
    'docs/plots/usdjpy-london-orb.svg': 'ac26f9a9bcf95b0407b5ee57adacd1fec0a62acfde535eb409d614904e2bda8e',
    'docs/plots/us500-timing-surface.svg': 'e203871272d2be659c0c0016230a00c0905439dc8a951d9b3467e926abf5e5dd',
    'docs/plots/us500-timing-transfer.svg': 'ccec2cf8dd5b524f43d3e8a7ec7ecfd068f1a2835664c1f4b31dec3b1950951b',
    'docs/plots/us500-timing-annual.svg': 'd89d5f078a87122e75f15b0dce6c5b5214cb36434ff43ac250f75816bc5f7446',
    'docs/plots/us500-timing-decomposition.svg': '5b859d8368849d20b5c16575aacce427261b2c7125a813abcd68faf80dac1f5f',
    'docs/plots/us500-timing-passage.svg': '9b5a70f919c27c9843f22e8ddcca0b5658439b2d77b9ad2b44dc3624333cdb4d',
    'docs/plots/us500-timing-benchmark.svg': 'dbf133a8927ef21fb84ff0445d19c520da6c0256b6f3be87c9ea95c7fcde50c8',
    'docs/plots/us500-timing-calibration.svg': '5a1a6e95647f95deaca89fdb95c3d15f7e1b70187c0c9e7d0c336582d41392a0',
    'docs/plots/orb-setup-filters-comparison.svg': '3224f2f1854558fb270f8a7918fe1c3a6a887c4fb6462d6504e67d0c827fa328',
    'docs/plots/orb-setup-filters-setup.svg': 'c8870abf3ba6e9791b5a1ebf60bbcada92b66da45a91ef736163ad255db9bc10',
    'docs/plots/orb-setup-filters-setup-candles.svg': '4296ced159263fb4e3adab629531dfbaff5c4a6da38db8875af59132cb8498af',
    'docs/plots/orb-setup-filters-ema.svg': 'd85f9146591c0425fc3dc8d13cd47232f785fb5332c6355f3d6ad60b48e9c32e',
    'docs/plots/orb-setup-filters-cost-sensitivity.svg': '2c237916d42469d50c0373920c53ac6ff5367fbaf66fb9004b136735b5650ee3',
    'docs/plots/orbindex-curves.svg': '6500ccbc66733f0d85484c5b8d27eee460721e5cb5dcfd214b1b3cb10f522551',
    'docs/plots/orbindex-economics.svg': 'bdaf668b2467a3a2c1e9759d5169720d1b7fc5636e4ef187663d10e621230b8e',
    'docs/plots/orbindex-forensics.svg': 'b5daa419c717d20a5795cbd72d26c61f9fd40e2a597e8dd5b9ecee6ba2c7aa1e',
    'docs/plots/orbindex-jp-uk-heatmaps.svg': 'c22892702b39107418dca4dc616984b0934d2028fdff17f552fd2c6208762ed7',
    'docs/plots/orbindex-portfolios.svg': '1269c88dbcc4d615d50689fd214006c29cdc5193bc0963876981c212e2717fd9',
    'docs/plots/orbindex-search.svg': '0c8df6ca3c5a9b778f35b496dcf10cb4805e2c884f43b3ed41f30f28ef9c0c43',
    'docs/plots/macro-mechanics.svg': '9e795b4b4b6898248cb0af9d56a704de5d6ddabef0ec7cfe585f37ffec560d3b',
    'docs/plots/macro-baseline.svg': '9254bbb53deab6f418f8095915e7de01fbd2e58337b879f5882b0739b1448317',
    'docs/plots/macro-spread-filter.svg': '43b647aca195d82bfa4a1431165324cd8452136e8fd76d42ff2728a517186c0d',
    'docs/plots/macro-sequential.svg': 'ea51c8e4c4df58421a59c28b4eed1e5de23066b9c8fdeed74b68d7345a2f31bc',
}
# Review the complete local CSS before authorizing its bytes. This also covers
# resource-bearing CSS syntax without maintaining a partial CSS parser.
CSS_SHA256 = '05b66ba5e6fbf91f8146799da3162a7114f4ebda72ae15cd85eb029fd278e8f0'

TAGS = set('html head body title meta link header div span nav main section article h1 h2 h3 '
           'details summary p strong em code aside figure img figcaption footer ul li a table thead tbody tr th td'.split())
VOID = {'meta', 'link', 'img'}
COMMON_ATTRS = {'class', 'id', 'aria-label', 'aria-labelledby', 'aria-hidden', 'aria-current', 'tabindex'}
ATTRS = {
    'th': {'scope'}, 'html': {'lang'}, 'meta': {'charset', 'name', 'content', 'property'}, 'link': {'rel', 'href'},
    'a': {'href'}, 'img': {'src', 'alt', 'loading', 'width', 'height'},
}
ID = re.compile(r'[A-Za-z0-9][A-Za-z0-9_-]*')
SOURCE_PATH = re.compile(r'[A-Za-z0-9_-][A-Za-z0-9_.-]*(?:/[A-Za-z0-9_-][A-Za-z0-9_.-]*)*')
START_TAG = re.compile(r"""<[A-Za-z][A-Za-z0-9]*(?:\s+[A-Za-z][A-Za-z0-9-]*\s*=\s*(?:"[^"<>]*"|'[^'<>]*'))*\s*/?>""")


class SitePage(HTMLParser):
    """Accept only the passive markup emitted by the static renderer."""

    def __init__(self, name: str, text: str):
        super().__init__(convert_charrefs=False)
        self.name = name
        self.ids: set[str] = set()
        self.references: list[tuple[str, str]] = []
        self.errors: list[str] = []
        self._stack: list[str] = []
        self._count: Counter[str] = Counter()
        try:
            self.feed(text)
            self.close()
        except (ValueError, AssertionError):
            self.errors.append('malformed markup')
        if self._stack or self._count['h1'] != 1 or self._count['main'] != 1:
            self.errors.append('invalid document structure or landmarks')
        if any(dest == name and fragment and fragment not in self.ids for dest, fragment in self.references):
            self.errors.append('missing in-page target')

    def handle_decl(self, decl):
        if decl.lower() != 'doctype html':
            self.errors.append('unapproved declaration')

    def unknown_decl(self, data):
        self.errors.append('unapproved declaration')

    def handle_comment(self, data):
        self.errors.append('unexpected markup comment')

    def handle_pi(self, data):
        self.errors.append('unapproved processing instruction')

    def handle_data(self, data):
        if '<' in data:
            self.errors.append('unexpected markup in text')

    def handle_starttag(self, tag, attrs):
        if tag not in TAGS or not START_TAG.fullmatch(self.get_starttag_text()):
            self.errors.append('unapproved tag or attribute syntax')
            return
        attributes = dict(attrs)
        if len(attributes) != len(attrs) or attributes.keys() - (COMMON_ATTRS | ATTRS.get(tag, set())):
            self.errors.append('unapproved or repeated attribute')
        self._count[tag] += 1
        if tag not in VOID:
            self._stack.append(tag)
        if 'id' in attributes:
            identifier = attributes['id']
            if not ID.fullmatch(identifier) or identifier in self.ids:
                self.errors.append('invalid or duplicate ID')
            self.ids.add(identifier)
        if tag == 'th' and attributes.get('scope', 'col') != 'col':
            self.errors.append('unapproved table heading scope')
        if tag == 'meta':
            keys = attributes.keys()
            if attributes == {'charset': 'utf-8'}:
                pass
            elif keys == {'name', 'content'}:
                name, value = attributes['name'], attributes['content']
                if name in {'viewport', 'color-scheme'}:
                    pass
                elif name == 'description' and 30 <= len(value) <= 200:
                    pass
                elif name == 'twitter:card' and value == 'summary_large_image':
                    pass
                else:
                    self.errors.append('unapproved page metadata')
            elif keys == {'property', 'content'}:
                prop, value = attributes['property'], attributes['content']
                route = SITE_BASE if self.name == 'docs/index.html' else (
                    SITE_BASE + self.name.removeprefix('docs/'))
                expected = {
                    'og:url': route,
                    'og:image': SOCIAL_IMAGE_URL,
                    'og:image:width': '1200',
                    'og:image:height': '630',
                    'og:type': 'website' if self.name == 'docs/index.html' else 'article',
                }
                if prop in expected:
                    if value != expected[prop]:
                        self.errors.append('unapproved social metadata destination')
                elif prop in {'og:title', 'og:description', 'og:image:alt'}:
                    if not 8 <= len(value) <= 200:
                        self.errors.append('invalid social metadata text')
                else:
                    self.errors.append('unapproved social metadata')
            else:
                self.errors.append('unapproved metadata')
        elif tag == 'link':
            if attributes != {'rel': 'stylesheet', 'href': 'site.css'}:
                self.errors.append('unapproved stylesheet')
            self.references.append((CSS, ''))
        elif tag == 'img':
            path = 'docs/' + attributes.get('src', '')
            if path not in PLOT_HASHES or not attributes.get('alt', '').strip():
                self.errors.append('image requires an approved local figure and description')
            self.references.append((path, ''))
        elif tag == 'a':
            self._link(attributes.get('href', ''))

    def handle_startendtag(self, tag, attrs):
        if tag not in VOID:
            self.errors.append('unexpected self-closing tag')
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if not self._stack or self._stack.pop() != tag:
            self.errors.append('unbalanced tags')

    def _link(self, target: str):
        if target in {REPOSITORY, LINKEDIN,
                       'https://concretumgroup.com/wp-content/uploads/2026/02/Beat-the-Market.pdf',
                       'https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4824172'}:
            return
        base, separator, fragment = target.partition('#')
        if separator and not ID.fullmatch(fragment):
            self.errors.append('invalid fragment')
            return
        if base.startswith(SOURCE_PREFIX):
            dest = base[len(SOURCE_PREFIX):]
            if not SOURCE_PATH.fullmatch(dest) or (fragment and not dest.endswith('.md')):
                self.errors.append('unapproved repository source')
                return
        elif target.startswith('#'):
            dest = self.name
        else:
            dest = 'docs/' + base
            if dest not in PAGES and not (dest in PLOT_HASHES and not fragment):
                self.errors.append('unapproved navigation target')
                return
        self.references.append((dest, fragment))
