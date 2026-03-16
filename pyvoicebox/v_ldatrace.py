
from ._bridge import call_matlab_function

def v_ldatrace(*args, nout=1, **kwargs):
    return call_matlab_function('v_ldatrace', *args, nout=nout, **kwargs)
