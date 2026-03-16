
from ._bridge import call_matlab_function

def v_lpcpf2cc(*args, nout=1, **kwargs):
    return call_matlab_function('v_lpcpf2cc', *args, nout=nout, **kwargs)
