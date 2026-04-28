from __future__ import print_function
import sys
from contextlib import contextmanager
from IPython.utils import io
from .__main__ import set_trace
from .__main__ import post_mortem


def update_stdout():
    # setup stdout to ensure output is available with nose
    pass


def sset_trace(frame=None, context=3):
    pass


def spost_mortem(tb=None):
    pass


def spm():
    pass


@contextmanager
def slaunch_ipdb_on_exception():
    pass
