
from ._bridge import call_matlab_function

def finishat(*args, nout=1, **kwargs):
    return call_matlab_function('finishat', *args, nout=nout, **kwargs)
