# pypurs: raw
def unsafeUnionFn(r1, r2):
    out = dict(r2)
    out.update(r1)
    return out
