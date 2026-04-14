def get_string_points(points):
  if points == 0:
    return "Love"
  elif points == 1:
    return "Fifteen"
  elif points == 2:
    return "Thirty"
  elif points == 3:
    return "Forty"
  return ""


class TennisGame2:
  def __init__(self, player1_name, player2_name):
    self.player1_name = player1_name
    self.player2_name = player2_name
    self.p1points = 0
    self.p2points = 0

  def won_point(self, player_name):
    if player_name == "player1":
      self.p1_plus_one()
    else:
      self.p2_plus_one()

  def score(self):
    if (self.p1points >= 4 and self.p2points >= 0 and (
        self.p1points - self.p2points) >= 2):
      result = "Win for player1"
    elif (self.p2points >= 4 and self.p1points >= 0 and (
        self.p2points - self.p1points) >= 2):
      result = "Win for player2"

    elif self.p1points > self.p2points >= 3:
      result = "Advantage player1"
    elif self.p2points > self.p1points >= 3:
      result = "Advantage player2"

    elif self.p1points == self.p2points and self.p1points < 3:
      result = get_string_points(self.p1points)
      result += "-All"

    elif self.p1points == self.p2points and self.p1points > 2:
      result = "Deuce"

    else:
      p1res = get_string_points(self.p1points)
      p2res = get_string_points(self.p2points)

      result = p1res + "-" + p2res

    return result

  def add_to_p1(self, number):
    for i in range(number):
      self.p1_plus_one()

  def add_to_p2(self, number):
    for i in range(number):
      self.p2_plus_one()

  def p1_plus_one(self):
    self.p1points += 1

  def p2_plus_one(self):
    self.p2points += 1
