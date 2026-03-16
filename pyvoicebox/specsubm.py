
from ._bridge import call_matlab_function

def specsubm(*args, nout=1, **kwargs):
    return call_matlab_function('specsubm', *args, nout=nout, **kwargs)
