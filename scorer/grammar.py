import language_tool_python

tool = language_tool_python.LanguageTool('en-US')

def grammar_and_spelling_score(text):
    matches = tool.check(text)
    grammar_errors = sum(1 for m in matches if m.ruleIssueType == 'grammar')
    spelling_errors = sum(1 for m in matches if m.ruleIssueType == 'misspelling')
    total_words = len(text.split()) or 1
    grammar_score = 1 - (grammar_errors / total_words)
    spelling_score = 1 - (spelling_errors / total_words)
    grammar_score = max(0, grammar_score)
    spelling_score = max(0, spelling_score)
    return grammar_score, spelling_score 