import re


def regexify_list(patterns: list, flags=re.I | re.M):
    return re.compile(r'(?:' + '|'.join(f'(?:{p})' for p in patterns) + r')', flags)
