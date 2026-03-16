
from ._bridge import call_matlab_function

def xticksi(*args, nout=1, **kwargs):
    return call_matlab_function('xticksi', *args, nout=nout, **kwargs)
