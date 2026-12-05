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

    def test_csv_exception_is_specific_to_the_reviewed_provider_snapshot(self):
        from scripts.audit_public import text_findings

        self.assertEqual(text_findings('data/ecb-fx-reference.csv', b'Date,USD,JPY\n'), [])
        self.assertTrue(text_findings('data/vendor.csv', b'Date,USD,JPY\n'))

    def test_public_owner_and_github_merge_metadata_are_bounded(self):
        owner='12345+vda93@users.noreply.github.com'
        self.assertEqual(metadata_findings('vda93\n'+owner+'\nvda93\n'+owner+'\npublic commit'),[])
        merge_metadata='vda93\n'+owner+'\nGitHub\nnoreply@github.com\nMerge pull request'
        self.assertEqual(metadata_findings(merge_metadata,merge=True),[])
        self.assertTrue(metadata_findings(merge_metadata,merge=False))
        self.assertTrue(metadata_findings('vda93\n'+owner+'\nUnknown\nother@example.com\ncommit'))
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

    def test_legacy_landing_page_allowance_ends_at_its_original_merge(self):
        from scripts.audit_public import is_archived_site_blob as archived

        page = 'docs/index.html'
        blob = '35b280c49072484b6f6379707bf87ef0f374b874'
        introduction = '24d794f5efcc0ba8b3911c5452f47e6d23223de8'
        merge = '4e787e90db81cc29336c163088c806b23bc6225c'
        self.assertTrue(archived(page, blob, introduction))
        self.assertTrue(archived(page, blob, merge))
        self.assertFalse(archived(page, blob, 'f' * 40))
        self.assertFalse(archived('docs/orb.html', blob, introduction))
        self.assertFalse(archived(page, '0' * 40, introduction))

    def test_old_stylesheet_is_allowed_only_at_its_original_history(self):
        from scripts.audit_public import is_archived_site_blob, OLD_STYLESHEET_BLOB

        old = {'previous-commit'}
        self.assertTrue(is_archived_site_blob(
            'docs/site.css', OLD_STYLESHEET_BLOB, 'previous-commit',
            prior_style_revisions=old))
        self.assertFalse(is_archived_site_blob(
            'docs/site.css', OLD_STYLESHEET_BLOB, 'new-commit',
            prior_style_revisions=old))
        self.assertFalse(is_archived_site_blob(
            'docs/site.css', '0' * 40, 'previous-commit',
            prior_style_revisions=old))
        self.assertFalse(is_archived_site_blob(
            'docs/other.css', OLD_STYLESHEET_BLOB, 'previous-commit',
            prior_style_revisions=old))

    def test_previous_site_bytes_are_bound_to_revision_and_path(self):
        from scripts.audit_public import is_archived_site_blob as archived

        page = 'docs/ebp.html'
        blob = '775f1c99184447447f04423a5be35e7b55999702'
        merge = 'b1a8b0874625dac0d11074c718ec25e8e154d63a'
        self.assertTrue(archived(page, blob, merge))
        self.assertFalse(archived(page, blob, 'f' * 40))
        self.assertFalse(archived('docs/orb.html', blob, merge))
        self.assertFalse(archived(page, '0' * 40, merge))

    def test_pre_expansion_stylesheet_is_bound_to_exact_blob_path_and_ancestry(self):
        from scripts.audit_public import (
            is_archived_site_blob, PRE_EXPANSION_STYLESHEET_BLOB,
        )

        old = {'pre-expansion-commit'}
        self.assertTrue(is_archived_site_blob(
            'docs/site.css', PRE_EXPANSION_STYLESHEET_BLOB, 'pre-expansion-commit',
            pre_expansion_style_revisions=old))
        for path, blob, revision in (
                ('docs/site.css', PRE_EXPANSION_STYLESHEET_BLOB, 'new-commit'),
                ('docs/other.css', PRE_EXPANSION_STYLESHEET_BLOB, 'pre-expansion-commit'),
                ('docs/site.css', '0' * 40, 'pre-expansion-commit')):
            with self.subTest(path=path, blob=blob, revision=revision):
                self.assertFalse(is_archived_site_blob(
                    path, blob, revision, pre_expansion_style_revisions=old))
        self.assertFalse(is_archived_site_blob(
            'docs/site.css', PRE_EXPANSION_STYLESHEET_BLOB, 'pre-expansion-commit'))
        self.assertFalse(is_archived_site_blob(
            'docs/site.css', PRE_EXPANSION_STYLESHEET_BLOB, 'pre-expansion-commit',
            prior_style_revisions=old))

    def test_ownership_page_is_retired_without_erasing_git_history(self):
        root = Path(__file__).resolve().parents[1]
        archived = json.loads((root / 'archived-public-paths.json').read_text())
        current = json.loads((root / 'release-files.json').read_text())
        self.assertIn('docs/ownership.md', archived)
        self.assertNotIn('docs/ownership.md', current)
        self.assertFalse((root / 'docs/ownership.md').exists())

    def test_pre_review_site_bytes_cannot_be_reintroduced_at_a_new_revision(self):
        from scripts.audit_public import is_archived_site_blob, PRE_REVIEW_SITE_BLOBS

        old = {'reviewed-ancestor'}
        for path, blob in PRE_REVIEW_SITE_BLOBS.items():
            with self.subTest(path=path):
                self.assertTrue(is_archived_site_blob(
                    path, blob, 'reviewed-ancestor', pre_review_site_revisions=old))
                for name, oid, revision in (
                        (path, blob, 'new-commit'),
                        ('docs/other.svg', blob, 'reviewed-ancestor'),
                        (path, '0' * 40, 'reviewed-ancestor')):
                    self.assertFalse(is_archived_site_blob(
                        name, oid, revision, pre_review_site_revisions=old))
                self.assertFalse(is_archived_site_blob(path, blob, 'reviewed-ancestor'))

    def test_pre_responsive_stylesheet_is_bound_to_its_ancestry(self):
        from scripts.audit_public import is_archived_site_blob, PRE_RESPONSIVE_STYLESHEET_BLOB

        old = {'reviewed-ancestor'}
        blob = PRE_RESPONSIVE_STYLESHEET_BLOB
        self.assertTrue(is_archived_site_blob(
            'docs/site.css', blob, 'reviewed-ancestor', pre_responsive_style_revisions=old))
        for name, oid, revision in (
                ('docs/site.css', blob, 'new-commit'),
                ('docs/other.css', blob, 'reviewed-ancestor'),
                ('docs/site.css', '0' * 40, 'reviewed-ancestor')):
            self.assertFalse(is_archived_site_blob(
                name, oid, revision, pre_responsive_style_revisions=old))
        self.assertFalse(is_archived_site_blob('docs/site.css', blob, 'reviewed-ancestor'))

    def test_pre_question_cards_stylesheet_is_bound_to_its_ancestry(self):
        from scripts.audit_public import is_archived_site_blob, PRE_QUESTION_CARDS_STYLESHEET_BLOB

        old = {"previous-commit"}
        blob = PRE_QUESTION_CARDS_STYLESHEET_BLOB
        self.assertTrue(is_archived_site_blob(
            "docs/site.css", blob, "previous-commit", pre_question_cards_revisions=old))
        self.assertFalse(is_archived_site_blob(
            "docs/site.css", blob, "new-commit", pre_question_cards_revisions=old))
        self.assertFalse(is_archived_site_blob(
            "docs/other.css", blob, "previous-commit", pre_question_cards_revisions=old))
        self.assertFalse(is_archived_site_blob("docs/site.css", blob, "previous-commit"))

    def test_retired_inventory_rejects_path_substitution_and_overlap(self):
        from scripts.audit_public import valid_archive

        root = Path(__file__).resolve().parents[1]
        paths = json.loads((root / 'archived-public-paths.json').read_bytes())
        self.assertTrue(valid_archive(paths, {'README.md'}))
        self.assertFalse(valid_archive(paths, {'studies/nowick.md'}))
        self.assertFalse(valid_archive(paths + [paths[0]], set()))
        self.assertFalse(valid_archive(['another.md', *paths[1:]], set()))

if __name__ == '__main__':
    unittest.main()
