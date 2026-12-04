from TeacherTable import TeacherTable

db = TeacherTable("postgresql://myuser:mypassword@localhost:5432/mydatabase")


def test_db_connection():
    teachers = db.get_teachers()
    assert isinstance(teachers, list)


def test_add_teacher():
    teacher_id = 71717
    email = "piypiy@yahoo.com"

    existing_rows = db.get_teacher_by_id(teacher_id)
    if len(existing_rows) > 0:
        db.delete(teacher_id)

    db.create(teacher_id, email)

    rows = db.get_teacher_by_id(teacher_id)
    assert len(rows) == 1, "Преподаватель не был добавлен"
    assert rows[0].email == email, "Email не совпадает"

    db.delete(teacher_id)


def test_update_teacher():
    teacher_id = 71718
    email = "piypiy@yahoo.com"
    new_group_id = 52

    existing_rows = db.get_teacher_by_id(teacher_id)
    if len(existing_rows) > 0:
        db.delete(teacher_id)

    db.create(teacher_id, email)
    db.update_group(teacher_id, new_group_id)

    rows = db.get_teacher_by_id(teacher_id)
    assert rows[0].group_id == new_group_id, "group_id не обновился"

    db.delete(teacher_id)


def test_delete_teacher():
    teacher_id = 71719
    email = "test_delete_teacher@example.com"

    existing_rows = db.get_teacher_by_id(teacher_id)
    if len(existing_rows) > 0:
        db.delete(teacher_id)

    db.create(teacher_id, email)
    db.delete(teacher_id)

    rows = db.get_teacher_by_id(teacher_id)
    assert len(rows) == 0, "Преподаватель не был удален"
