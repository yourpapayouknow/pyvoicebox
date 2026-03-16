
from ._bridge import call_matlab_function

def v_lpcss2zz(*args, nout=1, **kwargs):
    return call_matlab_function('v_lpcss2zz', *args, nout=nout, **kwargs)
