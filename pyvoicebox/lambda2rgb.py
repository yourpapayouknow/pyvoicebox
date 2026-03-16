
from ._bridge import call_matlab_function

def lambda2rgb(*args, nout=1, **kwargs):
    return call_matlab_function('lambda2rgb', *args, nout=nout, **kwargs)
