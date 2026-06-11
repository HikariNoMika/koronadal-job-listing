from pydantic import BaseModel

class JobBase(BaseModel):
    title: str   # every job must have a title
    
    description : str | None = None
    salary_grade: int | None = None
    salary: int | None = None
    location: str | None = None
    
    
class JobCreate(JobBase):
    # inherits title from JobBase
    pass

class Job(JobBase):
    id: int

    class Config:
        orm_mode = True
