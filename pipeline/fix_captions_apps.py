"""fix_captions_apps.py <captions.srt>: extra caption fixes for Building AI Apps and Agents (run after fix_captions.py)."""
import re, sys
R = [(r"\bA\s+N\s+T\s+H\s+R\s+O\s+P\s+I\s+C\b", "ANTHROPIC"), (r"\bunderscore\s+A\s*P\s*I\s+underscore\s+K\s+E\s+Y\b", "_API_KEY"), (r"\bAPIError\s+(529|five)", r"API error \1"), (r"A\s+N\s+T\s+H\s+R\s+O\s+P\s+I\s+C\s+underscore\s+A\s+P\s+I\s+underscore\s+K\s+E\s+Y", "ANTHROPIC_API_KEY"),
     (r"\bA\s+P\s+I\s+status\s+error\b", "APIStatusError"), (r"\bA\s+P\s+I\s+error\b(?!\s+\d)", "APIError"),
     (r"\bA\s+P\s+I\b", "API"), (r"\bS\s+D\s+K\b", "SDK"), (r"\b[Mm]ax\s+tokens\b", "max_tokens"),
     (r"\bclient\s+dot\s+messages\s+dot\s+create\b", "client.messages.create"), (r"\bmessages\s+dot\s+create\b", "messages.create"),
     (r"\b[Oo]s\s+dot\s+environ\b", "os.environ"), (r"\bOpus\s+five\s+point\s+five\b", "Opus 5.5"), (r"\bsafe\s+ask\b", "safe_ask"),
     (r"\bf\s+string\b", "f-string"), (r"\bstop\s+reason\b", "stop_reason"),
     (r"\bend\s+turn\b", "end_turn"), (r"\bfour\s+oh\s+four\b", "404"), (r"\bfour\s+oh\s+one\b", "401"), (r"\bfive\s+two\s+nine\b", "529"),
     (r"\bauthentication\s+error\b", "AuthenticationError"), (r"\bnot\s+found\s+error\b", "NotFoundError"),
     (r"\b[Jj]son\s+dot\s+(loads|dumps|dump|load)\b", r"json.\1"), (r"\b[Oo]utput\s+config\b", "output_config"), (r"\b[Oo]utput\s+format\b", "output_format"),
     (r"\bclient\s+dot\s+messages\s+dot\s+parse\b", "client.messages.parse"), (r"\bmessages\s+dot\s+parse\b", "messages.parse"),
     (r"\b[Pp]arsed\s+output\b", "parsed_output"), (r"\b[Aa]dditional\s+properties\b", "additionalProperties"), (r"\bBase\s+Model\b", "BaseModel"),
     (r"\b([rp])\s+dot\s+(content|age)\b", r"\1.\2"), (r"\bJSON\s+decode\s+error\b", "JSONDecodeError"), (r"\bdot\s+get\b", ".get()"),
     (r"\btool\s+use\s+I\s+Ds?\b", "tool_use_id"), (r"\bI\s+D(s?)\b", r"ID\1"), (r"\bis\s+error\b", "is_error"),
     (r"\b[Gg]et\s+(stock|price)\b", r"get_\1"), (r"\b[Ss]earch\s+books\b", "search_books"), (r"\b[Rr]un\s+tool\b", "run_tool"), (r"\b[Ss]earch\s+handbook\b", "search_handbook"), (r"\bText\s+of\s+is\b", "text_of is"), (r"\b[Ll]ist\s+rooms\b", "list_rooms"), (r"\bmax\s+steps\b", "max_steps"), (r"\bSchool\s+agent\s+is\b", "SchoolAgent is"), (r"\bA\s+one\b(?!-)", "A1"), (r"\bB\s+two\b", "B2"), (r"\bfifteen\s+hundred\b", "15:00"), (r"\b[Ss]earch\s+notes\b", "search_notes"), (r"\b[Aa]dd\s+session\b", "add_session"), (r"\b[Ff]ree\s+time\s+(on\s+)?(Monday|Tuesday|Wednesday)\b", r"free_time \1\2")]
NUM = dict(one=1, two=2, three=3, four=4, five=5, six=6, seven=7, eight=8, nine=9)
R.append((r"\bN(\s+)(one|two|three|four|five)\b", lambda m: ("\n" if "\n" in m.group(1) else "") + "N" + str(NUM[m.group(2)])))
R.append((r"\bD(\s+)(one|two|three|four|five|six|seven|eight|nine)\b", lambda m: ("\n" if "\n" in m.group(1) else "") + "D" + str(NUM[m.group(2)])))
p = sys.argv[1]; t = open(p).read(); n0 = t.count("-->")
t = re.sub(r" D\n\n(\d+\n[^\n]+-->[^\n]+\n)(one|two|three|four|five|six|seven|eight|nine)\b", lambda m: "\n\n" + m.group(1) + "D" + str(NUM[m.group(2)]), t)
t = re.sub(r" N\n\n(\d+\n[^\n]+-->[^\n]+\n)(one|two|three|four|five)\b", lambda m: "\n\n" + m.group(1) + "N" + str(NUM[m.group(2)]), t)
for a, b in R:
    t, n = re.subn(a, b, t)
    if n: print(a[:30], n)
assert t.count("-->") == n0
open(p, "w").write(t)
