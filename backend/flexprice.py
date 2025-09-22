class FlexpriceTracker:
    def __init__(self, initial_credits=10):
        self.credits = initial_credits
        self.questions_asked = 0
        self.reports_generated = 0

    def charge_question(self):
        if self.credits >= 1:
            self.credits -= 1
            self.questions_asked += 1
            return True
        return False

    def charge_report(self):
        if self.credits >= 1:
            self.credits -= 1
            self.reports_generated += 1
            return True
        return False