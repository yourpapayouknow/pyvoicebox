
from ._bridge import call_matlab_function

def distispf(*args, nout=1, **kwargs):
    return call_matlab_function('distispf', *args, nout=nout, **kwargs)
