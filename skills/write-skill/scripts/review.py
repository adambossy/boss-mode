#!/usr/bin/env python3
"""Run skill-creator's eval viewer on the files each run wrote.

Usage: review.py <skill-creator dir> <workspace> <other generate_review.py args...>

Each run's outputs/files/, from changes.py, shows first: every file as its own
output, named by its path. A Compare tab lays out each case's files in columns:
what the run started from, then each configuration's result. Markdown renders
as markdown.
"""
import json
import sys
from http.server import ThreadingHTTPServer
from pathlib import Path

viewer_dir = Path(sys.argv.pop(1)) / "eval-viewer"
sys.path.insert(0, str(viewer_dir))
import generate_review as gr  # noqa: E402

WORKSPACE = Path(sys.argv[1])

# Swaps each .md output's <pre> for sanitized HTML, including outputs the viewer
# draws later when the reviewer moves between runs.
RENDER = r"""
<script src="https://cdnjs.cloudflare.com/ajax/libs/marked/12.0.2/marked.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/dompurify/3.1.6/purify.min.js"></script>
<style>
  .md-render { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; font-size: 0.875rem; line-height: 1.55; }
  .md-render code { font-size: 0.8125rem; background: rgba(127,127,127,0.12); padding: 0.1rem 0.3rem; border-radius: 3px; }
  .md-render ol, .md-render ul { padding-left: 1.6rem; }
  .md-render pre { background: rgba(127,127,127,0.08); padding: 0.5rem 0.75rem; border-radius: 4px; overflow-x: auto; }
  .md-render h1 { font-size: 1.3rem; } .md-render h2 { font-size: 1.1rem; } .md-render h3 { font-size: 1rem; }
</style>
<script>
  function renderMarkdown() {
    document.querySelectorAll(".output-file").forEach((f) => {
      const name = f.querySelector(".output-file-header span")?.textContent || "";
      const pre = f.querySelector(".output-file-content > pre");
      if (!name.endsWith(".md") || !pre) return;
      const div = document.createElement("div");
      div.className = "md-render";
      // Frontmatter reads as YAML, not as a setext heading between two rules.
      const text = pre.textContent.replace(/^---\n([\s\S]*?)\n---\n/, "```yaml\n$1\n```\n");
      div.innerHTML = DOMPurify.sanitize(marked.parse(text));
      pre.replaceWith(div);
    });
  }
  new MutationObserver(renderMarkdown).observe(document.body, { childList: true, subtree: true });
  renderMarkdown();
</script>
</body>"""

