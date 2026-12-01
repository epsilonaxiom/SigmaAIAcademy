"""fix_captions.py <captions.srt>: replace phonetic TTS spellings with the real names. Run before finalize/push."""
import re, sys
R = [(r"\b([Xx]|y)\s+(train|test)\b", r"\1_\2"), (r"\b[Tt]rain\s+test\s+split\b", "train_test_split"), (r"\b[Pp]redict\s+proba\b", "predict_proba"),
     (r"\b[Mm]ake\s+pipeline\b", "make_pipeline"), (r"\b[Aa]rg\s+sort\b", "argsort"), (r"\bc\s+m\b", "cm"), (r"\b[Ee]xport\s+text\b", "export_text"),
     (r"\bto\s+num\s+pie\b", "to_numpy"), (r"\b[Nn]um\s+pie\b", "NumPy"), (r"\b[Pp]ie\s+torch\b", "PyTorch"), (r"\bA\s+I\b", "AI"),
     (r"\b[Rr]ead\s+C\s+S\s+V\b", "read_csv"), (r"\bC\s+S\s+V\b", "CSV"), (r"\b[Ii]\s+lock\b", "iloc"), (r"\b[Ll]ock\b", "loc"),
     (r"\b[Ii]s\s+n\s+a\b", "isna"), (r"\b[Dd]rop\s+n\s+a\b", "dropna"), (r"\b[Ff]ill\s+n\s+a\b", "fillna"), (r"\bn\s+unique\b", "nunique"),
     (r"\bs\s+t\s+r\b", "str"), (r"\bs\s+t\s+d\b", "std"), (r"\bd\s+f\b", "df"), (r"\b[Pp]\s+d\b", "pd"), (r"\b[Nn]an\b", "NaN"),
     (r"\b[Nn]\s+p\b", "np"), (r"\b[Dd]\s+types?\b", "dtype"), (r"\b[Aa]rg\s+max\b", "argmax"), (r"\blin\s+space\b", "linspace"),
     (r"\b[Gg]roup\s+by\b", "groupby"), (r"\b[Dd]ata\s+frames?\b", "DataFrame"), (r"\b(np|pd)\s+dot\s+(\w+)", r"\1.\2"), (r"\bscikit\s+learn\b", "scikit-learn"),
     (r"\b[Rr]ay[- ]loo\b", "ReLU")]
p = sys.argv[1]; t = open(p).read(); n0 = t.count("-->")
for a, b in R:
    t, n = re.subn(a, b, t)
    if n: print(a, n)
assert t.count("-->") == n0
open(p, "w").write(t)
