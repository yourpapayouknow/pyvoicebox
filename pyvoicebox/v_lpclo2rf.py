
from ._bridge import call_matlab_function

def v_lpclo2rf(*args, nout=1, **kwargs):
    return call_matlab_function('v_lpclo2rf', *args, nout=nout, **kwargs)
