
def run(data):
    inventories=[]
    for side in ("previous","current"):
        rows=data[side]
        if not isinstance(rows,list) or len(rows)>4000:
            raise ValueError("inventory")
        registered={}
        for row in rows:
            name,owner=row["tool"],row["plugin"]
            if any(not isinstance(x,str) or not x for x in (name,owner)) or name in registered:
                raise ValueError("tool ownership")
            registered[name]=owner
        inventories.append(registered)
    a,b=inventories
    return dict(added=sorted(b.keys()-a.keys()),removed=sorted(a.keys()-b.keys()),
                ownership_changes=[dict(tool=k,previous=a[k],current=b[k]) for k in sorted(a.keys()&b.keys()) if a[k]!=b[k]])
