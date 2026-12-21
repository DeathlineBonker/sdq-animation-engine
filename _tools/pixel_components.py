TOKENS={"#E0AA76","#C4834F","#7C9282","#3F5244","#FDF6E9","#F2E3C4","#F2D492","#C99A63","#1C1A18","#FBF9F5"}
LAYERS=["sky","light","far","mid","props","shadow","hero","focus","foreground","text"]
def hero(): return {"layer":"hero","skin":"#E0AA76","shirt":"#7C9282"}
def beat(name): return {"name":name,"layers":list(LAYERS),"hero":hero(),"colors":sorted(TOKENS)}
