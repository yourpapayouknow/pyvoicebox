
from ._bridge import call_matlab_function

def v_lpczz2ss(*args, nout=1, **kwargs):
    return call_matlab_function('v_lpczz2ss', *args, nout=nout, **kwargs)
