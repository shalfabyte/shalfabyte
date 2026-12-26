import os
P = {"index.html": "", "en/index.html": "../", "qibla/index.html": "../", "en/qibla/index.html": "../"}
MARK_OLD = '<span class="brand-mark" aria-hidden="true"><i></i></span>'
BADGE_OLD = '<div class="brand-badge" aria-hidden="true"><i></i></div>'
CSS_ADD = """
/* approved brand mark */
.brand-mark{width:auto;height:30px;border-radius:0;background:none;display:block}
.site-footer .brand-mark{height:32px;background:none}
.brand-badge{background:var(--green);overflow:hidden;padding:0}
.brand-badge img{width:100%;height:100%;object-fit:cover;display:block}
"""
for path, pre in P.items():
    if not os.path.exists(path):
        continue
    s = open(path, encoding="utf-8").read()
    s = s.replace(MARK_OLD, '<img class="brand-mark" src="%sassets/logo-mark.png" alt="" width="34" height="31">' % pre)
    s = s.replace(BADGE_OLD, '<div class="brand-badge"><img src="%sassets/icon.png" alt="ShalfaByte"></div>' % pre)
    open(path, "w", encoding="utf-8").write(s)
css = open("assets/style.css", encoding="utf-8").read()
if "approved brand mark" not in css:
    open("assets/style.css", "a", encoding="utf-8").write(CSS_ADD)
print("brand applied")
