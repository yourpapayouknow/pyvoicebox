
from ._bridge import call_matlab_function

def normcdflog(*args, nout=1, **kwargs):
    return call_matlab_function('normcdflog', *args, nout=nout, **kwargs)
