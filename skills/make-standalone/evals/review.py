#!/usr/bin/env python3
"""Run skill-creator's eval viewer with .md outputs rendered as markdown.

Usage: review.py <skill-creator dir> <generate_review.py args...>
"""
import sys
from http.server import ThreadingHTTPServer
from pathlib import Path

viewer_dir = Path(sys.argv.pop(1)) / "eval-viewer"
sys.path.insert(0, str(viewer_dir))
import generate_review as gr  # noqa: E402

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
gr.generate_html = lambda *a, **k: _generate_html(*a, **k).replace("</body>", RENDER, 1)
gr.main()
