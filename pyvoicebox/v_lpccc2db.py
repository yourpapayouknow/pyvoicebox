
from ._bridge import call_matlab_function

def v_lpccc2db(*args, nout=1, **kwargs):
    return call_matlab_function('v_lpccc2db', *args, nout=nout, **kwargs)
