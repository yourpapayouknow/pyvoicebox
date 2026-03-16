
from ._bridge import call_matlab_function

def readflac(*args, nout=1, **kwargs):
    return call_matlab_function('readflac', *args, nout=nout, **kwargs)
