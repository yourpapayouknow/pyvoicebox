
from ._bridge import call_matlab_function

def ssubmmsev(*args, nout=1, **kwargs):
    return call_matlab_function('ssubmmsev', *args, nout=nout, **kwargs)
