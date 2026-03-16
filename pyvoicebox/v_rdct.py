
from ._bridge import call_matlab_function

def v_rdct(*args, nout=1, **kwargs):
    return call_matlab_function('v_rdct', *args, nout=nout, **kwargs)
