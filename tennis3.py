class TennisGame3:
  def __init__(self, player1_name, player2_name):
    self.p1_name = player1_name
    self.p2_name = player2_name
    self.p1_score = 0
    self.p2_score = 0

  def won_point(self, won_name):
    if won_name == self.p1_name:
      self.p1_score += 1
    else:
      self.p2_score += 1

  def score(self):
    if self.p1_score == self.p2_score and self.p1_score + self.p2_score > 5:
      return "Deuce"

    if self.p1_score < 4 and self.p2_score < 4:
      points_strings = ["Love", "Fifteen", "Thirty", "Forty"]
      p1_points_string = points_strings[self.p1_score]
      p2_points_string = points_strings[self.p2_score]
      if self.p1_score == self.p2_score:
        return p1_points_string + "-All"
      else:
        return p1_points_string + "-" + p2_points_string

    name_string = self.p1_name if self.p1_score > self.p2_score else self.p2_name
    if (self.p1_score - self.p2_score) * (self.p1_score - self.p2_score) == 1:
      return "Advantage " + name_string
    else:
      return "Win for " + name_string
