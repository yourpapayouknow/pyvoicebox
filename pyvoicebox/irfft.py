
from ._bridge import call_matlab_function

def irfft(*args, nout=1, **kwargs):
    return call_matlab_function('irfft', *args, nout=nout, **kwargs)
