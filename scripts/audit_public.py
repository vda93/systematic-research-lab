"""Audit the explicit public source inventory, links and independent Git history."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import stat
import subprocess
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

if __package__:
    from . import site_policy as site
else:  # Direct CLI invocation: python scripts/audit_public.py
    import site_policy as site


GENERATED = {'.git', '.venv', '__pycache__', 'build', 'dist', '.pytest_cache'}

# Digest of sorted newline-separated paths in the reviewed depublication ledger.
# A file count or name prefix cannot establish which exact paths were removed.
ARCHIVE_SHA256 = 'f1ecfc315223c110297b8636d7e346f9bd91cadf60eb0b4448ab48c357997b09'
LAST_SEPARATE_GUIDES_MAIN = '896c6dd9de153783c2e504cc67de8d49cf2c7eb9'
RETIRED_GUIDES = {'docs/research-publishing-guide.md', 'docs/roadmap.md', 'docs/timeline.md'}
LAST_FOUR_STUDY_MAIN = 'b1a8b0874625dac0d11074c718ec25e8e154d63a'
LAST_OWNERSHIP_MAIN = '42aa84af30f5a532f9897826f5cbfbd5398259b4'
LAST_OLD_STYLESHEET_HEAD = '14281034fde2588b0afd90f2d6a04ca033ea205c'
OLD_STYLESHEET_BLOB = '1638c07bc8273ac7bec4b4b989e9c200c9e28f45'
LAST_PRE_EXPANSION_STYLE_HEAD = '5d1b3496ed4242b6f05c0122ac7717cad8a477d7'
PRE_EXPANSION_STYLESHEET_BLOB = '6e81a20bcd72b180d3d429c7297f7b49c61340bd'
LAST_PRE_REVIEW_SITE_HEAD = '09c963222567ccd9494e1b9043f48585e5248e32'
LAST_COMBINED_STUDY_HEAD = 'b516eff45e7b53d3327d4ab9741ff23c8e5102a4'
COMBINED_STUDY_BLOBS = {
    'docs/plots/fx-history.svg': '35ab37d13066c218c359355aec5814bbd453edc1',
    'docs/plots/london-history.svg': 'da16cccf640f03f2bea65cba84752a632e8faa7b',
    'docs/plots/macro-history.svg': 'd6ae62055083396d104200cf8310f16c114d38da',
    'docs/plots/nasdaq-history.svg': 'ca16693716d4439910b1c352bc189b665f038a35',
    'docs/plots/orb-cash-history.svg': '70d3c91d3efb2cbfe2c0b125c4dfcde3b272d5ed',
    'docs/plots/orb-timing-history.svg': '8133156f97dcc931e9d7117afa5717ceddcc4667',
    'docs/plots/orbindex-curves.svg': '75735d7b42a536f30a0b374b1fcb2358f91dac73',
    'docs/plots/orbindex-economics.svg': '6480c037ea7fd62574df7c5eddb5506d5ca599f6',
    'docs/plots/orbindex-history.svg': '27af7a7ce168b6cb2b2b9e980325ee25b718fca1',
    'docs/plots/ror-retest.svg': '65432815c7135c6c87742ceb604721cd7a6e6c48',
    'docs/plots/us500-timing-benchmark.svg': '9998b84bc2e96d76ab6788e88f4404890a9f9b1f',
    'docs/site.css': '42278646aa62b807435da727b17317f774cfc55f',
}
LAST_CARD_LAYOUT_HEAD = 'ff2354ed66ec2ae28dfe40858f0bc62cd40072a0'
CARD_LAYOUT_CSS_BLOB = '9dfcbbcdc34751bf90446ada34f9005535606aa2'
LAST_PRE_REDESIGN_HEAD = '4905fd05a9ee298ed5448984b32bdfc366271d19'
PRE_REDESIGN_CSS_BLOB = '91a20c6f6c8c0b0a40a82c6f07d49ea0f32ce6cd'
LAST_PRE_RESPONSIVE_STYLE_HEAD = 'a390a58a7b44b93b0145e3a2dc84e534c2700c2b'
PRE_RESPONSIVE_STYLESHEET_BLOB = 'fff23718885d673428b850dc810bbc4d918ea2cb'
# Previously approved bytes remain acceptable only in that frozen ancestry.
PRE_REVIEW_SITE_BLOBS = {
    'docs/site.css': 'f2bc55d8df49faa2ad603e404bdb78b40b1c8370',
    'docs/plots/us500-timing-calibration.svg': '8a8152845dafa3b86e98d5179f13381172094c93',
}
TEXT_TYPES = {'.py', '.json', '.md', '.toml', '.svg', '.yml', '.yaml', '.txt'}
SOCIAL_PNG_FILE = 'docs/social-preview.png'
SOCIAL_PNG_BLOB = '22e0a624e4fa0f72f70c9a6c73c97f38e08fb643'
SOCIAL_PNG_LENGTH = 756807
SPECIAL = {'LICENSE', '.gitignore', '.gitattributes'}
# Previous publication policies applied to these exact Git trees and blobs.
# Generic type, size, encoding, privacy and identity checks still run.
V001_COMMITS = {
    '24d794f5efcc0ba8b3911c5452f47e6d23223de8',
    '4e787e90db81cc29336c163088c806b23bc6225c',
}
V002_COMMITS = {'a3451382bea0064c950c5aff44c80a9680a66ef1', LAST_FOUR_STUDY_MAIN}
V002_SITE_BLOBS = {
    'docs/index.html': '5bec6b184978ca5f7eb376d95031deda4bede472',
    'docs/orbindex.html': 'e34fd0c79b2bb414f151117f3ba5a1320d147e89',
    'docs/macroimpulse.html': '9a2b2466fef03f8516008ec62dd40c70eaa3ade5',
    'docs/orb.html': 'e57e3149d57a557a09a076ae8324905e9860803f',
    'docs/ebp.html': '775f1c99184447447f04423a5be35e7b55999702',
    'docs/site.css': '20b3f817991cf07bd6f6ae1e66fe9449506044e4',
    'docs/plots/orb-summary.svg': 'd18114588dc68744b975ccf50c1a0c0653924a69',
    'docs/plots/orb-gold-economics.svg': 'a07b2827959bb27f8c443aefe6e996251698d9e6',
    'docs/plots/ebp-order-policy.svg': '300008cc68c6ebe15c78925a95046b1566db13e8',
    'docs/plots/ebp-native-timeframe.svg': 'fefa9d4700befb08e1018951b3b99fdb88a782fa',
}
LINK = re.compile(r'!?\[[^\]]*\]\(([^)]+)\)')
PRIVATE = [re.compile(pattern, re.I) for pattern in (
    r'https?://(?:app\.notion\.com|(?:docs|drive)\.google\.com)/',
    r'[A-Z]:[\\/](?:Users|Trading|MT5)[^\s]*',
    r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',
    r'gh[pousr]_[A-Za-z0-9]{30,}',
    r'github_pat_[A-Za-z0-9_]{30,}',
    r'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b',
)]


def safe_name(name: str) -> bool:
    if not isinstance(name, str) or not name or '\\' in name or ':' in name:
        return False
    path = PurePosixPath(name)
    return (not path.is_absolute() and path.as_posix() == name and
            all(part not in {'.', '..'} | GENERATED and not part.endswith('.egg-info') for part in path.parts))


def source_files(root: Path):
    return [path for path in sorted(root.rglob('*')) if path.is_file() and
            not any(part in GENERATED or part.endswith('.egg-info') for part in path.relative_to(root).parts)]


def is_archived_site_blob(name: str, oid: str, revision: str, *,
                          card_layout_revisions: set[str] | None = None,
                          pre_redesign_revisions: set[str] | None = None,
                          prior_style_revisions: set[str] | None = None,
                          pre_expansion_style_revisions: set[str] | None = None,
                          pre_review_site_revisions: set[str] | None = None,
                          pre_responsive_style_revisions: set[str] | None = None) -> bool:
    if (name == 'docs/site.css' and oid == CARD_LAYOUT_CSS_BLOB
            and card_layout_revisions is not None and revision in card_layout_revisions):
        return True
    if (name == 'docs/site.css' and oid == PRE_REDESIGN_CSS_BLOB
            and pre_redesign_revisions is not None and revision in pre_redesign_revisions):
        return True
    if (name == 'docs/site.css' and oid == PRE_RESPONSIVE_STYLESHEET_BLOB
            and pre_responsive_style_revisions is not None and revision in pre_responsive_style_revisions):
        return True
    if (PRE_REVIEW_SITE_BLOBS.get(name) == oid
            and pre_review_site_revisions is not None
            and revision in pre_review_site_revisions):
        return True
    if (name == 'docs/site.css' and oid == OLD_STYLESHEET_BLOB
            and prior_style_revisions is not None and revision in prior_style_revisions):
        return True
    if (name == 'docs/site.css' and oid == PRE_EXPANSION_STYLESHEET_BLOB
            and pre_expansion_style_revisions is not None
            and revision in pre_expansion_style_revisions):
        return True
    if revision in V001_COMMITS:
        return name == 'docs/index.html' and oid == '35b280c49072484b6f6379707bf87ef0f374b874'
    return revision in V002_COMMITS and V002_SITE_BLOBS.get(name) == oid


def valid_archive(names: object, current: set[str]) -> bool:
    if not isinstance(names, list) or not all(safe_name(name) for name in names):
        return False
    canonical = '\n'.join(sorted(names)).encode()
    return hashlib.sha256(canonical).hexdigest() == ARCHIVE_SHA256 and not current.intersection(names)


def text_findings(name: str, payload: bytes, *, archived_site: bool = False,
                  pages: dict[str, site.SitePage] | None = None) -> list[str]:
    # The social preview is the only reviewed binary release asset.
    # Git's exact blob digest binds its payload to the approved image bytes.
    if name == SOCIAL_PNG_FILE:
        git_blob = b'blob ' + str(len(payload)).encode() + bytes([0]) + payload
        valid = (len(payload) == SOCIAL_PNG_LENGTH
                 and payload.startswith(bytes.fromhex('89504e470d0a1a0a'))
                 and payload[16:24] == bytes.fromhex('000004b000000276')
                 and hashlib.sha1(git_blob).hexdigest() == SOCIAL_PNG_BLOB)
        return [] if valid else ['unreviewed social preview image']
    # One specifically reviewed, provider-permitted market snapshot. This does
    # not admit arbitrary raw vendor CSVs to the publication boundary.
    approved_csv = name == 'data/ecb-fx-reference.csv'
    approved_site_path = name in site.PAGES or name in {site.CSS, site.MARKER}
    if (len(payload) > 600_000 or (Path(name).suffix not in TEXT_TYPES and
            name not in SPECIAL and not approved_csv and not approved_site_path and not archived_site)):
        return [f'unsupported source type or size: {name}']
    try:
        text = payload.decode('utf-8')
    except UnicodeDecodeError:
        return [f'non-text source: {name}']
    findings = [f'private-content pattern in {name}' for pattern in PRIVATE if pattern.search(text)]
    if name in site.PAGES and not archived_site:
        page = site.SitePage(name, text)
        findings.extend(f'{name}: {error}' for error in page.errors)
        if pages is not None:
            pages[name] = page
    if name == site.CSS and not archived_site and hashlib.sha256(payload).hexdigest() != site.CSS_SHA256:
        findings.append('unreviewed site stylesheet')
    if name == site.MARKER and payload:
        findings.append('Pages marker must be empty')
    if name.startswith('docs/') and name.endswith('.svg') and not archived_site:
        if site.PLOT_HASHES.get(name) != hashlib.sha256(payload).hexdigest():
            findings.append(f'unreviewed site figure: {name}')
    return findings


def heading_anchors(text: str) -> set[str]:
    """GitHub-style slugs for the ordinary ATX headings used by this release."""
    anchors, counts = set(), {}
    fenced = False
    for line in text.splitlines():
        if line.lstrip().startswith(('```', '~~~')):
            fenced = not fenced
        match = None if fenced else re.match(r'^#{1,6}\s+(.+?)\s*#*$', line)
        if match:
            slug = re.sub(r'[^\w\- ]', '', match[1].lower()).replace(' ', '-')
            count = counts.get(slug, 0)
            counts[slug] = count + 1
            anchors.add(slug + (f'-{count}' if count else ''))
    return anchors


def site_references(pages: dict[str, site.SitePage], hashes: dict[str, str], root: Path) -> list[str]:
    """Resolve all website links against safe, inventoried local source bytes."""
    errors = []
    anchors = {name: page.ids for name, page in pages.items()}
    for name, page in pages.items():
        for target, fragment in page.references:
            if target not in hashes:
                errors.append(f'broken site link: {name} -> {target}')
                continue
            if not fragment:
                continue
            if target.endswith('.md') and target not in anchors:
                anchors[target] = heading_anchors((root / target).read_text(encoding='utf-8'))
            if fragment not in anchors.get(target, set()):
                errors.append(f'broken site fragment: {name} -> {target}#{fragment}')

    copies = hashes.keys() & site.PLOT_HASHES.keys()
    if copies:
        try:
            registry = 'data/claim-registry.json'
            if registry not in hashes:
                raise ValueError('missing figure provenance')
            declared = json.loads((root / registry).read_bytes())['figures']
            originals = {figure['path'] for figure in declared}
        except (KeyError, TypeError, ValueError):
            return errors + ['invalid source register for site figures']
        for copy in copies:
            original = 'figures/' + Path(copy).name
            if original not in originals or hashes.get(original) != hashes[copy]:
                errors.append(f'site figure differs from the registered original: {copy}')
    return errors


def audit_directory(root: Path) -> dict:
    root = root.resolve()
    findings = []
    manifest = root / 'release-files.json'
    try:
        names = json.loads(manifest.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return {'status': 'FAIL', 'findings': ['missing or invalid explicit file inventory']}
    if (not isinstance(names, list) or not names or not all(safe_name(name) for name in names) or
            len(names) != len(set(names))):
        return {'status': 'FAIL', 'findings': ['unsafe, duplicated or empty source inventory']}
    actual = {p.relative_to(root).as_posix(): p for p in source_files(root)}
    if set(actual) != set(names):
        findings.append('actual source inventory differs from release-files.json')
    hashes = {}
    pages = {}
    for name, path in actual.items():
        if (path.is_symlink() or not path.resolve().is_relative_to(root) or
                any(getattr(part.lstat(), 'st_file_attributes', 0) & getattr(stat, 'FILE_ATTRIBUTE_REPARSE_POINT', 0)
                    for part in [path, *path.parents] if part != root and part.is_relative_to(root))):
            findings.append(f'linked or escaping source: {name}')
            continue
        payload = path.read_bytes()
        hashes[name] = hashlib.sha256(payload).hexdigest()
        problems = text_findings(name, payload, pages=pages)
        findings.extend(problems)
        if not problems and path.suffix == '.md':
            for raw in LINK.findall(payload.decode('utf-8')):
                target = unquote(raw.strip('<>'))
                parts = urlsplit(target)
                if parts.scheme or (not parts.path and not parts.fragment):
                    continue
                named = (path.parent / parts.path).resolve() if parts.path else path
                if not named.is_relative_to(root) or not named.exists():
                    findings.append(f'broken local link: {name}')
                elif parts.fragment and named.suffix == '.md' and named.is_file():
                    if parts.fragment not in heading_anchors(named.read_text(encoding='utf-8')):
                        findings.append(f'broken heading fragment: {name} -> {target}')
    findings.extend(site_references(pages, hashes, root))
    return {'status': 'PASS' if not findings else 'FAIL', 'files': hashes,
            'findings': sorted(set(findings))}


def metadata_findings(metadata: str, *, merge: bool = False) -> list[str]:
    """Allow the public owner and GitHub's public merge-service committer only."""
    fields = metadata.splitlines()
    if len(fields) < 4:
        return ['incomplete Git metadata']
    public_owner = lambda name, email: name == 'vda93' and bool(
        re.fullmatch(r'\d+\+vda93@users\.noreply\.github\.com', email))
    findings = []
    if not public_owner(fields[0], fields[1]):
        findings.append('unexpected Git author identity')
    if not public_owner(fields[2], fields[3]) and not (
            merge and fields[2] == 'GitHub' and fields[3] == 'noreply@github.com'):
        findings.append('unexpected Git committer identity')
    if any(pattern.search(metadata) for pattern in PRIVATE):
        findings.append('private-content pattern in Git metadata')
    return findings


