import re
import os


RE_D = re.compile('(?:\*\d\.\d)|(?:\*\d+)')
RE_F = re.compile(b'(?:## Total Hours = \d+\.?\d?)')
count = 0
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "timelog.md"), "r+") as f:
    lines = f.readlines()
    for line in lines:
        search = RE_D.search(line)
        if search is not None:
            count+= float(search.group(0)[1:])

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "timelog.md"), "rb+") as f:
    lines = f.readlines()
    for line in lines:
        search = RE_F.search(line)
        if search is not None:
            f.seek(-len(search.group(0)), 1)
            strt = f"## Total Hours = {count}"
            f.write(str.encode(strt))

