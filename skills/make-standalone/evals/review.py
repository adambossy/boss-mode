#!/usr/bin/env python3
"""Run skill-creator's eval viewer with .md outputs rendered as markdown.

Usage: review.py <skill-creator dir> <generate_review.py args...>
"""
import json
import subprocess
import sys
from http.server import ThreadingHTTPServer
from pathlib import Path

viewer_dir = Path(sys.argv.pop(1)) / "eval-viewer"
sys.path.insert(0, str(viewer_dir))
import generate_review as gr  # noqa: E402

WORKSPACE = Path(sys.argv[1])

# Swaps each .md output's <pre> for sanitized HTML, including outputs the viewer
# draws later when the reviewer moves between runs.
RENDER = """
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
      const text = pre.textContent.replace(/^---\\n([\\s\\S]*?)\\n---\\n/, "```yaml\\n$1\\n```\\n");
      div.innerHTML = DOMPurify.sanitize(marked.parse(text));
      pre.replaceWith(div);
    });
  }
  new MutationObserver(renderMarkdown).observe(document.body, { childList: true, subtree: true });
  renderMarkdown();
</script>
</body>"""

CONFIGS = ("with_skill", "without_skill")


def compare_data():
    """Per eval case, each copied file's origin and its copy with and without the skill."""
    cases = []
    for meta_path in WORKSPACE.glob("*/eval_metadata.json"):
        meta, case = json.loads(meta_path.read_text()), meta_path.parent
        configs = {}
        for cfg in CONFIGS:
            copied = case / cfg / "outputs" / "copied"
            if (copied / ".origins.json").is_file():
                origins = json.loads((copied / ".origins.json").read_text())
                configs[cfg] = {n: dict(origins[n], after=(copied / n).read_text(errors="replace"))
                                for n in (copied / ".order").read_text().split()}
        names = dict.fromkeys(n for c in configs.values() for n in c)
        # dest's skills in its first commit, before either run touched it.
        tracked = subprocess.run(["git", "-C", str(case / CONFIGS[0] / "run" / "dest"), "ls-tree", "-r", "--name-only", "HEAD"],
                                 capture_output=True, text=True).stdout.split()
        dest_skills = sorted({Path(t).parent.name for t in tracked if Path(t).name == "SKILL.md"})
        cases.append({"id": meta.get("eval_id", 0), "name": case.name, "prompt": meta.get("prompt", ""),
                      "dest_skills": dest_skills,
                      "files": [{"name": n, **{c: configs.get(c, {}).get(n) for c in CONFIGS}} for n in names]})
    return sorted(cases, key=lambda c: (c["id"], c["name"]))


