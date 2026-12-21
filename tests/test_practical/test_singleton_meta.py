import time
import unittest
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

from a3py.practical import singleton_meta


class T(unittest.TestCase):
    def test__success(self):
        class A:
            pass

        class B(metaclass=singleton_meta.SingletonMeta):
            pass

        a1 = A()
        a2 = A()
        b1 = B()
        b2 = B()
        self.assertNotEqual(id(a1), id(a2))
        self.assertEqual(id(b1), id(b2))

    def test__subclasses_have_independent_instances(self):
        class Base(metaclass=singleton_meta.SingletonMeta):
            pass

        class Child(Base):
            pass

        self.assertIs(Base(), Base())
        self.assertIs(Child(), Child())
        self.assertIsNot(Base(), Child())

    def test__multithreaded_single_instance(self):
        class Service(metaclass=singleton_meta.SingletonMeta):
            def __init__(self) -> None:
                time.sleep(0.01)

        worker_count = 8
        barrier = Barrier(worker_count)

        def create_instance(_: int) -> Service:
            barrier.wait()
            return Service()

        with ThreadPoolExecutor(max_workers=worker_count) as pool:
            instances = list(pool.map(create_instance, range(worker_count * 2)))

        self.assertTrue(all(inst is instances[0] for inst in instances))
