
from ._bridge import call_matlab_function

def writehtk(*args, nout=1, **kwargs):
    return call_matlab_function('writehtk', *args, nout=nout, **kwargs)
