
from ._bridge import call_matlab_function

def importsii(*args, nout=1, **kwargs):
    return call_matlab_function('importsii', *args, nout=nout, **kwargs)
