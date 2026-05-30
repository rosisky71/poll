from app import db


class Poll(db.Model):
    __tablename__ = 'polls'

    id = db.Column(db.Integer, primary_key=True)
    question = db.Column(db.String(255), nullable=False)
    # Relationship to link options to a specific poll
    options = db.relationship('Option', backref='poll',
                              lazy=True, cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Poll '{self.question}'>"


class Option(db.Model):
    __tablename__ = 'options'

    id = db.Column(db.Integer, primary_key=True)
    option_text = db.Column(db.String(100), nullable=False)
    votes = db.Column(db.Integer, default=0, nullable=False)
    # Foreign key pointing back to the Poll table
    poll_id = db.Column(db.Integer, db.ForeignKey('polls.id'), nullable=False)

    def __repr__(self):
        return f"<Option '{self.option_text}' - Votes: {self.votes}>"
