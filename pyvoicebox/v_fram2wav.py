
from ._bridge import call_matlab_function

def v_fram2wav(*args, nout=1, **kwargs):
    return call_matlab_function('v_fram2wav', *args, nout=nout, **kwargs)
