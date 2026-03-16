
from ._bridge import call_matlab_function

def correlogram(*args, nout=1, **kwargs):
    return call_matlab_function('correlogram', *args, nout=nout, **kwargs)
