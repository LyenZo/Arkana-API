from models.Match import Match
from extentions import db
from datetime import datetime

class MatchRepository:
    @staticmethod
    def create(s_date, e_date, winner, loser):
        
        new_match = Match(
            s_date=s_date,
            e_date=e_date,
            winner=winner,
            losser=loser 
        )
        db.session.add(new_match)
        db.session.commit()
        return new_match