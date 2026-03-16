
from ._bridge import call_matlab_function

def rotmc2qc(*args, nout=1, **kwargs):
    return call_matlab_function('rotmc2qc', *args, nout=nout, **kwargs)
