from datetime import timedelta,date
from typing import Optional,List
from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field

api = FastAPI(title = "Habit Tracker")


class Habit_create(BaseModel):
     name : str = Field(...,min_length=2,max_length=50,description='Name of the habit')
     desc : str = Field(...,min_length=3,max_length=200,description='Description of the habit')

class update_habit(BaseModel):
     name : Optional[str] = Field(None,min_length=2,max_length=50,description='Name of the habit')
     desc : Optional[str] = Field(None,min_length=3,max_length=200,description='Description of the habit')

class habit(Habit_create):
      habit_id : int
      created_on : date



class stats(BaseModel):
      habit_id : int
      name : str
      number_of_days : int
      current_streak : int 
      longest_streak : int
      done : bool

Habits : dict[int,habit] = {}
check_ins : dict[int,set[date]] = {}
next_id =1

def get_habitorerror(habit_id : int) -> habit:
     found = Habits.get(habit_id)
     if not found:
        raise HTTPException(status_code = 404,detail="Habit not found")
     return found

def current_streak(days:set[date]) -> int:
     today = date.today()
     day = (today if today in days else today-timedelta(days=1))
     streak=0
     while day in days:
          streak+=1
          day-=  timedelta(days=1)
          return streak

def longest_streak(days:set[date]) -> int:
     best =  run = 0
     previous = None
     for d in sorted(days):
          if d in previous and d - previous == timedelta(days=1):
               run+=1
          else:
               run=1
          best = max(best,run)
          previous = d
     return best

@api.post('/habits',response_model=habit,status_code=201)

def create_habit(data:Habit_create):
     global next_id
     new_habit = habit(habit_id = next_id,created_on = date.today(),**data.model_dump())
     Habits[next_id] = new_habit
     check_ins[next_id] = set()
     next_id+=1
     return new_habit

@api.get('/habits',response_model=list[habit])

def list_habit():
     return list(Habits.values())

@api.get('/habits/{habit_id}',response_model=habit)

def get_habit(habit_id:int):
     return get_habitorerror(habit_id)






@api.put('/habits/{habit_id}',response_model=habit)

def update_habit(habit_id : int,data:update_habit):
     get_habitorerror(habit_id)
     existing = get_habit(habit_id)
     changes = data.model_dump(exclude_unset=True)
     Habits[habit_id] = existing.model_copy(update=changes)
     return Habits[habit_id]

@api.delete('/habits/{habit_id}',status_code=204)

def delete_habit(habit_id : int):
     get_habitorerror(habit_id)
     del Habits[habit_id]
     del check_ins[habit_id]

@api.post('/habits/{habit_id}/check',status_code=201)

def check_in(habit_id:int,day : Optional[date]=None):
     get_habitorerror(habit_id)
     day = day or date.today()
     if day > date.today():
          raise HTTPException(status_code=400,detail="Can't Check in for a future date")
     if day in check_ins[habit_id]:
          raise HTTPException(status_code=400,detail="Already checked in for the day")
     check_ins[habit_id].add(day)
     return{"habit_id":habit_id,"checked" : day}

@api.delete('/habits/{habit_id}/check',status_code=204)

def undo_checkin(habit_id : int ,day:Optional[date]=None):
     get_habitorerror(habit_id)
     day = day or date.today()
     if day not in check_ins[habit_id]:
          raise HTTPException(status_code = 404, detail = "No check-in for the day")
     check_ins[habit_id].remove(day)

@api.get('/habits/{habit_id}/check',response_model=stats)

def get_stats(habit_id : int):
     get_habitorerror(habit_id)
     days = check_ins[habit_id]
     return stats(
        habit_id=habit_id,
        name=habit.name,
        total_days=len(days),
        current_streak=current_streak(days),
        longest_streak=longest_streak(days),
        done_today=date.today() in days,
    )











