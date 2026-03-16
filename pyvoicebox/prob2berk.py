
from ._bridge import call_matlab_function

def prob2berk(*args, nout=1, **kwargs):
    return call_matlab_function('prob2berk', *args, nout=nout, **kwargs)
