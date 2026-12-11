import random

import streamlit as st

# ---------------------------------------------------------------------------
# Mindset types
# ---------------------------------------------------------------------------
# Each type has a description plus concrete strengths, blind spots and next
# steps, so the result is something students can act on, not just a label.

TYPES = {
    "Builder": {
        "article": "a",
        "summary": (
            "You tend to be practical and execution-focused. You like to solve real "
            "problems with products people will pay for, start small, and grow "
            "step by step through customers and revenue. Stability, profitability "
            "and staying in control matter to you."
        ),
        "strengths": [
            "Turning ideas into a working plan with clear steps",
            "Discipline and follow-through",
            "Managing money and risk carefully",
        ],
        "blind_spots": [
            "Waiting too long for a 'safe' or perfect moment, so ideas never launch",
            "Growing too slowly and missing a window of opportunity",
            "Saying no to partners or investors who could help you grow",
        ],
        "next_steps": [
            "Pick one idea and set a launch date within 30 days for a very small version",
            "Talk to five potential customers this week and write down what they say",
            "Practise one 'calculated risk' that you would normally avoid",
        ],
    },
    "Opportunist": {
        "article": "an",
        "summary": (
            "You tend to be flexible and adaptable. You spot openings quickly, test "
            "ideas fast, and are willing to change direction when something is not "
            "working. You look at data and results, use your network, and keep "
            "several options open."
        ),
        "strengths": [
            "Spotting opportunities and trends early",
            "Adapting quickly when things change",
            "Building connections and finding resources",
        ],
        "blind_spots": [
            "Jumping to a new idea before the current one has had a fair chance",
            "Spreading attention across too many projects",
            "Others may see frequent pivots as a lack of commitment",
        ],
        "next_steps": [
            "Before you pivot, write down what 'success' and 'failure' look like and give the idea a fixed test period",
            "Limit yourself to one main project and one side experiment at a time",
            "Ask yourself what you are working for, not just what you are working on (money, freedom, impact?)",
        ],
    },
    "Visionary": {
        "article": "a",
        "summary": (
            "You tend to think about the big picture and the future. You are drawn "
            "to innovation and new ways of doing things, and you like to inspire "
            "others with an idea of how an industry or a community could change."
        ),
        "strengths": [
            "Seeing possibilities other people miss",
            "Inspiring and motivating a team",
            "Creative, long-term strategic thinking",
        ],
        "blind_spots": [
            "Under-estimating the day-to-day work needed to make the vision real",
            "Moving on to the next big idea before finishing the current one",
            "Ignoring early customer feedback that doesn't fit the vision",
        ],
        "next_steps": [
            "Break your vision into a first step you can test in one month",
            "Find a partner who is strong at execution and operations (often a Builder)",
            "Show your idea to real users early and write down what surprises you",
        ],
    },
    "Thought Leader": {
        "article": "a",
        "summary": (
            "You tend to value knowledge, expertise and influence. You like to "
            "understand a topic deeply, explain it to others, and be recognised as "
            "someone people listen to. Your business is likely to be built around "
            "your ideas and your personal reputation."
        ),
        "strengths": [
            "Deep research and expertise",
            "Explaining and teaching ideas clearly",
            "Building trust and a personal brand",
        ],
        "blind_spots": [
            "Researching for too long instead of acting",
            "Depending on one person (you) for the whole business",
            "Recognition does not automatically bring revenue",
        ],
        "next_steps": [
            "Publish one piece of content (post, video, short talk) on a topic you know well",
            "Turn your knowledge into something people can buy (a workshop, a service, a product)",
            "Set a deadline for when research stops and action starts",
        ],
    },
    "Empire Builder": {
        "article": "an",
        "summary": (
            "You tend to think big and move fast. You want to build a company that "
            "leads its market, and you are willing to accept high risk and use large "
            "resources to grow quickly. Market share and winning matter to you."
        ),
        "strengths": [
            "Ambition and high energy",
            "Thinking about scale from the start",
            "Competitiveness and drive to win",
        ],
        "blind_spots": [
            "Taking on too much risk or debt too early",
            "Growing faster than the product or the team can handle",
            "Neglecting profit, people, or ethics in the race to grow",
        ],
        "next_steps": [
            "Prove the idea works at small scale before you raise or spend large amounts",
            "Learn the basics of cash flow and burn rate",
            "Decide in advance which lines you will not cross to win",
        ],
    },
    "Socialpreneur": {
        "article": "a",
        "summary": (
            "You tend to combine profit with purpose. You want your business to "
            "solve a social or environmental problem, and you measure success by "
            "impact as well as money. Your values guide which deals you will and "
            "will not take."
        ),
        "strengths": [
            "Strong sense of purpose that motivates you and others",
            "Building trust with communities and customers",
            "Making decisions guided by clear values",
        ],
        "blind_spots": [
            "Neglecting the business model, so the mission cannot keep going",
            "Trying to solve too many problems at once",
            "Finding it hard to say no or to charge fair prices",
        ],
        "next_steps": [
            "Write down how the project will pay for itself (who pays, how much, how often)",
            "Choose one measurable impact indicator to track",
            "Talk to the people you want to help before designing the solution",
        ],
    },
}

