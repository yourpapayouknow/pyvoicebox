
from ._bridge import call_matlab_function

def v_besselratio(*args, nout=1, **kwargs):
    return call_matlab_function('v_besselratio', *args, nout=nout, **kwargs)
