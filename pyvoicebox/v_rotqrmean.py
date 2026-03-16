
from ._bridge import call_matlab_function

def v_rotqrmean(*args, nout=1, **kwargs):
    return call_matlab_function('v_rotqrmean', *args, nout=nout, **kwargs)