TYPE_NAMES = list(TYPES)

# ---------------------------------------------------------------------------
# Questions
# ---------------------------------------------------------------------------
# Every question is a concrete situation ("what would you most likely do?")
# rather than an opinion about entrepreneurs in general, and every option is
# explicitly tagged with the type it measures. Respondents may pick up to two
# options, and the option order is shuffled per session so the first option
# is not always the same type.

QUESTIONS = [
    ("You notice a problem you could build a business around. What would you most likely do first?", {
        "Builder": "Build a small, simple version and try to get a few paying customers",
        "Opportunist": "Check whether the numbers work, and whether there is a better opportunity nearby",
        "Visionary": "Imagine how this could change the whole industry in 5–10 years",
        "Thought Leader": "Research it deeply and share what I learn (posts, talks, videos)",
        "Empire Builder": "Estimate how big the market is and how fast I could capture a large share",
        "Socialpreneur": "Find out who suffers most from the problem and how a business could help them",
    }),
    ("Your first product gets a weak response from customers. What do you do?", {
        "Builder": "Talk to the customers I have, fix the biggest complaint, and try again",
        "Opportunist": "Change direction quickly toward whatever the data shows is working",
        "Visionary": "Keep the long-term vision, but rethink how we explain and deliver it",
        "Thought Leader": "Analyse why it failed and write up the lessons",
        "Empire Builder": "Get more resources and push harder on marketing to reach more people",
        "Socialpreneur": "Check whether we are still solving the problem for the people we set out to help",
    }),
    ("Someone offers to invest a large amount of money in exchange for part of your company. What do you do?", {
        "Builder": "Probably decline unless I really need it. I'd rather grow from revenue and keep control",
        "Opportunist": "Compare it with other options and take whichever deal has the best terms",
        "Visionary": "Accept if the investor believes in the big idea and can help make it real",
        "Thought Leader": "Accept if it helps grow my reputation and reach in my field",
        "Empire Builder": "Take it and use it quickly to grow ahead of competitors",
        "Socialpreneur": "Only accept if the investor respects our social mission",
    }),
    ("Think about group projects or activities you have done. Which role did you usually play?", {
        "Builder": "The one who made the plan, divided the tasks and made sure things got done",
        "Opportunist": "The one who found shortcuts, resources, or people who could help",
        "Visionary": "The one who came up with the big idea and got others excited about it",
        "Thought Leader": "The one others asked to explain things because I knew the topic well",
        "Empire Builder": "The one who pushed to make it bigger and more ambitious than required",
        "Socialpreneur": "The one who made sure everyone was included and the work helped someone",
    }),
    ("When you learn about business in your free time, what do you usually read or watch?", {
        "Builder": "Practical how-to content: operations, pricing, accounting",
        "Opportunist": "Deals, trends, and where the money is moving",
        "Visionary": "Future technology, start-up stories and big ideas",
        "Thought Leader": "In-depth material, and then I make my own notes, posts or videos about it",
        "Empire Builder": "Stories of companies that grew huge and beat their competitors",
        "Socialpreneur": "Stories of businesses that solve social or environmental problems",
    }),
    ("Five years after starting a business, which result would make you proudest?", {
        "Builder": "A stable, profitable business that I still fully control",
        "Opportunist": "Having sold the business at a great price and moved on to the next opportunity",
        "Visionary": "Having created a product or model nobody had seen before",
        "Thought Leader": "Being invited to speak or quoted as an expert in my field",
        "Empire Builder": "Being the market leader, operating in many cities or countries",
        "Socialpreneur": "A measurable improvement in people's lives or the environment",
    }),
    ("Realistically, how much of your own money would you risk on a new venture?", {
        "Builder": "A small amount I can afford to lose. I'd grow step by step",
        "Opportunist": "A moderate amount, spread across several bets so I keep my options open",
        "Visionary": "A lot, if I truly believe in the idea",
        "Thought Leader": "Very little. I'd rather invest time in building my knowledge and reputation",
        "Empire Builder": "Whatever it takes. Big rewards need big risks",
        "Socialpreneur": "Enough to keep the mission going, but not so much that the project could collapse",
    }),
    ("When you make an important decision, what do you rely on most?", {
        "Builder": "A careful plan with clear steps and costs",
        "Opportunist": "Data and quick tests, then I adjust",
        "Visionary": "My sense of where the future is heading",
        "Thought Leader": "Research, expert opinion, and my own expertise",
        "Empire Builder": "Whichever option gives the fastest growth",
        "Socialpreneur": "Whether it fits my values and helps the people we serve",
    }),
    ("A competitor copies your product and sells it cheaper. What do you do?", {
        "Builder": "Focus on quality and service to keep my loyal customers",
        "Opportunist": "Look for a different niche with less competition",
        "Visionary": "Move on to the next innovation, so they are always one step behind",
        "Thought Leader": "Use my reputation and knowledge to show why we are the original and the best",
        "Empire Builder": "Cut prices, expand faster, or buy them out",
        "Socialpreneur": "If they also help people, that's fine. Maybe we can even partner",
    }),
    ("What kind of people do you most want around you?", {
        "Builder": "Reliable, disciplined people who deliver what they promise",
        "Opportunist": "A wide network of contacts across many industries",
        "Visionary": "Creative people who get excited about bold ideas",
        "Thought Leader": "Smart people I can learn from and debate with",
        "Empire Builder": "Ambitious high performers who want to win big",
        "Socialpreneur": "A diverse team that cares about the same cause",
    }),
    ("Which sentence sounds most like you at the end of a typical week?", {
        "Builder": "\"I finished what I planned to do.\"",
        "Opportunist": "\"I found something new I could jump on.\"",
        "Visionary": "\"I came up with an idea that could change how things are done.\"",
        "Thought Leader": "\"I learned something and explained it to others.\"",
        "Empire Builder": "\"I did more, and faster, than everyone else.\"",
        "Socialpreneur": "\"I did something that helped someone.\"",
    }),
    ("A deal would bring big profits but goes against something you care about. What do you do?", {
        "Builder": "Take it only if it doesn't put the long-term stability of the business at risk",
        "Opportunist": "Take it if the numbers are good enough",
        "Visionary": "Decline if it pulls us away from our vision",
        "Thought Leader": "Decline if it could damage my reputation and credibility",
        "Empire Builder": "Take it if it significantly helps us lead the market",
        "Socialpreneur": "Decline. Some things I won't do for money",
    }),
    ("How do you feel when your plans keep changing because of uncertainty?", {
        "Builder": "Uncomfortable. I prefer a clear plan and change it only when I have to",
        "Opportunist": "Energised. Change creates new opportunities",
        "Visionary": "Fine, as long as we keep moving toward the big goal",
        "Thought Leader": "I want to understand what is happening before I act",
        "Empire Builder": "Fine. Speed matters more than certainty",
        "Socialpreneur": "Fine, as long as the people we serve are not hurt by it",
    }),
    ("If you could grow your business in only one way, which would you choose?", {
        "Builder": "Slowly, using profits from satisfied customers",
        "Opportunist": "Through partners and deals that open new markets",
        "Visionary": "By launching a breakthrough product people talk about",
        "Thought Leader": "Through my personal brand and the content I create",
        "Empire Builder": "By raising capital and expanding aggressively",
        "Socialpreneur": "By building a community or movement around the cause",
    }),
    ("What would you most like people to say about you?", {
        "Builder": "\"They built something solid that lasts.\"",
        "Opportunist": "\"They always spot the opportunity first.\"",
        "Visionary": "\"They saw the future before anyone else.\"",
        "Thought Leader": "\"They are the expert everyone listens to.\"",
        "Empire Builder": "\"They built the biggest company in the industry.\"",
        "Socialpreneur": "\"They made the world a better place.\"",
    }),
    ("Which kind of work do you actually enjoy most?", {
        "Builder": "Organising, improving processes, and getting things finished",
        "Opportunist": "Networking, negotiating, and finding deals",
        "Visionary": "Brainstorming and designing something completely new",
        "Thought Leader": "Studying, writing, and teaching others",
        "Empire Builder": "Competing, selling, and setting big targets",
        "Socialpreneur": "Working directly with communities and people who need help",
    }),
]

