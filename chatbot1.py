import nltk
from nltk.chat.util import Chat, reflections

# Define pairs of patterns and responses
pairs = [
    (
        r"(.*)election(.*)",
        ["Are you looking for information about candidates or polling locations?"]
    ),
    (
        r"(.*)candidates(.*)",
        ["Here is a list of candidates: [Candidate 1, Candidate 2, Candidate 3]"]
    ),
    (
        r"(.*)polling locations(.*)",
        ["Polling locations vary depending on your location. Please visit the official election website for details."]
    ),
    (
        r"(.*)vote(.*)",
        ["Remember to vote! It's your civic duty."]
    ),
    (
        r"(.*)results(.*)",
        ["Election results will be available after the polls close. Check back later for updates."]
    ),
    (
        r"(.*)register(.*)",
        ["To register to vote, visit your local election office or register online through the official election website."]
    ),
    (
        r"(.*)absentee(.*)",
        ["If you're unable to vote in person, you can request an absentee ballot. Visit the official election website for details."]
    ),
    (
        r"(.*)voting hours(.*)",
        ["Voting hours may vary by location. Typically, polls are open from 7:00 AM to 8:00 PM. Check with your local election office for specifics."]
    ),
    (
        r"(.*)identification(.*)",
        ["You may need to provide identification to vote, depending on your state's requirements. Check the official election website for details."]
    ),
    (
        r"(.*)voter registration deadline(.*)",
        ["The voter registration deadline varies by state. Check the official election website for the deadline in your area."]
    ),
    (
        r"(.*)ballot(.*)",
        ["Your ballot will include candidates for various offices as well as any ballot measures or propositions. Review it carefully before casting your vote."]
    ),
    (
        r"(.*)election day(.*)",
        ["Election day is [date]. Make sure to cast your vote!"]
    ),
    (
        r"(.*)party affiliation(.*)",
        ["Some elections require you to declare a party affiliation to participate in certain primaries or caucuses. Check the official election website for details."]
    ),
    (
        r"(.*)voter fraud(.*)",
        ["Voter fraud is a serious crime and is rare. Election officials take measures to ensure the integrity of the voting process."]
    ),
    (
        r"(.*)early voting(.*)",
        ["Many states offer early voting periods before election day. Check with your local election office for early voting locations and times."]
    ),
    (
        r"(.*)election commission(.*)",
        ["The election commission oversees the administration of elections at the federal level. Each state also has its own election commission or board responsible for state and local elections."]
    ),
    (
        r"(.*)mail-in voting(.*)",
        ["Mail-in voting, also known as absentee voting, allows voters to cast their ballots by mail. Check with your local election office for details on how to request and submit a mail-in ballot."]
    ),
    (
        r"(.*)voter turnout(.*)",
        ["Voter turnout refers to the percentage of eligible voters who cast a ballot in an election. High voter turnout is often seen as a sign of a healthy democracy."]
    ),
    (
        r"(.*)campaign finance(.*)",
        ["Campaign finance laws regulate the raising and spending of money in political campaigns. These laws vary by jurisdiction and are designed to promote transparency and prevent corruption."]
    ),
    (
        r"quit",
        ["Thank you for chatting with me. Goodbye!"]
    ),
]

def





def election_chatbot():
    print("Hi! I'm your election chatbot. How can I help you?")
    chatbot = Chat(pairs, reflections)
    chatbot.converse()

# Run the chatbot
if __name__ == "__main__":
    nltk.download("punkt")
    election_chatbot()
