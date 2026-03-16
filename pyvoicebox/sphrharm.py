
from ._bridge import call_matlab_function

def sphrharm(*args, nout=1, **kwargs):
    return call_matlab_function('sphrharm', *args, nout=nout, **kwargs)
