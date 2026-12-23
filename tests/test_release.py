"""Publication hygiene checks use harmless fake fixtures, never real secrets."""

import json
import tempfile
import unittest
from pathlib import Path

from scripts.audit_public import audit_directory, text_findings, metadata_findings


class PublicationAuditTests(unittest.TestCase):
    def test_social_image_is_exact_and_other_binary_assets_are_rejected(self):
        root = Path(__file__).resolve().parents[1]
        image = (root / 'docs/social-preview.png').read_bytes()
        self.assertEqual(text_findings('docs/social-preview.png', image), [])
        altered = bytearray(image)
        altered[-15] ^= 1
        self.assertTrue(text_findings('docs/social-preview.png', bytes(altered)))
        self.assertTrue(text_findings('docs/unreviewed.png', image))

    def test_raw_csv_is_outside_the_release(self):
        self.assertTrue(text_findings('data/vendor.csv', b'Date,USD,JPY\n'))

    def test_public_owner_and_github_merge_metadata_are_bounded(self):
        owner='89076509+vda93@users.noreply.github.com'
        self.assertEqual(metadata_findings('vda93\n'+owner+'\nvda93\n'+owner+'\npublic commit'),[])
        merge_metadata='vda93\n'+owner+'\nGitHub\nnoreply@github.com\nMerge pull request'
        self.assertEqual(metadata_findings(merge_metadata,merge=True),[])
        self.assertTrue(metadata_findings(merge_metadata,merge=False))
        self.assertTrue(metadata_findings('vda93\n'+owner+'\nUnknown\nother@example.com\ncommit'))
        profile = f'Andrew V\n{owner}\nAndrew V\n{owner}\npublic commit'
        self.assertEqual(metadata_findings(profile), [])
        self.assertTrue(metadata_findings(profile.replace('89076509', '12345')))
        self.assertTrue(metadata_findings(profile.replace(owner, 'other@example.com')))

    def test_auditor_source_passes_its_own_generic_content_rules(self):
        root = Path(__file__).resolve().parents[1]
        self.assertEqual(text_findings('scripts/audit_public.py', (root / 'scripts/audit_public.py').read_bytes()), [])

    def make_tree(self, root):
        (root / 'README.md').write_text('An original synthetic demonstration.\n', encoding='utf-8')
        (root / 'release-files.json').write_text(json.dumps(['README.md', 'release-files.json']), encoding='utf-8')

    def test_exact_inventory_and_relative_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_tree(root)
            self.assertEqual(audit_directory(root)['status'], 'PASS')
            (root / 'extra.txt').write_text('unexpected')
            self.assertEqual(audit_directory(root)['status'], 'FAIL')

    def test_missing_files_and_broken_links_fail(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_tree(root)
            (root / 'README.md').write_text('[missing](missing.md)')
            self.assertEqual(audit_directory(root)['status'], 'FAIL')
            (root / 'README.md').unlink()
            self.assertEqual(audit_directory(root)['status'], 'FAIL')

    def test_unsafe_names_binary_artifacts_and_private_endpoints_fail(self):
        cases = [('escape', ['../outside.md']), ('archive', ['README.md', 'release-files.json', 'sample.zip']),
                 ('endpoint', ['README.md', 'release-files.json'])]
        for case, names in cases:
            with self.subTest(case=case), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                self.make_tree(root)
                (root / 'release-files.json').write_text(json.dumps(names))
                if case == 'archive':
                    (root / 'sample.zip').write_bytes(b'not-an-archive')
                if case == 'endpoint':
                    (root / 'README.md').write_text('https://' + 'drive.google.com/drive/folders/example')
                self.assertEqual(audit_directory(root)['status'], 'FAIL')

    def test_generated_bytecode_is_not_source_but_unlisted_prose_is(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_tree(root)
            cache = root / '__pycache__'
            cache.mkdir()
            (cache / 'example.pyc').write_bytes(b'cache')
            self.assertEqual(audit_directory(root)['status'], 'PASS')
            (root / 'notes.md').write_text('unlisted')
            self.assertEqual(audit_directory(root)['status'], 'FAIL')

    def test_missing_heading_fragment_fails_and_duplicate_slug_resolves(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_tree(root)
            (root / 'README.md').write_text('# Evidence\n\n[missing](README.md#absent)\n')
            self.assertEqual(audit_directory(root)['status'], 'FAIL')
            (root / 'README.md').write_text('# Evidence\n\n# Evidence\n\n[second](README.md#evidence-1)\n')
            self.assertEqual(audit_directory(root)['status'], 'PASS')


    def test_public_research_site_is_bounded(self):
        page = b'<!doctype html><html><main><h1>Research</h1><div id="research"></div><a href="#research">Studies</a></main></html>'
        self.assertEqual(text_findings('docs/index.html', page), [])
        self.assertTrue(text_findings('docs/other.html', page))
        self.assertTrue(text_findings('docs/index.html', page.replace(b'#research', b'#missing')))
        self.assertTrue(text_findings('docs/index.html', page.replace(b'#research', b'https://example.com')))
        self.assertTrue(text_findings('docs/index.html', page + b'<script src="https://example.com"></script>'))

    def test_site_accepts_only_static_markup_and_local_resources(self):
        page = '<html><main><h1>Library</h1>{}</main></html>'
        approved = [
            '<a href="orbindex.html#results">Study</a>',
            '<img src="plots/orbindex-economics.svg" alt="Validation results">',
            '<link rel="stylesheet" href="site.css">',
            '<table><thead><tr><th scope="col">Sample</th></tr></thead></table>',
        ]
        for item in approved:
            with self.subTest(item=item):
                self.assertEqual(text_findings('docs/macroimpulse.html', page.format(item).encode()), [])
        rejected = [
            '<h2 onload="">Finding</h2>', "<p onerror=''>Finding</p>",
            '<script></script>', '<p style="color: blue">Finding</p>',
            '<a href="javascript:">Study</a>', '<a href="//example.com/">Study</a>',
            '<link rel="stylesheet" href="https://example.com/theme.css">',
            '<img src="https://github.com/vda93/systematic-research-lab" alt="Remote">',
            '<a href="/orb.html">Study</a>', '<meta http-equiv="refresh" content="0">',
        ]
        for item in rejected:
            with self.subTest(item=item):
                self.assertTrue(text_findings('docs/index.html', page.format(item).encode()))
        self.assertTrue(text_findings('docs/orb.html', page.format('').encode()))
        self.assertTrue(text_findings('docs/ebp.html', page.format('').encode()))
        self.assertTrue(text_findings('docs/test.js', b''))
        self.assertTrue(text_findings('docs/plots/unreviewed.svg', b'<svg/>'))
        self.assertTrue(text_findings('docs/site.css', b'@import "https://example.com/theme.css";'))
        self.assertEqual(text_findings('docs/.nojekyll', b''), [])
        self.assertTrue(text_findings('docs/.nojekyll', b'unexpected'))

    def test_site_links_require_a_real_page_and_fragment_in_the_release(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            docs = root / 'docs'
            docs.mkdir()
            paths = ['docs/index.html', 'docs/orbindex.html', 'docs/evidence.md', 'release-files.json']
            (root / 'release-files.json').write_text(json.dumps(paths))
            (docs / 'evidence.md').write_text('## O1\n')
            base = '<html><main><h1>Question</h1>{}</main></html>'
            (docs / 'orbindex.html').write_text(base.format('<h2 id="results">Results</h2>'))
            evidence = 'https://github.com/vda93/systematic-research-lab/blob/main/docs/evidence.md'
            for target, status in [('orbindex.html#results', 'PASS'), (evidence+'#o1', 'PASS'),
                                   ('orbindex.html#absent', 'FAIL'), ('macroimpulse.html', 'FAIL'), ('ebp.html', 'FAIL'),
                                   (evidence+'#missing', 'FAIL'), (evidence+'x', 'FAIL')]:
                with self.subTest(target=target):
                    (docs / 'index.html').write_text(base.format(f'<a href="{target}">Read</a>'))
                    self.assertEqual(audit_directory(root)['status'], status)

    def test_figure_copy_requires_the_registered_original_bytes(self):
        source = Path(__file__).resolve().parents[1] / 'figures/orbindex-economics.svg'
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for directory in ['figures', 'docs/plots', 'data']:
                (root / directory).mkdir(parents=True)
            names = ['figures/orbindex-economics.svg', 'docs/plots/orbindex-economics.svg',
                     'data/claim-registry.json', 'release-files.json']
            original, copy, registry, inventory = [root / name for name in names]
            inventory.write_text(json.dumps(names))
            original.write_bytes(source.read_bytes())
            copy.write_bytes(original.read_bytes())
            registry.write_text(json.dumps({'figures': [{'path': names[0]}]}))
            self.assertEqual(audit_directory(root)['status'], 'PASS')
            copy.write_bytes(b'<svg/>')
            self.assertEqual(audit_directory(root)['status'], 'FAIL')
            copy.write_bytes(original.read_bytes())
            registry.write_text(json.dumps({'figures': []}))
            self.assertEqual(audit_directory(root)['status'], 'FAIL')

    def test_readme_matches_published_studies(self):
        import re

        root = Path(__file__).resolve().parents[1]
        site = (root / 'docs/index.html').read_text(encoding='utf-8')
        readme = (root / 'README.md').read_text(encoding='utf-8')
        cards = re.findall(r'<h3><a href="([^"]+\.html)">([^<]+)</a>', site)
        self.assertTrue(cards)
        prefix = re.escape('https://vda93.github.io/systematic-research-lab/')
        links = re.findall(r'\[([^\]]+)\]\(' + prefix + r'([^)]+\.html)\)', readme)
        self.assertEqual([(url, title) for title, url in links], cards)

    def test_unlisted_historical_file_fails_even_after_removal(self):
        import subprocess
        from unittest.mock import patch
        from scripts.audit_public import audit_git

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_tree(root)

            def git(*args):
                return subprocess.check_output(['git', '-C', tmp, *args]).decode().strip()

            git('init', '-q')
            git('config', 'user.name', 'vda93')
            git('config', 'user.email', '89076509+vda93@users.noreply.github.com')
            git('config', 'commit.gpgsign', 'false')
            git('add', '.')
            git('commit', '-qm', 'Public example')
            first = git('rev-parse', 'HEAD')
            with patch('scripts.audit_public.PUBLIC_ROOT', first):
                self.assertEqual(audit_git(root)['status'], 'PASS')
                (root / 'draft.md').write_text('Fixture')
                git('add', 'draft.md')
                git('commit', '-qm', 'Add a draft')
                git('rm', '-q', 'draft.md')
                git('commit', '-qm', 'Remove the draft')
                self.assertIn('unapproved type or path in publication history', audit_git(root)['findings'])
            self.assertIn('unexpected publication root', audit_git(root)['findings'])

    def test_all_history_uses_current_site_rules(self):
        self.assertTrue(text_findings('docs/site.css', b'body {}'))
        self.assertTrue(text_findings('docs/plots/unknown.svg', b'<svg/>'))
        self.assertTrue(text_findings('docs/unknown.html', b'<html></html>'))
        self.assertTrue(text_findings('docs/index.html', b'<script>alert(1)</script>'))


if __name__ == '__main__':
    unittest.main()
