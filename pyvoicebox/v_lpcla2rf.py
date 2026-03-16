
from ._bridge import call_matlab_function

def v_lpcla2rf(*args, nout=1, **kwargs):
    return call_matlab_function('v_lpcla2rf', *args, nout=nout, **kwargs)
