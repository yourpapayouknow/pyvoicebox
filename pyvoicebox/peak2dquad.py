
from ._bridge import call_matlab_function

def peak2dquad(*args, nout=1, **kwargs):
    return call_matlab_function('peak2dquad', *args, nout=nout, **kwargs)