def audit_git(root: Path) -> dict:
    def git(*args):
        return subprocess.check_output(['git', '-C', str(root), *args], stderr=subprocess.DEVNULL)
    findings = []
    try:
        revisions = git('rev-list', 'HEAD').decode().splitlines()
        roots = git('rev-list', '--max-parents=0', 'HEAD').decode().splitlines()
        if len(roots) != 1:
            findings.append('history must have one independently created root')
        approved_names = set(json.loads((root / 'release-files.json').read_text()))
        # Preserve the exact historical publication boundary after scoped de-publication.
        # Removed files are still scanned in every old commit, but cannot reappear in HEAD.
        archived_list = json.loads((root / 'archived-public-paths.json').read_text())
        if not valid_archive(archived_list, approved_names):
            findings.append('invalid curated-history path allowlist')
            archived_names = set()
        else:
            archived_names = set(archived_list)
        # Each retired path is accepted only in its original, separately frozen ancestry.
        prior_revisions = set(git('rev-list', LAST_FOUR_STUDY_MAIN).decode().splitlines())
        ownership_revisions = set(git('rev-list', LAST_OWNERSHIP_MAIN).decode().splitlines())
        style_revisions = set(git('rev-list', LAST_OLD_STYLESHEET_HEAD).decode().splitlines())
        pre_expansion_style_revisions = set(
            git('rev-list', LAST_PRE_EXPANSION_STYLE_HEAD).decode().splitlines())
        pre_review_site_revisions = set(
            git('rev-list', LAST_PRE_REVIEW_SITE_HEAD).decode().splitlines())
        pre_responsive_style_revisions = set(
            git('rev-list', LAST_PRE_RESPONSIVE_STYLE_HEAD).decode().splitlines())
        combined_revisions = set(git('rev-list', LAST_COMBINED_STUDY_HEAD).decode().splitlines())
        card_layout_revisions = set(git('rev-list', LAST_CARD_LAYOUT_HEAD).decode().splitlines())
        pre_redesign_revisions = set(git('rev-list', LAST_PRE_REDESIGN_HEAD).decode().splitlines())
        guide_revisions = set(git('rev-list', LAST_SEPARATE_GUIDES_MAIN).decode().splitlines())
        original_retired_names = archived_names - {'docs/ownership.md'} - RETIRED_GUIDES
        if set(git('ls-files').decode().splitlines()) != approved_names:
            findings.append('tracked files differ from the exact public inventory')
        checked_blobs = set()
        for revision in revisions:
            allowed_history_names = set(approved_names)
            if revision in guide_revisions:
                allowed_history_names.update(archived_names & RETIRED_GUIDES)
            if revision in prior_revisions:
                allowed_history_names.update(original_retired_names)
            if revision in ownership_revisions and 'docs/ownership.md' in archived_names:
                allowed_history_names.add('docs/ownership.md')
            # NUL records preserve exact paths instead of relying on shell quoting.
            for record in git('ls-tree', '-rz', revision).split(b'\0'):
                if not record:
                    continue
                header, raw_name = record.split(b'\t', 1)
                mode, kind, oid = header.decode().split()
                name = raw_name.decode('utf-8')
                if mode != '100644' or kind != 'blob' or name not in allowed_history_names:
                    findings.append('unapproved type or path in publication history')
                    continue
                legacy = is_archived_site_blob(name, oid, revision,
                                               card_layout_revisions=card_layout_revisions,
                                               pre_redesign_revisions=pre_redesign_revisions,
                                               prior_style_revisions=style_revisions,
                                               pre_expansion_style_revisions=pre_expansion_style_revisions,
                                               pre_review_site_revisions=pre_review_site_revisions,
                                               pre_responsive_style_revisions=pre_responsive_style_revisions)
                if revision in combined_revisions and COMBINED_STUDY_BLOBS.get(name) == oid:
                    legacy = True
                # Path-specific rules must still run when a blob appears at a new path.
                key = (name, oid, legacy)
                if key not in checked_blobs:
                    findings.extend(text_findings(name, git('cat-file', 'blob', oid), archived_site=legacy))
                    checked_blobs.add(key)
            metadata = git('show', '-s', '--format=%an%n%ae%n%cn%n%ce%n%B', revision).decode('utf-8')
            parents = git('rev-list', '--parents', '-n', '1', revision).decode().split()
            findings.extend(metadata_findings(metadata, merge=len(parents) > 2))
    except (subprocess.CalledProcessError, OSError, ValueError, IndexError):
        return {'status': 'FAIL', 'findings': ['Git audit could not complete']}
    return {'status': 'PASS' if not findings else 'FAIL', 'commits': len(revisions),
            'root_commits': roots, 'unique_blobs_checked': len({oid for _, oid, _ in checked_blobs}), 'findings': sorted(set(findings))}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--history', action='store_true')
    args = parser.parse_args()
    result = {'directory': audit_directory(args.root)}
    if args.history:
        result['history'] = audit_git(args.root)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if all(item['status'] == 'PASS' for item in result.values()) else 1


if __name__ == '__main__':
    raise SystemExit(main())
