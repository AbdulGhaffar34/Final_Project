"""IUB campus names accepted by Identity."""

from typing import Literal

USER_CAMPUS_CONSTRAINT_NAME = "ck_users_valid_campus"

CampusName = Literal[
    'Baghdad-ul-Jadeed Campus',
    'Abbasia Campus',
    'Khawaja Fareed Campus',
    'Rahim Yar Khan Sub-Campus',
    'Bahawalnagar Sub-Campus',
]
