import re
from django_hosts import patterns, host

host_patterns = patterns(
    "",
    host(re.sub(r"_", r"-", r"advocate_proj"), "advocate_proj.urls", name="advocate_proj"),
)
