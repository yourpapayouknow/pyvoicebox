
from ._bridge import call_matlab_function

def rotqr2qc(*args, nout=1, **kwargs):
    return call_matlab_function('rotqr2qc', *args, nout=nout, **kwargs)
