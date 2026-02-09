from session import Session

class SessionManager:
    def __init__(self):
        self.session = None

    def start_session(self):
        self.session = Session()

    def end_session(self):
        self.session.clear()
        self.session = None
