import sys

CUTOFF = "2022-11-30T23:59:59Z"

inside_page = False
keep_page = False
buffer = []
keep_time = False

for line in sys.stdin:

    if "<page>" in line:
        inside_page = True
        keep_page = False
        keep_time = False
        buffer = []

    if inside_page:
        buffer.append(line)

        # Namespace filter
        if "<ns>1</ns>" in line or "<ns>4</ns>" in line or "<ns>5</ns>" in line:
            keep_page = True

        # Timestamp filter
        if "<timestamp>" in line:
            ts = line.strip().replace("<timestamp>", "").replace("</timestamp>", "")
            if ts > CUTOFF:
                keep_time = True

    if "</page>" in line and inside_page:
        if keep_page and keep_time:
            for l in buffer:
                sys.stdout.write(l)

        inside_page = False
        buffer = []