
from ._bridge import call_matlab_function

def fig2pdf(*args, nout=1, **kwargs):
    return call_matlab_function('fig2pdf', *args, nout=nout, **kwargs)
