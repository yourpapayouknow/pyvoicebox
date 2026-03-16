
from ._bridge import call_matlab_function

def v_lpccovar(*args, nout=1, **kwargs):
    return call_matlab_function('v_lpccovar', *args, nout=nout, **kwargs)
