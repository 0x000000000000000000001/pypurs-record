# pypurs: raw
def copyRecord(rec):
    return dict(rec)


def unsafeInsert(label):
    def _g1(a):
        def _g2(rec):
            rec[label] = a
            return rec

        return _g2

    return _g1


def unsafeModify(label):
    def _g1(f):
        def _g2(rec):
            rec[label] = f(rec[label])
            return rec

        return _g2

    return _g1


def unsafeDelete(label):
    def _g(rec):
        rec.pop(label, None)
        return rec

    return _g


def unsafeRename(l1):
    def _g1(l2):
        def _g2(rec):
            rec[l2] = rec.pop(l1)
            return rec

        return _g2

    return _g1
