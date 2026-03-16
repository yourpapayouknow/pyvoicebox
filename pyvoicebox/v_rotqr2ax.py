
from ._bridge import call_matlab_function

def v_rotqr2ax(*args, nout=1, **kwargs):
    return call_matlab_function('v_rotqr2ax', *args, nout=nout, **kwargs)
