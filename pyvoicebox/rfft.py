
from ._bridge import call_matlab_function

def rfft(*args, nout=1, **kwargs):
    return call_matlab_function('rfft', *args, nout=nout, **kwargs)
