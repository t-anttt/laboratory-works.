import contextlib
import io
import random
import tempfile
import unittest
from unittest import mock
import json
from pathlib import Path

from lab_python_fp.field import field
from lab_python_fp.gen_random import gen_random
from lab_python_fp.unique import Unique
from lab_python_fp.sort import sort_with_lambda, sort_without_lambda
from lab_python_fp.print_result import print_result
from lab_python_fp.cm_timer import cm_timer_1, cm_timer_2
from lab_python_fp import process_data


class FieldTests(unittest.TestCase):
    def setUp(self):
        self.items = [{'a': 1, 'b': None}, {'a': None, 'b': 0}, {'c': 4}]

    def test_one_field_skips_none_and_missing(self):
        self.assertEqual(list(field(self.items, 'a')), [1])

    def test_multiple_fields_skips_none(self):
        self.assertEqual(list(field(self.items, 'a', 'b')), [{'a': 1}, {'b': 0}])

    def test_multiple_empty(self):
        self.assertEqual(list(field(self.items, 'missing', 'other')), [])

    def test_argument_required(self):
        with self.assertRaises(AssertionError):
            list(field(self.items))

    def test_lazy(self):
        x = field(self.items, 'a')
        self.assertEqual(next(x), 1)
        with self.assertRaises(StopIteration):
            next(x)


class GeneratorTests(unittest.TestCase):
    def test_g3_step_and_closed_endpoint(self):
        random.seed(3)
        values = list(gen_random(100, 1, 10, step=3))
        self.assertEqual(len(values), 100)
        self.assertTrue(set(values) <= {1, 4, 7, 10})
        self.assertIn(10, values)

    def test_one_possible_value(self):
        self.assertEqual(list(gen_random(5, 9, 9, step=2)), [9] * 5)

    def test_empty(self):
        self.assertEqual(list(gen_random(0, -1, 1)), [])

    def test_wrong_range(self):
        with self.assertRaises(ValueError):
            list(gen_random(1, 5, 1))

    def test_wrong_step(self):
        with self.assertRaises(ValueError):
            list(gen_random(1, 1, 5, step=0))

    def test_default_step(self):
        self.assertTrue(set(gen_random(30, 0, 5)) <= {0, 2, 4})


class UniqueTests(unittest.TestCase):
    def test_abs_number_unique(self):
        self.assertEqual(list(Unique([1, -1, 2, -2, -3, 3])), [1, 2, -3])

    def test_first_wins_negative(self):
        self.assertEqual(list(Unique([-2, 2])), [-2])

    def test_strings_default_case_sensitive(self):
        self.assertEqual(list(Unique(['a', 'A', 'a'])), ['a', 'A'])

    def test_strings_ignore_case(self):
        self.assertEqual(list(Unique(['a', 'A', 'b', 'B'], ignore_case=True)), ['a', 'b'])

    def test_accept_generator(self):
        self.assertEqual(list(Unique(x for x in [3, -3, 1])), [3, 1])

    def test_accept_unhashable(self):
        self.assertEqual(list(Unique([[1], [1], [2]])), [[1], [2]])

    def test_no_modification(self):
        x = ['a', 'A']
        self.assertEqual(list(Unique(x, ignore_case=True)), ['a'])
        self.assertEqual(x, ['a', 'A'])

    def test_wrong_ignore_case(self):
        with self.assertRaises(TypeError):
            Unique(['a'], ignore_case='yes')


class SortTests(unittest.TestCase):
    def test_two_methods_and_stability(self):
        values = [4, -30, 30, 100, -100, 123, 1, 0, -1, -4]
        expected = [123, 100, -100, -30, 30, 4, -4, 1, -1, 0]
        self.assertEqual(sort_with_lambda(values), expected)
        self.assertEqual(sort_without_lambda(values), expected)
        self.assertEqual(values[0], 4)


class DecoratorTests(unittest.TestCase):
    def test_print_and_return(self):
        @print_result
        def f():
            return {'a': 5}
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            result = f()
        self.assertEqual(result, {'a': 5})
        self.assertIn('a = 5', output.getvalue())
        self.assertIn('f\n', output.getvalue())

    def test_list_prints_column(self):
        @print_result
        def f():
            return [1, 2]
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            f()
        self.assertEqual(output.getvalue(), 'f\n1\n2\n')

    def test_arguments_and_metadata(self):
        @print_result
        def add(a, b):
            return a + b
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(add(2, 3), 5)
        self.assertEqual(add.__name__, 'add')


class TimerTests(unittest.TestCase):
    def test_class_timer(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            with cm_timer_1():
                pass
        self.assertIn('time:', output.getvalue())

    def test_contextlib_timer(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            with cm_timer_2():
                pass
        self.assertIn('time:', output.getvalue())

    def test_exception_not_swallowed(self):
        with contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaises(ValueError):
                with cm_timer_2():
                    raise ValueError('boom')


class ProcessDataTests(unittest.TestCase):
    def setUp(self):
        self.data = [{'job-name': 'Разработчик Python'}, {'job-name': 'разработчик Java'},
                     {'job-name': 'Разработчик Python'}, {'job-name': 'Инженер'}]

    def test_f1(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(process_data.f1(self.data), ['разработчик Java', 'Разработчик Python'])

    def test_f2(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(process_data.f2(['Инженер ПТО', 'разработчик Java']), ['разработчик Java'])

    def test_f3(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(process_data.f3(['Разработчик Python']), ['Разработчик Python со знанием английского'])

    def test_f4_gauss_round_and_zip(self):
        with contextlib.redirect_stdout(io.StringIO()):
            with mock.patch('lab_python_fp.process_data.random.gauss', return_value=12345.6):
                self.assertEqual(process_data.f4(['a', 'b']), [('a', 12346), ('b', 12346)])

    def test_f4_accepts_generator_without_losing_items(self):
        titles = (name for name in ['dev1', 'dev2', 'dev3', 'dev4'])
        with contextlib.redirect_stdout(io.StringIO()):
            with mock.patch('lab_python_fp.process_data.random.gauss', return_value=150000):
                result = process_data.f4(titles)
        self.assertEqual(result, [('dev1', 150000), ('dev2', 150000),
                                  ('dev3', 150000), ('dev4', 150000)])

    def test_file_validation(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'data.json'
            path.write_text(json.dumps({'job-name': 'test'}), encoding='utf-8')
            with self.assertRaises(ValueError):
                process_data.load_data(path)

    def test_demo_file_has_developers(self):
        path = Path(process_data.__file__).with_name('data_light.json')
        items = process_data.load_data(path)
        with contextlib.redirect_stdout(io.StringIO()):
            results = process_data.f2(process_data.f1(items))
        self.assertGreaterEqual(len(results), 3)


if __name__ == '__main__':
    unittest.main()
