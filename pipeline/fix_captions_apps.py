"""fix_captions_apps.py <captions.srt>: extra caption fixes for Building AI Apps and Agents (run after fix_captions.py)."""
import re, sys
R = [(r"\bA\s+N\s+T\s+H\s+R\s+O\s+P\s+I\s+C\b", "ANTHROPIC"), (r"\bunderscore\s+A\s*P\s*I\s+underscore\s+K\s+E\s+Y\b", "_API_KEY"), (r"\bAPIError\s+(529|five)", r"API error \1"), (r"A\s+N\s+T\s+H\s+R\s+O\s+P\s+I\s+C\s+underscore\s+A\s+P\s+I\s+underscore\s+K\s+E\s+Y", "ANTHROPIC_API_KEY"),
     (r"\bA\s+P\s+I\s+status\s+error\b", "APIStatusError"), (r"\bA\s+P\s+I\s+error\b(?!\s+\d)", "APIError"),
     (r"\bA\s+P\s+I\b", "API"), (r"\bS\s+D\s+K\b", "SDK"), (r"\b[Mm]ax\s+tokens\b", "max_tokens"),
     (r"\bclient\s+dot\s+messages\s+dot\s+create\b", "client.messages.create"), (r"\bmessages\s+dot\s+create\b", "messages.create"),
     (r"\b[Oo]s\s+dot\s+environ\b", "os.environ"), (r"\bOpus\s+five\s+point\s+five\b", "Opus 5.5"), (r"\bsafe\s+ask\b", "safe_ask"),
     (r"\bf\s+string\b", "f-string"), (r"\bstop\s+reason\b", "stop_reason"),
     (r"\bend\s+turn\b", "end_turn"), (r"\bfour\s+oh\s+four\b", "404"), (r"\bfour\s+oh\s+one\b", "401"), (r"\bfive\s+two\s+nine\b", "529"),
     (r"\bauthentication\s+error\b", "AuthenticationError"), (r"\bnot\s+found\s+error\b", "NotFoundError")]
p = sys.argv[1]; t = open(p).read(); n0 = t.count("-->")
for a, b in R:
    t, n = re.subn(a, b, t)
    if n: print(a[:30], n)
assert t.count("-->") == n0
open(p, "w").write(t)
