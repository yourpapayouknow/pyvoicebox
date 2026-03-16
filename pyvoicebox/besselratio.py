
from ._bridge import call_matlab_function

def besselratio(*args, nout=1, **kwargs):
    return call_matlab_function('besselratio', *args, nout=nout, **kwargs)
