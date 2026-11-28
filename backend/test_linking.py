"""A program that is one module of a course C program runs linked with it.

Assignment 5 has students write BigInt_add in assembly and build it with the
course's fib.c and bigint.c. These tests use small stand-ins for BigInt_add
rather than a working one, so no solution to the assignment lives here; the
stand-ins still exercise every path between the student's code and the C code.
"""
import unittest

from app import app
from assembler import AssemblyError, assemble_program
from linker import attach
from simulator import run_program

DASHES = '-' * 48 + '\n'

# Reports an overflow for every addition, so fib.c's output is fixed.
ALWAYS_OVERFLOW = '''
        .global BigInt_add
BigInt_add:
        mov     w0, 0
        ret
'''


def stdout_of(trace, step=-1):
    count = trace['stdout_states'][step]
    return bytes.fromhex(''.join(trace['stdout']['chunks'][:count])).decode()


class LinkedCase(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def post(self, source, events=(), limit=None):
        body = {'assembly_code': source, 'input_events': list(events)}
        if limit is not None:
            body['execution_limit'] = limit
        return self.client.post('/simulate', json=body).get_json()

    def run_with(self, source, text, limit=None):
        """Load, then answer fib.c's read of n, as the frontend does."""
        waiting = self.post(source, limit=limit)
        self.assertEqual(waiting['status']['state'], 'waiting', waiting.get('status'))
        event = {'request_id': waiting['status']['pending']['request_id'], 'text': text}
        return waiting, self.post(source, [event], limit=limit)


class LinkingTests(LinkedCase):
    def test_a_program_with_main_runs_on_its_own(self):
        program = attach(assemble_program('main:\n mov w0, 3\n ret\nBigInt_add:\n ret'))
        self.assertIsNone(program.harness)

    def test_a_bigint_add_module_is_linked(self):
        program = attach(assemble_program(ALWAYS_OVERFLOW))
        self.assertIsNotNone(program.harness)
        self.assertEqual(program.harness.target, program.symbols['BigInt_add'])

    def test_the_program_waits_for_n_before_any_student_instruction(self):
        waiting = self.post(ALWAYS_OVERFLOW)
        self.assertEqual(len(waiting['register_states']), 1)
        pending = waiting['status']['pending']
        self.assertEqual(pending['function'], 'scanf')
        self.assertIsNone(pending['line'])
        self.assertEqual(stdout_of(waiting), '')

    def test_fib_runs_to_the_end_around_the_students_function(self):
        _, trace = self.run_with(ALWAYS_OVERFLOW, '1')
        output = stdout_of(trace)
        self.assertTrue(output.startswith(DASHES + 'Fibonacci number 1:\n0000000000000001\n'), output)
        self.assertRegex(output, r'CPU time:  \d+\.\d{6} seconds\n')
        self.assertIn('Boundary test 1: Addition overflow\n', output)
        self.assertIn('Boundary test 10: Addition overflow\n', output)
        self.assertTrue(output.endswith('Stress test 19b: Addition overflow\n' + DASHES), output)
        self.assertEqual(trace['status']['state'], 'completed')
        self.assertEqual(trace['status']['returned']['value'], 0)

    def test_only_the_students_instructions_are_steps(self):
        _, trace = self.run_with(ALWAYS_OVERFLOW, '1')
        # fib.c with n = 1 adds 18 times in its boundary tests and 40 in its
        # stress tests, and each call is two instructions here.
        self.assertEqual(len(trace['register_states']), 1 + 2 * 58)
        self.assertEqual(set(trace['executed_lines'][1:]), {4, 5})
        program = assemble_program(ALWAYS_OVERFLOW)
        self.assertEqual(trace['register_states'][0][32], program.symbols['BigInt_add'])

    def test_each_call_is_a_frame_on_top_of_its_caller(self):
        _, trace = self.run_with(ALWAYS_OVERFLOW, '1')
        frames = trace['frame_states'][0]
        self.assertEqual([frame['name'] for frame in frames], ['main', 'BigInt_add'])
        self.assertEqual(frames[1]['entry_sp'], trace['register_states'][0][31])
        # A new call after the return is a new frame.
        self.assertNotEqual(trace['frame_states'][2][1]['id'], frames[1]['id'])

    def test_the_arguments_are_shown_as_pointers(self):
        _, trace = self.run_with(ALWAYS_OVERFLOW, '1')
        for register in (0, 1, 2):
            self.assertIn(register, trace['pointer_states'][0])

    def test_the_return_is_explained_and_the_callers_output_follows_it(self):
        _, trace = self.run_with(ALWAYS_OVERFLOW, '1')
        self.assertIn('returns to the caller', trace['explanations'][2])
        self.assertIn('calls BigInt_add again', trace['explanations'][2])
        self.assertNotIn('Boundary test 2a', stdout_of(trace, 1))
        self.assertIn('Boundary test 1: Addition overflow\nBoundary test 2a: ', stdout_of(trace, 2))
        self.assertIn('main returned 0', trace['explanations'][-1])

    def test_the_bigints_are_large_but_sent_compactly(self):
        _, trace = self.run_with(ALWAYS_OVERFLOW, '1')
        heap = trace['heap_allocations']
        live = [heap['versions'][index] for index in trace['heap_states'][0]]
        self.assertEqual([allocation['size'] for allocation in live], [262152] * 3)
        for allocation in live:
            self.assertLess(len(allocation['chunks']), 8)

    def test_a_failed_addition_ends_the_program_as_fib_c_does(self):
        _, trace = self.run_with(ALWAYS_OVERFLOW, '5')
        self.assertEqual(stdout_of(trace), DASHES + 'Addition overflow\n')
        self.assertEqual(trace['status']['returned']['value'], 1)
        self.assertIn('main returned 1', trace['explanations'][-1])

    def test_input_that_is_not_a_number(self):
        _, trace = self.run_with(ALWAYS_OVERFLOW, 'many')
        self.assertEqual(stdout_of(trace), 'Argument must be an integer\n')
        self.assertEqual(trace['status']['returned']['value'], 1)
        self.assertEqual(len(trace['register_states']), 1)

    def test_a_run_longer_than_the_trace_finishes_unrecorded(self):
        _, trace = self.run_with(ALWAYS_OVERFLOW, '1', limit=10)
        self.assertEqual(len(trace['register_states']), 12)
        self.assertEqual(trace['status']['state'], 'completed')
        self.assertTrue(stdout_of(trace).endswith('Stress test 19b: Addition overflow\n' + DASHES))
        self.assertIn('without being recorded', trace['explanations'][-1])
        self.assertEqual(trace['frame_states'][-1][-1]['name'], 'main')


class LinkedFailureTests(LinkedCase):
    def test_a_call_that_never_returns_stops_at_the_limit(self):
        _, trace = self.run_with('.global BigInt_add\nBigInt_add:\n b BigInt_add\n', '3', limit=50)
        self.assertEqual(trace['status']['state'], 'execution_limit')
        self.assertEqual(len(trace['register_states']), 51)

    def test_an_unrestored_callee_saved_register_is_named(self):
        source = '''
        .global BigInt_add
BigInt_add:
        mov     x19, 1
        mov     x20, 1
        mov     x21, 1
        mov     w0, 0
        ret
'''
        _, trace = self.run_with(source, '1')
        self.assertEqual(trace['status']['state'], 'error')
        suggestion = trace['error_info']['suggestion']
        self.assertIn('x19', suggestion)
        self.assertIn('save the ones you use on the stack', suggestion)

    def test_a_return_to_a_bad_address_is_reported_at_the_ret(self):
        source = '.global BigInt_add\nBigInt_add:\n mov x30, 64\n ret\n'
        _, trace = self.run_with(source, '1')
        self.assertEqual(trace['status']['state'], 'error')
        self.assertEqual(trace['error_info']['line'], 4)


class AssemblerConventionTests(unittest.TestCase):
    """GNU assembler conventions the assignment's files rely on."""

    def test_req_names_a_register(self):
        program = assemble_program(
            'OSUM .req x21\nulCarry .req x22\nmov OSUM, 1\nadd ULCARRY, osum, 2\n'
            '.unreq OSUM\nmov x0, x21\n')
        self.assertEqual([statement.text for statement in program.instructions.values()],
                         ['mov x21, 1', 'add x22, x21, 2', 'mov x0, x21'])

    def test_req_needs_a_register(self):
        with self.assertRaises(AssemblyError) as caught:
            assemble_program('COUNT .req 5\n')
        self.assertEqual(caught.exception.line, 1)

    def test_a_named_immediate_that_needs_a_shift(self):
        program = assemble_program('.equ MAX_DIGITS, 32768\n.equ BYTES, MAX_DIGITS * 8\n'
                                   'cmp x0, MAX_DIGITS\nadd x1, x1, BYTES\nsub x2, x2, 16')
        texts = [statement.text for statement in program.instructions.values()]
        self.assertEqual(texts, ['cmp x0, #8, lsl #12', 'add x1, x1, #64, lsl #12', 'sub x2, x2, 16'])

    def test_calloc_and_memset(self):
        trace = run_program(assemble_program(
            'main:\n str x30, [sp, -16]!\n mov x0, 4\n mov x1, 8\n bl calloc\n'
            ' mov x19, x0\n mov w1, 0xab\n mov x2, 3\n bl memset\n ldr x30, [sp], 16\n ret'))
        heap = trace[7]
        contents = [heap['versions'][index] for index in trace[6][-1]]
        self.assertEqual(contents[0]['size'], 32)
        self.assertEqual(heap['chunks'][contents[0]['chunks'][0]], 'ababab' + '00' * 29)


if __name__ == '__main__':
    unittest.main()
