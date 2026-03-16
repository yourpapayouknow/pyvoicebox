
from ._bridge import call_matlab_function

def v_rsfft(*args, nout=1, **kwargs):
    return call_matlab_function('v_rsfft', *args, nout=nout, **kwargs)
