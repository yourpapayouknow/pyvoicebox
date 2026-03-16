
from ._bridge import call_matlab_function

def skew3d(*args, nout=1, **kwargs):
    return call_matlab_function('skew3d', *args, nout=nout, **kwargs)
