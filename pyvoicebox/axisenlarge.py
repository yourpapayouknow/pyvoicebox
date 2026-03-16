
from ._bridge import call_matlab_function

def axisenlarge(*args, nout=1, **kwargs):
    return call_matlab_function('axisenlarge', *args, nout=nout, **kwargs)
