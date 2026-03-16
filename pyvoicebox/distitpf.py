
from ._bridge import call_matlab_function

def distitpf(*args, nout=1, **kwargs):
    return call_matlab_function('distitpf', *args, nout=nout, **kwargs)
