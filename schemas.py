from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class DailyWords(BaseModel):
    word: str
    game_date_dt: Any
    created_at_dt: Optional[Any]=None


class ReadDailyWords(BaseModel):
    word: str
    game_date_dt: Any
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class GameSessions(BaseModel):
    user_id: int
    word_of_day: str
    game_date_dt: Any
    guesses: Optional[str]=None
    status: Optional[str]=None
    guess_count: Optional[Union[int, float]]=None
    hard_mode: Optional[Union[int, float]]=None
    completed_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadGameSessions(BaseModel):
    user_id: int
    word_of_day: str
    game_date_dt: Any
    guesses: Optional[str]=None
    status: Optional[str]=None
    guess_count: Optional[Union[int, float]]=None
    hard_mode: Optional[Union[int, float]]=None
    completed_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PlayerStats(BaseModel):
    user_id: int
    total_games_played: Optional[Union[int, float]]=None
    total_games_won: Optional[Union[int, float]]=None
    current_win_streak: Optional[Union[int, float]]=None
    max_win_streak: Optional[Union[int, float]]=None
    guess_distribution: Optional[str]=None
    last_played_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadPlayerStats(BaseModel):
    user_id: int
    total_games_played: Optional[Union[int, float]]=None
    total_games_won: Optional[Union[int, float]]=None
    current_win_streak: Optional[Union[int, float]]=None
    max_win_streak: Optional[Union[int, float]]=None
    guess_distribution: Optional[str]=None
    last_played_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: int
    display_name: str
    hard_mode_enabled: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: int
    display_name: str
    hard_mode_enabled: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostGameSessions(BaseModel):
    user_id: Union[int, float] = Field(...)
    word_of_day: str = Field(..., max_length=5)
    game_date_dt: str = Field(..., max_length=100)
    guesses: Optional[str]=None
    status: Optional[str]=None
    guess_count: Optional[Union[int, float]]=None
    hard_mode: Optional[Union[int, float]]=None
    completed_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGameSessionsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    word_of_day: str = Field(..., max_length=5)
    game_date_dt: str = Field(..., max_length=100)
    guesses: Optional[str]=None
    status: Optional[str]=None
    guess_count: Optional[Union[int, float]]=None
    hard_mode: Optional[Union[int, float]]=None
    completed_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlayerStats(BaseModel):
    user_id: Union[int, float] = Field(...)
    total_games_played: Optional[Union[int, float]]=None
    total_games_won: Optional[Union[int, float]]=None
    current_win_streak: Optional[Union[int, float]]=None
    max_win_streak: Optional[Union[int, float]]=None
    guess_distribution: Optional[str]=None
    last_played_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPlayerStatsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    total_games_played: Optional[Union[int, float]]=None
    total_games_won: Optional[Union[int, float]]=None
    current_win_streak: Optional[Union[int, float]]=None
    max_win_streak: Optional[Union[int, float]]=None
    guess_distribution: Optional[str]=None
    last_played_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDailyWords(BaseModel):
    word: str = Field(..., max_length=5)
    game_date_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDailyWordsId(BaseModel):
    id: str = Field(..., max_length=100)
    word: str = Field(..., max_length=5)
    game_date_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: Union[int, float] = Field(...)
    display_name: str = Field(..., max_length=50)
    hard_mode_enabled: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    display_name: str = Field(..., max_length=50)
    hard_mode_enabled: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGameSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_game_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPlayerStatsIdQueryParams(BaseModel):
    """Query parameter validation for get_player_stats_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePlayerStatsIdQueryParams(BaseModel):
    """Query parameter validation for delete_player_stats_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDailyWordsIdQueryParams(BaseModel):
    """Query parameter validation for get_daily_words_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDailyWordsIdQueryParams(BaseModel):
    """Query parameter validation for delete_daily_words_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGameSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_game_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
