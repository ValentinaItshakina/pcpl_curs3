import unittest

from Rk2.main import (
    Group,
    Student,
    StudentGroup,
    task1,
    task2,
    task3,
)


class TaskTests(unittest.TestCase):
    def setUp(self):
        self.groups = [
            Group(1, 'Группа-1'),
            Group(2, 'Группа-2'),
        ]
        self.students = [
            Student(1, 'Алексеев', 4.5, 1),
            Student(2, 'Петров', 3.8, 1),
            Student(3, 'Андреев', 4.9, 2),
        ]
        self.links = [
            StudentGroup(1, 1),
            StudentGroup(1, 2),
            StudentGroup(2, 3),
        ]

    def test_task1_finds_surnames_starting_with_a(self):
        result = task1(self.groups, self.students)

        self.assertEqual(
            result,
            [('Алексеев', 'Группа-1'), ('Андреев', 'Группа-2')],
        )

    def test_task2_returns_groups_sorted_by_minimum_score(self):
        result = task2(self.groups, self.students)

        self.assertEqual(
            result,
            [('Группа-1', 3.8), ('Группа-2', 4.9)],
        )

    def test_task3_returns_many_to_many_links_sorted_by_surname(self):
        result = task3(self.groups, self.students, self.links)

        self.assertEqual(
            result,
            [
                ('Алексеев', 4.5, 'Группа-1'),
                ('Андреев', 4.9, 'Группа-2'),
                ('Петров', 3.8, 'Группа-1'),
            ],
        )


if __name__ == '__main__':
    unittest.main()
