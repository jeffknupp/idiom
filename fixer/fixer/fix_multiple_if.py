from lib2to3.fixer_base import BaseFix
from lib2to3.patcomp import PatternCompiler

class FixMultipleIf(BaseFix):

    PATTERN = """
        or_test< comparison< name=any '==' value=any > ( 'or' comparison< name_two=any '==' value_two=any > ) + >
    """

    def transform(self, node, results):
        if results['name'] == results['name_two']:
            print results
