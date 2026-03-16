
from ._bridge import call_matlab_function

def lpcpf2rr(*args, nout=1, **kwargs):
    return call_matlab_function('lpcpf2rr', *args, nout=nout, **kwargs)
