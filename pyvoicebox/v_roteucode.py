
from ._bridge import call_matlab_function

def v_roteucode(*args, nout=1, **kwargs):
    return call_matlab_function('v_roteucode', *args, nout=nout, **kwargs)
