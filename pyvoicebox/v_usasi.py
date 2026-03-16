
from ._bridge import call_matlab_function

def v_usasi(*args, nout=1, **kwargs):
    return call_matlab_function('v_usasi', *args, nout=nout, **kwargs)
