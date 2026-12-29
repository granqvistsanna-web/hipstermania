"""Låt MP4-spårets typsnittstabell ange Helvetica. SRT saknar stilmall."""
from pathlib import Path
import subprocess
import sys


def styled(source, target):
    ass = subprocess.check_output(
        ['ffmpeg', '-v', 'error', '-i', source, '-f', 'ass', '-'],
        encoding='utf-8')
    lines = ass.splitlines()
    for i, line in enumerate(lines):
        if line.startswith('Style: Default,'):
            fields = line.split(',')
            fields[1] = 'Helvetica'
            lines[i] = ','.join(fields)
            break
    else:
        raise ValueError('Standardstil saknas i textspåret')
    Path(target).write_text('\n'.join(lines) + '\n', encoding='utf-8')


if __name__ == '__main__':
    styled(*sys.argv[1:])
