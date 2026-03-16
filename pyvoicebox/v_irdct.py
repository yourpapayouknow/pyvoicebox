
from ._bridge import call_matlab_function

def v_irdct(*args, nout=1, **kwargs):
    return call_matlab_function('v_irdct', *args, nout=nout, **kwargs)
