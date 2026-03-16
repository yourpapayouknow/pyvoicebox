
from ._bridge import call_matlab_function

def teager(*args, nout=1, **kwargs):
    return call_matlab_function('teager', *args, nout=nout, **kwargs)
