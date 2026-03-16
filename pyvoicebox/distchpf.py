
from ._bridge import call_matlab_function

def distchpf(*args, nout=1, **kwargs):
    return call_matlab_function('distchpf', *args, nout=nout, **kwargs)
