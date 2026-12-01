import intro_ai_u1 as u
META = dict(u.META, slug="sample30")
i = dict(u.S[0]); i["say"] = [u.S[0]["say"][0], u.S[0]["say"][1], "In this video, you'll learn what artificial intelligence really is, where it came from, and how every AI system works."]; i["at"] = [2, 2, 2, 2, 2]
b = dict(u.S[2]); b['say'] = b['say'][:3]; b['items'] = b['items'][:2]
S = [i, b]
