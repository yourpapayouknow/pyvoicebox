
from ._bridge import call_matlab_function

def v_normcdflog(*args, nout=1, **kwargs):
    return call_matlab_function('v_normcdflog', *args, nout=nout, **kwargs)
