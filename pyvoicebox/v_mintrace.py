
from ._bridge import call_matlab_function

def v_mintrace(*args, nout=1, **kwargs):
    return call_matlab_function('v_mintrace', *args, nout=nout, **kwargs)
