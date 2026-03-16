
from ._bridge import call_matlab_function

def qrpermute(*args, nout=1, **kwargs):
    return call_matlab_function('qrpermute', *args, nout=nout, **kwargs)
