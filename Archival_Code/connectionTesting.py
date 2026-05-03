import mysql.connector
import random
import os
from dotenv import load_dotenv

load_dotenv()

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password=os.getenv("PASSWORD"),
  database="wca"
)

mycursor = mydb.cursor()


class query:
  def __init__(self):
    pass
  def worldRank(time):
    q = """
    SELECT worldRank
    FROM RanksSingle
    WHERE eventID = '333'
    AND best = {}
    LIMIT 1
    """
    mycursor.execute(q.format(time))
    rank = mycursor.fetchone()
    while rank == None:
      time += 1
      mycursor.execute(q.format(time))
      rank = mycursor.fetchone()
    return rank[0]
  def getScramble():
    scrambleID = random.randint(0,547633)
    query = """SELECT 333Scramble
    FROM 333Scrambles
    WHERE 333Id = {}"""
    mycursor.execute(query.format(scrambleID))
    scramb = mycursor.fetchone()[0]
    return scramb
print(query.getScramble())
