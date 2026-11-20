"""Validate the documentation in this repository against the document standard (CTMS-DOC-0043).

  python build/validate_docs.py [--json] [--no-fail] [--root PATH]

Reads only data published in the repository: rules/document_standard.yaml (the rules), rules/naming.yaml (the naming
convention) and rules/register_snapshot.yaml (the documents the register has issued). Needs PyYAML. Changes nothing.
Exit 1 when anything is non-compliant, so the build fails.
The table and diagram helpers below are also used by the register tooling that regenerates captions and the index,
so the build and the tooling cannot disagree about what a table or a diagram is.
"""
import json
import re
import sys
from pathlib import Path

import yaml

CAP_T = re.compile(r"^\*\*Table (\S+?)\. (.+)\*\*\s*$")
CAP_F = re.compile(r"^\*\*Figure (\S+?)\. (.+)\*\*\s*$")
META_RE = re.compile(r"^\*Provides: (.+)\*\s*$")
HEAD_RE = re.compile(r"^#{1,6}\s+(.*)$")
INDEX_FEATURES = {"table_index": "Table", "diagram_index": "Figure"}   # the generated index documents, by feature name
KIND_NAMES = {"flowchart": "Flowchart", "graph": "Flowchart", "sequencediagram": "Sequence diagram",
              "classdiagram": "Class diagram", "erdiagram": "Entity-relationship diagram",
              "statediagram": "State diagram", "gantt": "Gantt chart", "journey": "User journey", "pie": "Pie chart"}


# ---------------------------------------------------------------- shared helpers
def index_kind(path):
    """'Table' or 'Figure' if the file is one of the generated index documents, else None."""
    m = re.match(r"^CTMS-DOC-\d{4}_(\w+)\.md$", path.name)
    return INDEX_FEATURES.get(m.group(1)) if m else None


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def is_sep(line):
    return bool(re.match(r"^\|\s*:?-{2,}", line))


def find_tables(lines):
    """Yield (start, end) line indices of each markdown table, skipping fenced code."""
    i, fence = 0, False
    while i < len(lines):
        ln = lines[i]
        if ln.strip().startswith("```"):
            fence = not fence
        if not fence and ln.startswith("|") and i + 1 < len(lines) and is_sep(lines[i + 1]):
            j = i + 2
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            yield i, j
            i = j
            continue
        i += 1


def find_figures(lines):
    """Yield (start, end) of each mermaid fence; end is the line after the closing fence."""
    i = 0
    while i < len(lines):
        if lines[i].strip() == "```mermaid":
            j = i + 1
            while j < len(lines) and lines[j].strip() != "```":
                j += 1
            yield i, min(j + 1, len(lines))
            i = j + 1
            continue
        i += 1


def clean_heading(h):
    return re.sub(r"^\d+[a-z]?\.\s*", "", h).strip()


def heading_before(lines, s):
    fence = False
    for q in range(s - 1, -1, -1):
        if lines[q].strip().startswith("```"):
            fence = not fence
        if not fence:
            m = HEAD_RE.match(lines[q])
            if m:
                return clean_heading(m.group(1))
    return ""


def lead_in(lines, s, pos, cap_re):
    """Look back from line s over blanks, an optional Provides line and an optional caption.
    Returns (caption title or None, Provides match or None, index where the lead-in block starts)."""
    q = s - 1
    while q >= pos and lines[q].strip() == "":
        q -= 1
    meta = None
    if q >= pos and META_RE.match(lines[q]):
        meta = META_RE.match(lines[q])
        q -= 1
        while q >= pos and lines[q].strip() == "":
            q -= 1
    if q >= pos and cap_re.match(lines[q]):
        return cap_re.match(lines[q]).group(2), meta, q
    return None, None, s      # a Provides line without a caption is rebuilt with the caption


def split_doc(text):
    m = re.match(r"^(---\n.*?\n---\n)(.*)$", text, re.S)
    return (m.group(1), m.group(2)) if m else ("", text)


def doc_title(fm, fallback):
    m = re.search(r'(?m)^title:\s*"?(.*?)"?\s*$', fm)
    return m.group(1) if m else fallback


