
from ._bridge import call_matlab_function

def schmitt(*args, nout=1, **kwargs):
    return call_matlab_function('schmitt', *args, nout=nout, **kwargs)
