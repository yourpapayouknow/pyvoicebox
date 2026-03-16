
from ._bridge import call_matlab_function

def v_lpczz2cc(*args, nout=1, **kwargs):
    return call_matlab_function('v_lpczz2cc', *args, nout=nout, **kwargs)
