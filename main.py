# SPDX-License-Identifier: MIT
"""The funniest one-line excuse a robot vacuum gives for hiding the remote.

Candidates drafted and weighed on a surprise twist in one read, a
cheerful oblivious vacuum voice, and a fresh angle (not blaming the dog,
not claiming it was just cleaning):
  1. It's an intervention: you watched six hours of people renovating
     houses while I cleaned yours alone, so the remote lives under
     the couch now.
  2. I mapped the whole house, labelled the remote 'Obstacle 47,' and
     legally cannot enter a no-go zone I invented five minutes ago.
  3. You searched for it for an hour. When I get stuck under the
     couch, you wait for my battery to die. So now we're both under here.
  4. You press its buttons and the TV obeys. I bumped it 400 times and
     nothing happened, so I filed it under 'rival' and hid it.
  5. Note 1: the remote is under the couch. Note 2: so am I. Note 3:
     this was not the plan, but morale is surprisingly high.
  6. It said 'low battery' for a month and you ignored it. I relate.
     We're both recharging under the couch until someone apologises.
  7. Empty my dustbin first: I've carried your hair, crumbs and secrets
     for a month, and the remote is my first hostage with bargaining power.

Winner, revised after re-reading against the judge criteria: a cheerful
hostage negotiation only a robot vacuum could open. The happy beep sets
the oblivious character instantly and the hiding is admitted up front.
The first draft stacked three ransom demands (empty the dustbin, de-hair
the brush, stop calling my dock 'the robot toilet'), which padded the
setup and buried the only real surprise inside a chore list. The revision
cuts it to one demand plus an apology owed to the dock itself, then lands
the twist last as its own beat: "It heard that." Now the vacuum is not
listing chores, it is litigating on behalf of an offended appliance --
fresher, tighter, and the punchline arrives fast on a first read.
"""

import os

LINE = (
    "*happy beep* Great news: I hid the remote! It returns after you "
    "empty my dustbin and apologize to my dock for calling it "
    "'the robot toilet.' It heard that."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
