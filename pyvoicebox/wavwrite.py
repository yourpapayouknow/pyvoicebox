
from ._bridge import call_matlab_function

def wavwrite(*args, nout=1, **kwargs):
    return call_matlab_function('wavwrite', *args, nout=nout, **kwargs)