COMPARE = r"""
<style>
  .cmp-cases { display: flex; gap: 0.5rem; flex-wrap: wrap; margin-bottom: 0.75rem; }
  .cmp-cases button { border: 1px solid var(--border); background: var(--surface); padding: 0.3rem 0.7rem; border-radius: 4px; cursor: pointer; font-size: 0.8125rem; }
  .cmp-cases button.active { background: var(--accent, #2196f3); color: #fff; border-color: transparent; }
  .cmp-note { white-space: pre-wrap; font-size: 0.8125rem; color: var(--text-muted); margin-bottom: 0.75rem; }
  .cmp-file { margin-bottom: 1.5rem; }
  .cmp-file h3 { font-size: 0.95rem; margin: 0 0 0.4rem; font-family: ui-monospace, monospace; word-break: break-all; }
  .cmp-grid { display: grid; gap: 0.5rem; }
  .cmp-col { border: 1px solid var(--border); border-radius: 4px; min-width: 0; display: flex; flex-direction: column; }
  .cmp-head { padding: 0.35rem 0.5rem; border-bottom: 1px solid var(--border); font-size: 0.75rem; }
  .cmp-head b { display: block; font-size: 0.8125rem; }
  .cmp-head span { color: var(--text-muted); word-break: break-all; }
  .cmp-col pre { margin: 0; padding: 0.4rem 0; font-size: 0.75rem; line-height: 1.45; white-space: pre-wrap; word-break: break-word; overflow: auto; max-height: 70vh; }
  .cmp-col pre div { padding: 0 0.5rem; min-height: 1.45em; }
  .cmp-col pre .add { background: rgba(46, 160, 67, 0.18); }
  .cmp-col pre .del { background: rgba(248, 81, 73, 0.15); }
  .cmp-missing { padding: 1rem 0.5rem; color: var(--text-muted); font-style: italic; font-size: 0.8125rem; }
  .cmp-col.c1 .cmp-head { background: rgba(33, 150, 243, 0.08); }
  .cmp-col.c2 .cmp-head { background: rgba(255, 193, 7, 0.1); }
  @media (max-width: 900px) { .cmp-grid { grid-template-columns: 1fr !important; } }
</style>
<script>
  (function () {
    const tabs = document.getElementById("view-tabs");
    tabs.style.display = "flex";
    tabs.insertAdjacentHTML("beforeend", `<button class="view-tab" onclick="switchView('compare')">Compare</button>`);
    document.getElementById("panel-benchmark").insertAdjacentHTML("afterend",
      `<div class="view-panel" id="panel-compare"><div class="benchmark-view" id="compare-content"></div></div>`);
    const esc = (t) => escapeHtml(t);
    const lines = (t) => t.replace(/\n$/, "").split("\n");
    // Marks lines missing from `other`: added lines in a result, removed lines at the start.
    function pre(text, other, mark) {
      const seen = new Set(lines(other));
      return "<pre>" + lines(text).map((l) =>
        `<div${seen.has(l) ? "" : ` class="${mark}"`}>${esc(l) || " "}</div>`).join("") + "</pre>";
    }
    const head = (title, note) => `<div class="cmp-head"><b>${esc(title)}</b><span>${esc(note)}</span></div>`;
    function startCol(f) {
      if (f.kind === "new" && !f.from) return `<div class="cmp-col">${head("At the start", "")}<div class="cmp-missing">New file: nothing it started from</div></div>`;
      return `<div class="cmp-col">${head(f.kind === "new" ? "Copied from" : "At the start", f.from)}${pre(f.before, f.after, "del")}</div>`;
    }
    function resultCol(f, cfg, i) {
      const r = f.results[cfg];
      const title = cfg.replace(/_/g, " ");
      if (!r || r.kind === "deleted") return `<div class="cmp-col c${i + 1}">${head(title, "")}<div class="cmp-missing">${r ? "Deleted" : "Not written"}</div></div>`;
      const note = f.before === null ? "new file" : r.after === f.before ? "identical to the start" : "changed lines highlighted";
      return `<div class="cmp-col c${i + 1}">${head(title, note)}${pre(r.after, f.before ?? "", "add")}</div>`;
    }
    function show(i) {
      const c = COMPARE_DATA[i];
      let html = `<div class="cmp-cases">` + COMPARE_DATA.map((d, j) =>
        `<button class="${i === j ? "active" : ""}" onclick="cmpShow(${j})">${esc(d.name)}</button>`).join("") + `</div>`;
      html += `<div class="cmp-note">${esc(c.prompt)}</div>`;
      if (c.base) html += `<div class="cmp-note"><b>Compared with:</b> ${esc(c.base.files)} on ${esc(c.base.branch)} at ${esc(c.base.commit.slice(0, 7))}\n<b>Skills at the start:</b> ${esc(c.start_skills.join(", ") || "none")}</div>`;
      if (!c.files.length) html += `<div class="cmp-missing">No run wrote anything.</div>`;
      const cols = `grid-template-columns: repeat(${c.configs.length + 1}, minmax(0, 1fr))`;
      for (const f of c.files) {
        f.after = Object.values(f.results)[0]?.after ?? "";
        html += `<div class="cmp-file"><h3>${esc(f.path)}</h3><div class="cmp-grid" style="${cols}">`
          + startCol(f) + c.configs.map((cfg, k) => resultCol(f, cfg, k)).join("") + `</div></div>`;
      }
      document.getElementById("compare-content").innerHTML = html;
    }
    window.cmpShow = show;
    if (COMPARE_DATA.length) show(0);
  })();
</script>
"""


def read_changes(run_dir):
    path = run_dir / "outputs" / "files" / ".changes.json"
    return json.loads(path.read_text()) if path.is_file() else None


def compare_data():
    """Per eval case, each file a run wrote: what it started from and each configuration's result."""
    cases = []
    for meta_path in WORKSPACE.glob("*/eval_metadata.json"):
        meta, case = json.loads(meta_path.read_text()), meta_path.parent
        runs = {d.name: c for d in sorted(case.iterdir()) if d.is_dir() and (c := read_changes(d))}
        configs = sorted(runs, key=lambda n: (n != "with_skill", n))
        files = {}
        for cfg in configs:
            for f in runs[cfg]["files"]:
                entry = files.setdefault(f["path"], {"path": f["path"], "kind": f["kind"], "from": f["from"],
                                                     "before": f["before"], "results": {}})
                after = case / cfg / "outputs" / "files" / f["path"]
                entry["results"][cfg] = {"kind": f["kind"],
                                         "after": after.read_text(errors="replace") if after.is_file() else ""}
        first = runs[configs[0]] if configs else {}
        cases.append({"id": meta.get("eval_id", 0), "name": case.name, "prompt": meta.get("prompt", ""),
                      "configs": configs, "base": first.get("base"), "start_skills": first.get("start_skills", []),
                      "files": list(files.values())})
    return sorted(cases, key=lambda c: (c["id"], c["name"]))


# A browser's idle preconnect otherwise blocks the viewer's one-at-a-time server.
gr.HTTPServer = ThreadingHTTPServer

_build_run = gr.build_run


def build_run(root, run_dir):
    run = _build_run(root, run_dir)
    changes = read_changes(run_dir)
    if run and changes:
        folder = run_dir / "outputs" / "files"
        run["outputs"] = [dict(gr.embed_file(folder / f["path"]), name=f["path"])
                          for f in changes["files"] if f["kind"] != "deleted"] + run["outputs"]
    return run


gr.build_run = build_run

_generate_html = gr.generate_html


def generate_html(*a, **k):
    data = json.dumps(compare_data()).replace("</", "<\\/")
    page = f"<script>const COMPARE_DATA = {data};</script>" + COMPARE + RENDER
    return _generate_html(*a, **k).replace("</body>", page, 1)


gr.generate_html = generate_html
gr.main()