# A Compare tab: per case, each copied file's origin beside its copy with and without the skill.
COMPARE = r"""
<style>
  .cmp-cases { display: flex; gap: 0.5rem; flex-wrap: wrap; margin-bottom: 0.75rem; }
  .cmp-cases button { border: 1px solid var(--border); background: var(--surface); padding: 0.3rem 0.7rem; border-radius: 4px; cursor: pointer; font-size: 0.8125rem; }
  .cmp-cases button.active { background: var(--accent, #2196f3); color: #fff; border-color: transparent; }
  .cmp-prompt { white-space: pre-wrap; font-size: 0.8125rem; color: var(--text-muted); margin-bottom: 1rem; }
  .cmp-file { margin-bottom: 1.5rem; }
  .cmp-file h3 { font-size: 0.95rem; margin: 0 0 0.4rem; font-family: ui-monospace, monospace; }
  .cmp-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 0.5rem; }
  .cmp-col { border: 1px solid var(--border); border-radius: 4px; min-width: 0; display: flex; flex-direction: column; }
  .cmp-head { padding: 0.35rem 0.5rem; border-bottom: 1px solid var(--border); font-size: 0.75rem; }
  .cmp-head b { display: block; font-size: 0.8125rem; }
  .cmp-head span { color: var(--text-muted); word-break: break-all; }
  .cmp-col pre { margin: 0; padding: 0.4rem 0; font-size: 0.75rem; line-height: 1.45; white-space: pre-wrap; word-break: break-word; overflow: auto; max-height: 70vh; }
  .cmp-col pre div { padding: 0 0.5rem; min-height: 1.45em; }
  .cmp-col pre .add { background: rgba(46, 160, 67, 0.18); }
  .cmp-col pre .del { background: rgba(248, 81, 73, 0.15); }
  .cmp-missing { padding: 1rem 0.5rem; color: var(--text-muted); font-style: italic; font-size: 0.8125rem; }
  .cmp-col.with .cmp-head { background: rgba(33, 150, 243, 0.08); }
  .cmp-col.without .cmp-head { background: rgba(255, 193, 7, 0.1); }
  @media (max-width: 900px) { .cmp-grid { grid-template-columns: 1fr; } }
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
    // Marks lines missing from `other`: added lines in a copy, removed lines in the original.
    function pre(text, other, mark) {
      const seen = new Set(lines(other));
      return "<pre>" + lines(text).map((l) =>
        `<div${seen.has(l) ? "" : ` class="${mark}"`}>${esc(l) || " "}</div>`).join("") + "</pre>";
    }
    function col(cls, title, file, before) {
      if (!file) return `<div class="cmp-col ${cls}"><div class="cmp-head"><b>${title}</b></div><div class="cmp-missing">Not copied</div></div>`;
      const note = file.label === "(no origin found)" ? "no origin found"
        : file.after === before ? "identical to the original" : "changed lines highlighted";
      return `<div class="cmp-col ${cls}"><div class="cmp-head"><b>${title}</b><span>${note}</span></div>${pre(file.after, before, "add")}</div>`;
    }
    function show(i) {
      const c = COMPARE_DATA[i];
      let html = `<div class="cmp-cases">` + COMPARE_DATA.map((d, j) =>
        `<button class="${i === j ? "active" : ""}" onclick="cmpShow(${j})">${esc(d.name)}</button>`).join("") + `</div>`;
      html += `<div class="cmp-prompt">${esc(c.prompt)}</div>`;
      html += `<div class="cmp-prompt"><b>Skills in dest before the run:</b> ${esc(c.dest_skills.join(", ") || "none")}</div>`;
      if (!c.files.length) html += `<div class="cmp-missing">Neither run copied anything.</div>`;
      for (const f of c.files) {
        const o = f.with_skill || f.without_skill;
        const before = o.label === "(no origin found)" ? "" : o.before;
        const after = (f.with_skill || f.without_skill).after;
        html += `<div class="cmp-file"><h3>${esc(f.name)}</h3><div class="cmp-grid">`;
        html += `<div class="cmp-col"><div class="cmp-head"><b>${where(o.label)}</b><span>${esc(o.label)}</span></div>`
          + (before ? pre(before, after, "del") : `<div class="cmp-missing">No original: written by the run</div>`) + `</div>`;
        html += col("with", "With skill", f.with_skill, before) + col("without", "Without skill", f.without_skill, before);
        html += `</div></div>`;
      }
      document.getElementById("compare-content").innerHTML = html;
    }
    // Where the original lives: the source repo, an installed plugin, or dest itself.
    function where(label) {
      if (label.startsWith("source/")) return "Original, in the source repo";
      if (label.startsWith("home/")) return "Original, in an installed plugin";
      if (label.startsWith("dest/")) return "In dest before the run";
      return "Original";
    }
    window.cmpShow = show;
    if (COMPARE_DATA.length) show(0);
  })();
</script>
"""


# A browser's idle preconnect otherwise blocks the viewer's one-at-a-time server.
gr.HTTPServer = ThreadingHTTPServer

# Files listed in outputs/copied/.order show first, each as its own output named by its path.
_build_run = gr.build_run


def build_run(root, run_dir):
    run = _build_run(root, run_dir)
    order = run_dir / "outputs" / "copied" / ".order"
    if run and order.is_file():
        copied = [dict(gr.embed_file(order.parent / n), name=n) for n in order.read_text().split()]
        run["outputs"] = copied + run["outputs"]
    return run


gr.build_run = build_run

_generate_html = gr.generate_html


def generate_html(*a, **k):
    data = json.dumps(compare_data()).replace("</", "<\\/")
    page = f"<script>const COMPARE_DATA = {data};</script>" + COMPARE + RENDER
    return _generate_html(*a, **k).replace("</body>", page, 1)


gr.generate_html = generate_html
gr.main()
