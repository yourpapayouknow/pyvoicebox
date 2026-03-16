
from ._bridge import call_matlab_function

def rsfft(*args, nout=1, **kwargs):
    return call_matlab_function('rsfft', *args, nout=nout, **kwargs)
