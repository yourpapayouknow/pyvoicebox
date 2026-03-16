
from ._bridge import call_matlab_function

def v_besselratioi(*args, nout=1, **kwargs):
    return call_matlab_function('v_besselratioi', *args, nout=nout, **kwargs)
