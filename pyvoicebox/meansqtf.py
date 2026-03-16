
from ._bridge import call_matlab_function

def meansqtf(*args, nout=1, **kwargs):
    return call_matlab_function('meansqtf', *args, nout=nout, **kwargs)
