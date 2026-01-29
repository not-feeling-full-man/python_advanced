from datetime import datetime
from typing import Dict, Any


import sqlalchemy
from sqlalchemy.orm import DeclarativeBase, Mapped
from sqlalchemy.sql import func
from sqlalchemy import Column, String, DateTime, Integer, Text
from sqlalchemy import select




class Base(DeclarativeBase):
    pass


class LogsDB(Base):
    __tablename__ = 'logs'
    # {asctime:s} {levelname} {name} {module}.py {funcName}:{lineno} {message}
    id: Mapped[int] = Column(Integer, primary_key=True)
    asctime: Mapped[datetime] = Column(DateTime, nullable=False)
    level_name: Mapped[str] = Column(String(500), nullable=False)
    logger_name: Mapped[str] = Column(String(500), nullable=False)
    module: Mapped[str] = Column(String(500), nullable=False)
    funcname: Mapped[str] = Column(String(500), nullable=False)
    lineno: Mapped[int] = Column(Integer, nullable=False)
    message: Mapped[str] = Column(Text, nullable=False)


    def __repr__(self):
        zstr: str = (f'id: {self.id}, DateTime: {self.asctime}, Logger Name: {self.logger_name},'
                     f' Level: {self.level_name}, Module: {self.module}, Func Name: {self.funcname},'
                     f' LineN: {self.lineno}, Message: {self.message}')
        return zstr

    @classmethod
    def crete_db(cls):
        Base.metadata.create_all(engine)

    @classmethod
    def select_all_records(cls):
        return session.query(LogsDB).all()

    @classmethod
    def insert_record(cls, inp_record_dict: Dict[str, Any]) -> bool:
        db_log.debug(f'Input dict: {inp_record_dict}')
        inp_record_dict['asctime'] = datetime.strptime(inp_record_dict['asctime'], '%Y-%m-%d %H:%M:%S')
        try:
            record = LogsDB(**inp_record_dict)
            db_log.debug(f'Input record: {record}')
            session.add(record)
            session.commit()
        except sqlalchemy.exc.DBAPIError as exc:
            db_log.error(f'DBAPIError occurred during inserting to {LogsDB.__table__}. Error: {exc}')
            session.rollback()
            return False
        except sqlalchemy.orm.exc as exc:
            db_log.error(f'ORM SQL Error occurred during inserting to {LogsDB.__table__}. Error: {exc}')
            session.rollback()
            return False
        except Exception as exc:
            db_log.error(f'Error occurred during inserting to {LogsDB.__table__}. Error: {exc}')
            session.rollback()
            return False
        else:
            return True

    @classmethod
    def truncate_table(cls):
        Base.metadata.drop_all(bind=engine, tables=[LogsDB.__table__])
        Base.metadata.create_all(bind=engine, tables=[LogsDB.__table__])

    @classmethod
    def session_close(cls):
        session.close()
        db_log.debug(f'Session Closed')

    @classmethod
    def count_records(cls) -> int:
        rows: int = session.scalar(select(func.count(LogsDB.id)))
        return rows




def main():

    z_record = {
        'asctime': datetime.now(),
        'level_name': 'INFO',
        'logger_name': 'test_logger',
        'module': 'test_module',
        'funcname': 'test_function',
        'lineno': 123,
        'message': 'This is a test log message'
    }

    LogsDB.truncate_table()
    LogsDB.insert_record(z_record)
    records = LogsDB.select_all_records()
    for record in records:
        print(record)


if __name__ == '__main__':
    from db_logger.logger import return_logger
    db_log = return_logger(logger_name='main', log_file_name='db_logs/dblog.log')
    from db_init import engine, session

    main()
else:
    from .db_logger.logger import return_logger
    db_log = return_logger(logger_name='main', log_file_name='db_logs/dblog.log')
    from .db_init import engine, session


