
from ._bridge import call_matlab_function

def fig2emf(*args, nout=1, **kwargs):
    return call_matlab_function('fig2emf', *args, nout=nout, **kwargs)
