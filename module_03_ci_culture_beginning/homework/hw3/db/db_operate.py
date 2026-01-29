import random
from datetime import datetime, timedelta
from typing import Dict, Any

import sqlalchemy
from sqlalchemy.orm import DeclarativeBase, Mapped
from sqlalchemy.sql import func
from sqlalchemy import Column, String, Date, Integer
from sqlalchemy import select

from .db_init import engine, session


class Base(DeclarativeBase):
    pass


class Expenses(Base):
    __tablename__ = 'expenses'

    id: Mapped[int] = Column(Integer, primary_key=True)
    amount: Mapped[int] = Column(Integer, nullable=False)
    date: Mapped[datetime.date] = Column(Date, nullable=False)

    def __repr__(self):
        return f'id = {self.id}, date = {self.date}, amount = {self.amount}'

    @classmethod
    def select_all_records(cls):
        return session.query(Expenses).all()

    @classmethod
    def select_sum_by_year_month(cls, inp_year: int, inp_month: int = 0) -> Dict[Any, Any]:

        if inp_month == 0:  # no specific month provided. calc for the whole year
            from_date: datetime.date = datetime.strptime((str(inp_year) + '0101'), '%Y%m%d').date()
            till_date: datetime.date = datetime.strptime((str(inp_year) + '1231'), '%Y%m%d').date()
        else:
            str_mnth: str = '0' + str(inp_month) if inp_month < 10 else str(inp_month)
            str_date: str = str(inp_year) + str_mnth + '01'
            from_date: datetime.date = datetime.strptime(str_date, '%Y%m%d').date()
            if from_date.month == 12:
                till_date: datetime.date = from_date.replace(day=31)
            else:
                till_date: datetime.date = from_date.replace(month=from_date.month + 1) - timedelta(days=1)

        calc_sum_stmt = (select(func.sum(Expenses.amount))
                         .where(Expenses.date >= from_date)
                         .where(Expenses.date <= till_date)
                         )
        sum_records_stmt = (select(Expenses)
                            .where(Expenses.date >= from_date)
                            .where(Expenses.date <= till_date)
                            )

        calc_sum = session.execute(calc_sum_stmt).first()
        sum_records = session.execute(sum_records_stmt).all()

        return_dict: Dict[str, Any] = {'Total': calc_sum[0]}

        for record in sum_records:
            return_dict[record[0].id] = {'date': record[0].date, 'amount': record[0].amount}

        return return_dict

    @classmethod
    def select_amount_by_year_month_day(cls, inp_year: str, inp_month: str, inp_day: str) -> int | bool:
        """
        Select amount from table by:
            :param inp_year: Year
            :param inp_month: Month
            :param inp_day: Day
            :return:  Amount
        """
        try:
            z_month: str = inp_month if len(inp_month) == 2 else ('0' + inp_month)
            z_day: str = inp_day if len(inp_day) == 2 else ('0' + inp_day)
            zdate: str = inp_year + z_month + z_day
            inp_date = datetime.strptime(zdate, '%Y%m%d').date()
        except ValueError as exc:
            print(f'Can`t convert to date. Error: {exc}')
            return False
        except Exception as exc:
            print(f'Can`t convert to date. Error: {exc}')
            return False

        select_amount_stmnt = (select(Expenses.amount)
                            .where(Expenses.date == inp_date)                            )

        select_amount: int = session.execute(select_amount_stmnt).first()[0]

        return select_amount


    @classmethod
    def insert_record(cls, record) -> bool:
        try:
            session.add(record)
            session.commit()
        except sqlalchemy.exc.DBAPIError as exc:
            print(f'DBAPIError occurred during inserting to {Expenses.__table__}. Error: {exc}')
            session.rollback()
            return False
        except sqlalchemy.orm.exc as exc:
            print(f'ORM SQL Error occurred during inserting to {Expenses.__table__}. Error: {exc}')
            session.rollback()
            return False
        except Exception as exc:
            print(f'Error occurred during inserting to {Expenses.__table__}. Error: {exc}')
            session.rollback()
            return False
        else:
            return True

    @classmethod
    def generate_random_values(cls, inp_number: int):
        for i in range(inp_number):
            gen_year: int = random.randint(2010, 2024)
            gen_month: int = random.randint(1, 12)

            str_month: str = '0' + str(gen_month) if gen_month < 10 else str(gen_month)
            gen_amount: int = random.randint(1, 9)

            date_value: datetime.date = datetime.strptime((str(gen_year)
                                                           + str_month + '01'), '%Y%m%d').date()
            record = Expenses(date=date_value, amount=gen_amount)
            Expenses.insert_record(record=record)

        rows = Expenses.count_records()
        print(f'{inp_number} records added to DB. Now in DB {rows} records')

    @classmethod
    def truncate_table(cls):
        Base.metadata.drop_all(bind=engine, tables=[Expenses.__table__])
        Base.metadata.create_all(bind=engine, tables=[Expenses.__table__])

    @classmethod
    def session_close(cls):
        session.close()

    @classmethod
    def count_records(cls) -> int:
        rows:int = session.scalar(select(func.count(Expenses.id)))

        return rows

def main():
    # Expenses.generate_random_values(inp_number=200)

    return_dict: Dict[Any, Any] = Expenses.select_sum_by_year_month(inp_year=2016, inp_month=1)
    out_str: str = ''

    for k, v in return_dict.items():
        if k == 'Total':
            out_str: str = f'Total Amount: {v}\n'
            out_str += '{z1:^7}\t{z2:^15}\t{z3:^10}\n'.format(z1='ID', z2='Date', z3='Amount')
            continue
        out_str += '{z1:^7}\t{z2:^15}\t{z3:^10}\n'.format(z1=k,
                                                          z2=datetime.strftime(v['date'], '%Y-%m-%d'),
                                                          z3=v['amount'])
    print(out_str)

    Expenses.session_close()


Base.metadata.create_all(bind=engine)

if __name__ == '__main__':
    main()


