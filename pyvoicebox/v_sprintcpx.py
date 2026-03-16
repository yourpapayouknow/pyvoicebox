
from ._bridge import call_matlab_function

def v_sprintcpx(*args, nout=1, **kwargs):
    return call_matlab_function('v_sprintcpx', *args, nout=nout, **kwargs)
