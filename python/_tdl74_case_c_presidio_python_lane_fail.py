"""TDL-74 Case C — intentional syntax error so the Python presidio lane fails (tool error).

Not a PII finding. semgrep-pii ignores this path via .semgrepignore so TypeScript / semgrep lanes stay clean.
"""

def _tdl74_incomplete_syntax(