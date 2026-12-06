from sqlalchemy import create_engine
from sqlalchemy.sql import text


class TeacherTable:
    __scripts = {
        "select": text("SELECT * FROM teacher"),
        "select_by_id": text(
            "SELECT * FROM teacher WHERE teacher_id = :select_id"
        ),
        "delete_by_id": text(
            "DELETE FROM teacher WHERE teacher_id = :id_to_delete"
        ),
        "insert_new": text(
            "INSERT INTO teacher (teacher_id, email) "
            "VALUES (:new_id, :new_email)"
        ),
        "update_group": text(
            "UPDATE teacher SET group_id = :new_group_id "
            "WHERE teacher_id = :id_to_update"
        ),
    }

    def __init__(self, connection_string):
        self.__db = create_engine(connection_string)

    def get_teachers(self):
        return self.__db.execute(self.__scripts["select"]).fetchall()

    def get_teacher_by_id(self, id):
        return self.__db.execute(
            self.__scripts["select_by_id"],
            select_id=id
        ).fetchall()

    def delete(self, id):
        self.__db.execute(
            self.__scripts["delete_by_id"],
            id_to_delete=id
        )

    def create(self, teacher_id, email):
        self.__db.execute(
            self.__scripts["insert_new"],
            new_id=teacher_id,
            new_email=email
        )
        return teacher_id

    def update_group(self, id, group_id):
        self.__db.execute(
            self.__scripts["update_group"],
            new_group_id=group_id,
            id_to_update=id
        )
