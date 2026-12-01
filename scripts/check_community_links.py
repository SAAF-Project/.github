"""Verify the opening Published documents table links to tracked files."""

import re
from pathlib import Path
import subprocess


REPOSITORY = Path(__file__).resolve().parents[1]
REQUIRED_TARGETS = ('SECURITY.md', '.github/PULL_REQUEST_TEMPLATE/standard-proposal.md',
                    'AUDIT-CRITERIA.md')
TABLE_START = re.compile(
    r'\A# SAAF organization community files\n\n'
    r'(?:[A-Za-z][^<>`\n]*\n)+\n'
    r'## Published documents\n\n\| File \| Purpose \|\n\| *--- *\| *--- *\|\n'
)
TABLE_ROW = re.compile(
    r'(?:\|[ \t]*)?\[(?P<label>`[A-Za-z0-9._ -]+`|[A-Za-z0-9._ -]+)\]'
    r'\((?P<target>[A-Za-z0-9._/-]+)\)[ \t]*\|[ \t]*[^|<>\n]+\|?'
)


def declared_links(text):
    """Read direct link declarations in the opening top-level Markdown table."""
    start = TABLE_START.match(text)
    if start is None:
        return set()
    targets = set()
    for line in text[start.end():].split('\n'):
        line = line.strip(' \t')
        if not line:
            break
        row = TABLE_ROW.fullmatch(line)
        if row is None or not any(char.isalnum() for char in row['label']):
            return set()
        targets.add(row['target'].removeprefix('./'))
    return targets


def main():
    listing = subprocess.check_output(['git', 'ls-files', '-z'], cwd=REPOSITORY)
    tracked = set(listing.split(b'\0'))
    index = REPOSITORY / 'README.md'
    if b'README.md' not in tracked or index.is_symlink() or not index.is_file():
        print('Community links: README.md must be a tracked file.')
        return 1

    links = declared_links(index.read_text(encoding='utf-8'))
    problems = []
    for target in sorted(links):
        file = REPOSITORY / target
        if target.encode() not in tracked or not file.is_file() or file.resolve() != file:
            problems.append(f'{target} must be a tracked file.')
    for target in REQUIRED_TARGETS:
        if target not in links:
            problems.append(f'README.md Published documents table needs a link to {target}.')
    if problems:
        print('\n'.join(problems))
        return 1
    print(f'Community links: verified all {len(links)} tracked destinations.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
