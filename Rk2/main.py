class Student:
    """Студент (сторона «много»)"""

    def __init__(self, id, fio, score, group_id):
        self.id = id
        self.fio = fio
        self.score = score
        self.group_id = group_id


class Group:
    """Группа (сторона «один»)"""

    def __init__(self, id, name):
        self.id = id
        self.name = name


class StudentGroup:
    """Связь многие-ко-многим между студентами и группами"""

    def __init__(self, group_id, student_id):
        self.group_id = group_id
        self.student_id = student_id


groups = [
    Group(1, 'ИУ5-21Б'),
    Group(2, 'ИУ6-22Б'),
    Group(3, 'ИУ7-23Б'),
]

students = [
    Student(1, 'Аристархов', 4.5, 1),
    Student(2, 'Петров', 3.8, 2),
    Student(3, 'Андреев', 4.9, 1),
    Student(4, 'Иванов', 4.0, 3),
]

students_groups = [
    StudentGroup(1, 1),
    StudentGroup(1, 3),
    StudentGroup(2, 2),
    StudentGroup(3, 4),
    StudentGroup(2, 1),
]


def one_to_many(groups_data, students_data):
    """Соединение данных один-ко-многим."""
    return [
        (student.fio, student.score, group.name)
        for group in groups_data
        for student in students_data
        if student.group_id == group.id
    ]


def many_to_many(groups_data, students_data, students_groups_data):
    """Соединение данных многие-ко-многим."""
    many_to_many_temp = [
        (group.name, relation.group_id, relation.student_id)
        for group in groups_data
        for relation in students_groups_data
        if group.id == relation.group_id
    ]
    return [
        (student.fio, student.score, group_name)
        for group_name, group_id, student_id in many_to_many_temp
        for student in students_data
        if student.id == student_id
    ]


def task1(groups_data, students_data, letter='А'):
    """Вывести студентов, чьи фамилии начинаются с указанной буквы."""
    return [
        (fio, group_name)
        for fio, score, group_name in one_to_many(groups_data, students_data)
        if fio.startswith(letter)
    ]


def task2(groups_data, students_data):
    """Получить группы с минимальным баллом студентов по возрастанию."""
    joined = one_to_many(groups_data, students_data)
    result = []

    for group in groups_data:
        group_students = [item for item in joined if item[2] == group.name]
        if group_students:
            result.append((group.name, min(item[1] for item in group_students)))

    return sorted(result, key=lambda item: item[1])


def task3(groups_data, students_data, students_groups_data):
    """Получить связи студента-группы, отсортированные по фамилии."""
    joined = many_to_many(groups_data, students_data, students_groups_data)
    return sorted(joined, key=lambda item: item[0])


def main():
    res_v1 = task1(groups, students)
    res_v2 = task2(groups, students)
    res_v3 = task3(groups, students, students_groups)

    print('Задание 1')
    print(res_v1)
    print('\nЗадание 2')
    print(res_v2)
    print('\nЗадание 3')
    print(res_v3)


if __name__ == '__main__':
    main()
