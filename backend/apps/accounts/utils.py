import re


def clean_mobile(value):
    return re.sub(r"[\s-]", "", value).removeprefix("+91")