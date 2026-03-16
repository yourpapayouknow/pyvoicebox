
from ._bridge import call_matlab_function

def qrdotdiv(*args, nout=1, **kwargs):
    return call_matlab_function('qrdotdiv', *args, nout=nout, **kwargs)