MAX_PICKS = 2
POINTS_PER_QUESTION = 2  # one pick = 2 points, two picks = 1 point each
CLOSE_GAP = 2  # types within this many points of the top are reported as a blend


# ---------------------------------------------------------------------------
# Scoring
# ---------------------------------------------------------------------------

def score_answers(answers):
    """answers: list of lists of type names (1–2 per question).

    Returns {type: points}. Each question is worth the same total, split
    evenly between the options picked.
    """
    scores = {name: 0.0 for name in TYPE_NAMES}
    for picks in answers:
        if not picks:
            continue
        share = POINTS_PER_QUESTION / len(picks)
        for name in picks:
            scores[name] += share
    return scores


def classify(scores):
    """Return (main_types, secondary_types).

    main_types holds every type within CLOSE_GAP of the top score, so a
    near-tie is reported as a blend instead of silently picking one.
    secondary_types are the next types that still score clearly above average.
    """
    ranked = sorted(scores.items(), key=lambda kv: kv[1], reverse=True)
    top = ranked[0][1]
    average = sum(scores.values()) / len(scores)
    main = [name for name, pts in ranked if top - pts <= CLOSE_GAP and pts > 0]
    secondary = [name for name, pts in ranked
                 if name not in main and pts > average][:1]
    return main, secondary


