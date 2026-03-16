
from ._bridge import call_matlab_function

def writewav(*args, nout=1, **kwargs):
    return call_matlab_function('writewav', *args, nout=nout, **kwargs)
