from extentions import db
from datetime import datetime

class Match(db.Model):
    __tablename__ = 'matches' 
    
    id = db.Column(db.Integer, primary_key=True)
    s_date = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    e_date = db.Column(db.DateTime, nullable=True) 
    winner = db.Column(db.String(80), nullable=False)
    losser = db.Column(db.String(80), nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'start_date': self.s_date.isoformat() if self.s_date else None,
            'end_date': self.e_date.isoformat() if self.e_date else None,
            'winner': self.winner,
            'loser': self.losser 
        }