def diagram_kind(block):
    for ln in block[1:]:
        if ln.strip():
            return KIND_NAMES.get(ln.strip().split(" ")[0].lower(), "Diagram")
    return "Diagram"


def diagram_size(block, kind):
    body = "\n".join(block[1:-1])
    if kind == "Sequence diagram":
        parts = len(re.findall(r"(?m)^\s*participant\b", body))
        msgs = len(re.findall(r"-{1,2}>>|-{1,2}x|-{1,2}\)", body))
        return f"{parts} participants, {msgs} messages"
    nodes = set(re.findall(r"\b([A-Za-z_][A-Za-z0-9_]*)\s*(?:\[|\(|\{)", body))
    edges = len(re.findall(r"-{2,}>|-{2,}x|-\.+->|-\.-|={2,}>|-{3,}", body))
    return f"{len(nodes)} nodes, {edges} links"


def doc_files(root):
    """(path, short number, identifier) for the root standard and every numbered document, in number order."""
    out = [(root / "STANDARDS_NAMING_AND_STRUCTURE.md", "STD-001", "CTMS-STD-001")]
    for p in sorted(root.glob("docs/**/CTMS-DOC-*.md"), key=lambda q: q.name):
        n = re.match(r"CTMS-DOC-(\d{4})_", p.name)
        if n:
            out.append((p, n.group(1), f"CTMS-DOC-{n.group(1)}"))
    return out


