
from ._bridge import call_matlab_function

def v_rotation(*args, nout=1, **kwargs):
    return call_matlab_function('v_rotation', *args, nout=nout, **kwargs)
