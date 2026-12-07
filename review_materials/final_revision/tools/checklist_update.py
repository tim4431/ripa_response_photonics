"""Update one checklist item: python -I ck.py md ID status 'response' ['notes-append']
Sets the overview row status, the item's Status, the Response line; optionally appends to Notes."""
import re, sys
md, iid, status, resp = sys.argv[1:5]
note = sys.argv[5] if len(sys.argv) > 5 else None
t = open(md, encoding="utf-8").read()
# overview row
t, n1 = re.subn(r"(\| %s \|[^\n]*\| )[a-z ]+( \|)\n" % re.escape(iid), lambda m: m.group(1) + status + m.group(2) + "\n", t, count=1)
# item section
m = re.search(r"### %s\. .*?(?=\n### |\n## |\n---)" % re.escape(iid), t, re.S)
if not m or not n1:
    sys.exit("item %s not found" % iid)
sec = m.group(0)
sec2 = re.sub(r"(Status: )`[^`]*`", lambda mm: mm.group(1) + "`%s`" % status, sec, count=1)
if note:
    if "- Notes:" in sec2:
        sec2 = re.sub(r"(- Notes:[^\n]*)", lambda mm: mm.group(1) + " " + note, sec2, count=1)
    else:
        sec2 = sec2.replace("- Response:", "- Notes: " + note + "\n- Response:", 1)
sec2 = re.sub(r"- Response:[^\n]*", lambda mm: "- Response: " + resp, sec2, count=1)
t = t.replace(sec, sec2)
open(md, "w", encoding="utf-8", newline="\n").write(t)
print("updated", iid, status)
