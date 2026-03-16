
from ._bridge import call_matlab_function

def polygonarea(*args, nout=1, **kwargs):
    return call_matlab_function('polygonarea', *args, nout=nout, **kwargs)
