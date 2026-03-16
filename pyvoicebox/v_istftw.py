
from ._bridge import call_matlab_function

def v_istftw(*args, nout=1, **kwargs):
    return call_matlab_function('v_istftw', *args, nout=nout, **kwargs)
