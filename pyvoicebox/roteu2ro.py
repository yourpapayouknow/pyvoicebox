
from ._bridge import call_matlab_function

def roteu2ro(*args, nout=1, **kwargs):
    return call_matlab_function('roteu2ro', *args, nout=nout, **kwargs)
