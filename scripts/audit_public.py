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

PUBLIC_ROOT = 'b9d53adbb24338aad58e0936e800c1e6651700bf'
TEXT_TYPES = {'.py', '.json', '.md', '.toml', '.svg', '.yml', '.yaml', '.txt'}
SOCIAL_PNG_FILE = 'docs/social-preview.png'
SOCIAL_PNG_BLOB = '22e0a624e4fa0f72f70c9a6c73c97f38e08fb643'
SOCIAL_PNG_LENGTH = 756807
SPECIAL = {'LICENSE', '.gitignore', '.gitattributes'}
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


def text_findings(name: str, payload: bytes, *,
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
    approved_site_path = name in site.PAGES or name in {site.CSS, site.MARKER}
    if (len(payload) > 600_000 or (Path(name).suffix not in TEXT_TYPES and
            name not in SPECIAL and not approved_site_path)):
        return [f'unsupported source type or size: {name}']
    try:
        text = payload.decode('utf-8')
    except UnicodeDecodeError:
        return [f'non-text source: {name}']
    findings = [f'private-content pattern in {name}' for pattern in PRIVATE if pattern.search(text)]
    if name in site.PAGES:
        page = site.SitePage(name, text)
        findings.extend(f'{name}: {error}' for error in page.errors)
        if pages is not None:
            pages[name] = page
    if name == site.CSS and hashlib.sha256(payload).hexdigest() != site.CSS_SHA256:
        findings.append('unreviewed site stylesheet')
    if name == site.MARKER and payload:
        findings.append('Pages marker must be empty')
    if name.startswith('docs/') and name.endswith('.svg'):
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
    def public_owner(name, email):
        return name in {'vda93', 'Andrew V'} and email == '89076509+vda93@users.noreply.github.com'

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
        if roots != [PUBLIC_ROOT]:
            findings.append('unexpected publication root')
        approved_names = set(json.loads((root / 'release-files.json').read_text()))
        if set(git('ls-files').decode().splitlines()) != approved_names:
            findings.append('tracked files differ from the exact public inventory')
        checked_blobs = set()
        for revision in revisions:
            # NUL records preserve exact paths instead of relying on shell quoting.
            for record in git('ls-tree', '-rz', revision).split(b'\0'):
                if not record:
                    continue
                header, raw_name = record.split(b'\t', 1)
                mode, kind, oid = header.decode().split()
                name = raw_name.decode('utf-8')
                if mode != '100644' or kind != 'blob' or name not in approved_names:
                    findings.append('unapproved type or path in publication history')
                    continue
                # Path-specific rules must still run when a blob appears at a new path.
                key = (name, oid)
                if key not in checked_blobs:
                    findings.extend(text_findings(name, git('cat-file', 'blob', oid)))
                    checked_blobs.add(key)
            metadata = git('show', '-s', '--format=%an%n%ae%n%cn%n%ce%n%B', revision).decode('utf-8')
            parents = git('rev-list', '--parents', '-n', '1', revision).decode().split()
            findings.extend(metadata_findings(metadata, merge=len(parents) > 2))
    except (subprocess.CalledProcessError, OSError, ValueError, IndexError):
        return {'status': 'FAIL', 'findings': ['Git audit could not complete']}
    return {'status': 'PASS' if not findings else 'FAIL', 'commits': len(revisions),
            'root_commits': roots, 'unique_blobs_checked': len({oid for _, oid in checked_blobs}), 'findings': sorted(set(findings))}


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
