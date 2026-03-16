
from ._bridge import call_matlab_function

def v_fig2emf(*args, nout=1, **kwargs):
    return call_matlab_function('v_fig2emf', *args, nout=nout, **kwargs)
