
from ._bridge import call_matlab_function

def Contents(*args, nout=1, **kwargs):
    return call_matlab_function('Contents', *args, nout=nout, **kwargs)