# ---------------------------------------------------------------- the audit
def audit(root):
    rules_dir = root / "rules"
    STD = yaml.safe_load((rules_dir / "document_standard.yaml").read_text(encoding="utf-8"))
    NAMING = yaml.safe_load((rules_dir / "naming.yaml").read_text(encoding="utf-8"))
    REG = yaml.safe_load((rules_dir / "register_snapshot.yaml").read_text(encoding="utf-8")) or {}
    R, SID = STD["rules"], STD["standard"]
    out, ids = [], {"Table": set(), "Figure": set()}
    counts = {"tables": 0, "diagrams": 0}

    def flag(rule, where, item, msg):
        out.append(dict(rule=rule, document=where, item=item, problem=msg, requirement=R[rule]["text"]))

    def description(ident, label, meta, title):
        if not meta:
            flag("DR-04", ident, label, "no description line")
            return
        d, p = meta.group(1).strip(), R["DR-05"]
        if len(d) < p["min_chars"] or len(d) > p["max_chars"]:
            flag("DR-05", ident, label, f"description is {len(d)} characters; {p['min_chars']} to {p['max_chars']} required")
        for w in p["forbidden"]:
            if w.lower() in d.lower():
                flag("DR-05", ident, label, f"description contains '{w}'")
        if title and d.lower().rstrip(".") == title.lower().rstrip("."):
            flag("DR-05", ident, label, "description only repeats the title")
        if re.match(r"^\d+ rows; columns:", d):
            flag("DR-05", ident, label, "description is a generated size line, not a statement of what the item shows")

    docs = doc_files(root)
    for path, short, ident in docs:
        if index_kind(path):
            continue
        text = path.read_text(encoding="utf-8")
        fm_raw, body = split_doc(text)
        lines = body.split("\n")
        root_std = short == "STD-001"
        try:
            fm = (yaml.safe_load("\n".join(fm_raw.strip().split("\n")[1:-1])) or {}) if fm_raw else {}
        except yaml.YAMLError:
            fm = {}
            flag("DR-08", ident, "frontmatter", "frontmatter is not valid YAML")
        req = R["DR-08"]["root_required"] if root_std else R["DR-08"]["required"]
        for k in req:
            if k not in fm or fm[k] in (None, ""):
                flag("DR-08", ident, "frontmatter", f"missing key '{k}'")
        if "status" in fm and not re.match(R["DR-08"]["status_pattern"], str(fm["status"])):
            flag("DR-08", ident, "frontmatter", f"status '{fm['status']}' is not DRAFT, PROPOSED, APPROVED or SUPERSEDED")
        if not root_std:
            h1, fence = [], False
            for ln in lines:
                if ln.strip().startswith("```"):
                    fence = not fence
                if not fence and re.match(r"^# \S", ln):
                    h1.append(ln[2:].strip())
            if len(h1) != 1:
                flag("DR-09", ident, "headings", f"{len(h1)} level-1 headings; exactly one required")
            elif h1[0] != str(fm.get("title", "")).strip():
                flag("DR-09", ident, "headings", f"level-1 heading '{h1[0]}' differs from frontmatter title '{fm.get('title')}'")
            if (re.match(r"^CTMS-DOC-\d{4}_external_", path.name) and fm.get("channel") in R["DR-10"]["channels"]
                    and not fm.get("external_ref")):
                flag("DR-10", ident, "frontmatter", "external_ document has no external_ref")
        for k, (s, e) in enumerate(find_tables(lines), 1):
            counts["tables"] += 1
            tid = f"{short}.{k}"
            ids["Table"].add(tid)
            cap_title, meta, blk = lead_in(lines, s, 0, CAP_T)
            label = f"Table {tid}" + (f" '{cap_title}'" if cap_title else "")
            hc = cells(lines[s])
            if hc[0] not in R["DR-01"]["accepted_headers"]:
                flag("DR-01", ident, label, f"first column is '{hc[0]}', not an index column")
            if cap_title is None:
                flag("DR-02", ident, label, "no caption")
            elif CAP_T.match(lines[blk]).group(1) != tid:
                flag("DR-03", ident, label, f"caption number {CAP_T.match(lines[blk]).group(1)} should be {tid}")
            description(ident, label, meta, cap_title)
            if any(len(cells(r)) != len(hc) for r in lines[s + 2:e]):
                flag("DR-06", ident, label, "a row has a different number of cells from the header")
        for k, (s, e) in enumerate(find_figures(lines), 1):
            counts["diagrams"] += 1
            fid = f"{short}.{k}"
            ids["Figure"].add(fid)
            cap_title, meta, blk = lead_in(lines, s, 0, CAP_F)
            label = f"Figure {fid}" + (f" '{cap_title}'" if cap_title else "")
            if cap_title is None:
                flag("DR-02", ident, label, "no caption")
            elif CAP_F.match(lines[blk]).group(1) != fid:
                flag("DR-03", ident, label, f"caption number {CAP_F.match(lines[blk]).group(1)} should be {fid}")
            description(ident, label, meta, cap_title)
            kind = diagram_kind(lines[s:e])
            if kind not in R["DR-11"]["types"]:
                flag("DR-11", ident, label, f"diagram type '{kind}' is not a recognised mermaid type")
            nodes = int(re.match(r"(\d+) nodes", diagram_size(lines[s:e], kind)).group(1)) if kind != "Sequence diagram" else 0
            if nodes > R["DR-11"]["max_nodes"]:
                flag("DR-11", ident, label, f"{nodes} nodes; at most {R['DR-11']['max_nodes']}")

    # DR-07: each index document lists every table, or every diagram, once, grouped by the page that holds it, with a link
    idx_docs = {index_kind(p): (p, i) for p, _, i in docs if index_kind(p)}
    for kind in ("Table", "Figure"):
        if kind not in idx_docs:
            flag("DR-07", "-", f"{kind} index", "the index document does not exist")
            continue
        ipath, iident = idx_docs[kind]
        idx = ipath.read_text(encoding="utf-8")
        listed = set()
        for ln in idx.splitlines():
            m = re.match(r"^\| \[(\S+?)\]\((\S+?)(?:#\S*)?\) \|", ln)
            if m:
                listed.add(m.group(1))
                if not (ipath.parent / m.group(2)).resolve().exists():
                    flag("DR-07", iident, f"{kind} {m.group(1)}", f"link target {m.group(2)} does not exist")
        for x in sorted(ids[kind] - listed):
            flag("DR-07", iident, f"{kind} {x}", "not listed in the index")
        for x in sorted(listed - ids[kind]):
            flag("DR-07", iident, f"{kind} {x}", "listed in the index but not in any document")
        if "EXCEPTION:" in idx:
            flag("DR-07", iident, "index", f"{idx.count('EXCEPTION:')} items show as exceptions in the index")

    # DR-12 and DR-13: naming convention and register
    regs = {r["asset_no"]: r for r in REG.get("documents", [])}
    seen = set()
    chan_re, feat_re = re.compile(NAMING["channel_pattern"]), re.compile(NAMING["feature_pattern"])
    for path, short, ident in docs:
        if short == "STD-001":
            continue
        rel = str(path.relative_to(root)).replace("\\", "/")
        m = re.match(r"^docs/([^/]+)(?:/(internal|external))?/(CTMS-DOC-\d{4})_([a-z0-9_]+)\.md$", rel)
        if not m:
            flag("DR-13", ident, rel, "file path does not follow docs/<channel>[/internal|/external]/CTMS-DOC-NNNN_<feature>.md")
            continue
        channel, sub, _, feature = m.groups()
        if not chan_re.match(channel):
            flag("DR-13", ident, rel, f"channel '{channel}' does not match the naming convention")
        if not feat_re.match(feature):
            flag("DR-13", ident, rel, f"feature '{feature}' does not match the naming convention")
        for pre in NAMING["collation_prefixes"]:
            if feature.startswith(pre + "_") and sub != pre:
                flag("DR-13", ident, rel, f"feature starts {pre}_ but the document is not in the {pre}/ sub-folder")
        fm_raw, _ = split_doc(path.read_text(encoding="utf-8"))
        fmc = re.search(r"(?m)^channel:\s*(\S+)", fm_raw)
        if fmc and fmc.group(1) != channel:
            flag("DR-13", ident, rel, f"frontmatter channel '{fmc.group(1)}' differs from the folder channel '{channel}'")
        r = regs.get(ident)
        if r is None:
            flag("DR-12", ident, rel, "not in the register snapshot")
            continue
        seen.add(ident)
        if f"{r['rel_path']}/{path.name}" != rel:
            flag("DR-12", ident, rel, f"the register records {r['rel_path']}/{path.name}")
    for no, r in regs.items():
        if r["status"] != "RETIRED" and no not in seen:
            flag("DR-12", no, r["rel_path"], "registered and active but no file exists")

    # the standard's embedded YAML equals the published rules
    sid_short = SID[-4:]
    std_doc = next((p for p, s, _ in docs if s == sid_short), None)
    if std_doc is None:
        out.append(dict(rule="-", document=SID, item="standard", problem=f"{SID} is not in the repository",
                        requirement="The document standard must exist"))
    else:
        m = re.search(r"```yaml\n(.*?)\n```", std_doc.read_text(encoding="utf-8"), re.S)
        want = (rules_dir / "document_standard.yaml").read_text(encoding="utf-8")
        if not m or yaml.safe_load(m.group(1)) != yaml.safe_load(want):
            out.append(dict(rule="-", document=SID, item="embedded YAML",
                            problem="the YAML in the document differs from rules/document_standard.yaml",
                            requirement="The published rules and the standard must say the same"))
    return SID, counts, out


def main(argv=None, root=None):
    argv = sys.argv[1:] if argv is None else argv
    if root is None:
        root = Path(argv[argv.index("--root") + 1]) if "--root" in argv else Path(__file__).resolve().parents[1]
    sid, counts, out = audit(Path(root))
    ok = not out
    if "--json" in argv:
        print(json.dumps(dict(standard=sid, tables=counts["tables"], diagrams=counts["diagrams"], compliant=ok, findings=out), indent=2))
    else:
        by = {}
        for f in out:
            by.setdefault(f["rule"], []).append(f)
        for rule in sorted(by):
            print(f"\n{rule}  {by[rule][0]['requirement']}")
            for f in by[rule]:
                print(f"  NON-COMPLIANT {f['document']}  {f['item']}: {f['problem']}")
        print(f"\n{counts['tables']} tables and {counts['diagrams']} diagrams checked against {sid}: "
              + ("all compliant." if ok else f"{len(out)} non-compliances to remediate."))
    if not ok and "--no-fail" not in argv:
        sys.exit(1)


if __name__ == "__main__":
    main()
