
from ._bridge import call_matlab_function

def v_fig2pdf(*args, nout=1, **kwargs):
    return call_matlab_function('v_fig2pdf', *args, nout=nout, **kwargs)
