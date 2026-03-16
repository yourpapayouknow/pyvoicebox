
from ._bridge import call_matlab_function

def wavread(*args, nout=1, **kwargs):
    return call_matlab_function('wavread', *args, nout=nout, **kwargs)
