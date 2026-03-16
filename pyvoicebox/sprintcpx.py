
from ._bridge import call_matlab_function

def sprintcpx(*args, nout=1, **kwargs):
    return call_matlab_function('sprintcpx', *args, nout=nout, **kwargs)