def with_article(name):
    return f"{TYPES[name]['article']} {name}"


# ---------------------------------------------------------------------------
# UI
# ---------------------------------------------------------------------------

def shuffled_options(q_index, options):
    """Shuffle option order once per session so it stays stable on reruns."""
    if "seed" not in st.session_state:
        st.session_state.seed = random.randrange(1_000_000)
    rng = random.Random(st.session_state.seed + q_index)
    items = list(options.items())
    rng.shuffle(items)
    return items


def render_questions():
    st.markdown(
        "For each situation, choose the option that is **most like what you would "
        "actually do**. Don't pick what an ideal entrepreneur *should* do. "
        f"If two options fit you equally well, you can choose **up to {MAX_PICKS}**."
    )

    with st.form("survey"):
        answers = []
        for i, (question, options) in enumerate(QUESTIONS):
            st.markdown(f"**{i + 1}. {question}**")
            picks = []
            for type_name, text in shuffled_options(i, options):
                if st.checkbox(text, key=f"q{i}_{type_name}"):
                    picks.append(type_name)
            answers.append(picks)
            st.write("")
        submitted = st.form_submit_button("See my result", type="primary")

    if submitted:
        missing = [i + 1 for i, p in enumerate(answers) if not p]
        too_many = [i + 1 for i, p in enumerate(answers) if len(p) > MAX_PICKS]
        if missing:
            st.error("Please answer every question. Missing: " + ", ".join(map(str, missing)))
        elif too_many:
            st.error(f"Please choose at most {MAX_PICKS} options for question(s): "
                     + ", ".join(map(str, too_many)))
        else:
            st.session_state.answers = answers
            st.rerun()


def render_result(answers):
    scores = score_answers(answers)
    total = sum(scores.values())
    percents = {name: round(100 * pts / total) for name, pts in scores.items()}
    main, secondary = classify(scores)

    st.header("Your entrepreneur profile")

    if len(main) == 1:
        st.success(f"Your strongest mindset is **{main[0]}**.")
    else:
        st.success("Your result is a **blend** of " + " and ".join(f"**{m}**" for m in main)
                   + ". These scored almost the same, so both describe you.")
    if secondary:
        st.info(f"You also show a clear **{secondary[0]}** side.")

    st.subheader("Your scores across all six mindsets")
    st.caption("Most people are a mix. Look at the whole profile, not only the top type.")
    st.bar_chart(percents, horizontal=True, x_label="% of your answers")

    for name in main + secondary:
        info = TYPES[name]
        with st.expander(f"{name} ({percents[name]}%)", expanded=name in main):
            st.write(info["summary"])
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("**Likely strengths**")
                st.markdown("\n".join(f"- {s}" for s in info["strengths"]))
            with col2:
                st.markdown("**Watch out for**")
                st.markdown("\n".join(f"- {s}" for s in info["blind_spots"]))
            st.markdown("**Try next**")
            st.markdown("\n".join(f"- {s}" for s in info["next_steps"]))

    st.warning(
        "This is a short reflection tool, not a scientific personality test. "
        "Use it as a starting point. What you actually do when you start a project "
        "will tell you more about your mindset than any survey."
    )

    st.subheader("Reflect on your result")
    fit = st.select_slider(
        "How well does this result describe you?",
        options=["Not at all", "A little", "Partly", "Mostly", "Very well"],
        value="Partly",
    )
    agree = st.text_area("Which parts fit you, and which don't? Why?")
    action = st.text_area(
        "Think of an idea you've had. What stopped you, or what would you do next "
        "to make it real?"
    )

    report = "\n".join([
        "Entrepreneur Mindset Profile",
        "============================",
        "Main mindset: " + " + ".join(main),
        "Secondary: " + (secondary[0] if secondary else "-"),
        "",
        "Scores:",
        *[f"  {name:<15} {percents[name]:>3}%"
          for name in sorted(percents, key=percents.get, reverse=True)],
        "",
        f"How well it fits me: {fit}",
        f"What fits / doesn't fit: {agree}",
        f"My next step: {action}",
    ])
    st.download_button("Download my result", report, file_name="mindset_result.txt")

    if st.button("Retake the survey"):
        for key in list(st.session_state):
            del st.session_state[key]
        st.rerun()


def main():
    st.title("Entrepreneur Mindset Classifier")
    if "answers" in st.session_state:
        render_result(st.session_state.answers)
    else:
        render_questions()


if __name__ == "__main__":
    main()
