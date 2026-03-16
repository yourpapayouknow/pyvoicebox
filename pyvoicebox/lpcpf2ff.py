
from ._bridge import call_matlab_function

def lpcpf2ff(*args, nout=1, **kwargs):
    return call_matlab_function('lpcpf2ff', *args, nout=nout, **kwargs)
