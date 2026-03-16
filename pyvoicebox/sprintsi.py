
from ._bridge import call_matlab_function

def sprintsi(*args, nout=1, **kwargs):
    return call_matlab_function('sprintsi', *args, nout=nout, **kwargs)
