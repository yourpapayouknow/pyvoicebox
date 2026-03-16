
from ._bridge import call_matlab_function

def permutes(*args, nout=1, **kwargs):
    return call_matlab_function('permutes', *args, nout=nout, **kwargs)
