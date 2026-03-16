
from ._bridge import call_matlab_function

def polygonxline(*args, nout=1, **kwargs):
    return call_matlab_function('polygonxline', *args, nout=nout, **kwargs)
