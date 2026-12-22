# 12. Learning with Emkay – the teachers

Most of what a voice assistant does is answer a question and forget it.
Emkay's **teachers** do something else: they *teach*. Anyone – a child, a
grown-up, a family – can sit down with Emkay, and Emkay shows how, does one
together with you, lets you practise, notices the mistake and explains it, and
brings the topic back a few days later so it sticks. That is not entertainment with a school theme;
it is real practice, laid out grade by grade, that parents and school teachers
can look through and check.

The teachers are used in three ways:

- **A lesson** – *"teach me column addition"*, *"lær mig at læse"*, *"test me on my words"*: Emkay teaches, step by step, at the learner's own level.
- **Homework help** – *"how do I work out 47 times 23?"*, *"3x plus 5 equals 20"*: you say the problem from the book, and Emkay works it out *with* you, so you find the answer yourself.
- **Thorough answers** – *"what is a denominator?"*, *"what rhymes with cat?"*, *"do you send what I say to anyone?"*: asked of the assistant at any time, the teacher answers before Wikipedia and the calculator do – a teacher's answer, then *"shall I show you how?"*.

That last one makes the teachers part of what Emkay simply *knows*: ask what an
area is in the middle of the day, and you don't get a line from a lexicon – the
teacher explains it at your level, shows it on the board and asks if you want to
try one. So the teachers talk to whoever is there, child or grown-up: they say
*you*, say *learner* where they must, and say *child* only where something
really is about children ([words.md](https://github.com/emkay-voice/ovos-teacher-core/blob/main/docs/words.md)).

> **Status, December 2026:** the teachers are *concepts* – built, released as
> alphas on PyPI and tried out, but not yet used day to day. All of them are
> in the Emkay store or will be very soon. **None of them has been reviewed**
> by people who know the field – school teachers, doctors, psychologists – and
> most of the languages are machine translated, so they can be wrong; children
> should use them together with a grown-up. The teachers that talk about
> religion, rights, the brain, the body, health and teeth, and the Cooking Teacher's kitchen
> safety and nutrition, need it most, and the store marks them *not reviewed yet*.
> The exercise coach, the music teacher and the dance teacher are further along.

## The teachers

| | Teacher | What it teaches |
|---|---|---|
| <img src="../images/icons/ovos-skill-math-teacher.png" width="44"> | **[Maths Teacher](https://github.com/emkay-voice/ovos-skill-math-teacher)** | From counting in pre-school to equations in grade 9: over 50 topics – adding in your head and in columns, times tables, telling the time on a clock face, money, fractions, percent, area and volume, probability, averages, equations … – each in levels. Homework help with your own problem, and words like *denominator* explained at your level. |
| <img src="../images/icons/ovos-skill-reading-teacher.png" width="44"> | **[Reading Teacher](https://github.com/emkay-voice/ovos-skill-reading-teacher)** | Learning to read and spell in your own language. It starts with the **sound games** – rhymes, clapping syllables, first and last sounds, blending sounds into words, listening to a story – which need no screen at all (in the car, at bedtime). With a screen: letters, reading words and sentences aloud while Emkay listens, common words, dictation, spelling rules and reading comprehension. |
| <img src="../images/icons/ovos-skill-language-teacher.png" width="44"> | **[Language Teacher](https://github.com/emkay-voice/ovos-skill-language-teacher)** | *Gloseforhør* – this week's words from school, heard both ways: the word said with the right language's voice and answered in your own, then the other way round, typed. A basic course theme by theme, example sentences, pictures, and *"how do you pronounce squirrel?"*, *"what is egern in English?"* from an offline dictionary. Not tied to Danish and English: a word list knows its two languages. |
| <img src="../images/icons/ovos-skill-ai-teacher.png" width="44"> | **[AI Teacher](https://github.com/emkay-voice/ovos-skill-ai-teacher)** | Artificial intelligence, privacy and checking sources – with the assistant itself as the textbook. On Emkay you watch live how it heard you and guessed (the x-ray). Three tracks: how AI works, privacy and life online, and information and knowledge – *is everything online true?* |
| <img src="../images/icons/ovos-skill-code-teacher.png" width="44"> | **[Code Teacher](https://github.com/emkay-voice/ovos-skill-code-teacher)** | Programming: what a program is, steps in order, loops, if and else, variables, events, functions and lists – and from 4th grade reading real Python on the screen (*"how many times does Emkay say hi?"*). *"What is a loop?"* gets an answer from the assistant's own world, then *"shall we try it in Emkay Blocks?"* with a QR code that opens the lesson. In [Emkay Blocks](15-making-skills.md#emkay-blocks) the learner then builds it: a problem, only the blocks of the step, *Check my solution* – Emkay says the lesson's sentences to the skill and listens for what it answers. Thirteen block lessons, then the same in Python in [Emkay Code](15-making-skills.md#emkay-code). |
| <img src="../images/icons/ovos-skill-copyright-teacher.png" width="44"> | **[Copyright Teacher](https://github.com/emkay-voice/ovos-skill-copyright-teacher)** | Who owns what you make, *"may I use it?"*, public domain, the Creative Commons marks and *gratis* vs. *free* – then the four freedoms, copyleft and permissive licences, from GNU to Mycroft, and licence compatibility for developers. *"May I use a CC BY-NC picture on t-shirts I sell?"* is worked out, not looked up, and every answer says where in the world it applies. |
| <img src="../images/icons/ovos-skill-religion-teacher.png" width="44"> | **[Religion Teacher](https://github.com/emkay-voice/ovos-skill-religion-teacher)** | Religions and worldviews side by side – Judaism, Christianity, Islam, Hinduism, Buddhism and humanism: festivals, symbols, buildings, and the same story in three religions. No religion is put at the centre and none is ranked; it describes, never preaches – *"which religion is the right one?"* – the teacher doesn't choose; it suggests talking about it with your family and others you trust, and never asks about your own faith. And the calendar: *"when is Ramadan this year?"* *Not reviewed yet.* |
| <img src="../images/icons/ovos-skill-cooking-teacher.png" width="44"> | **[Cooking Teacher](https://github.com/emkay-voice/ovos-skill-cooking-teacher)** | Cooking – children together with a grown-up: safe in the kitchen (knives, the hob, a fat fire), clean hands and raw meat, the food groups, measuring and converting (*"how many teaspoons are in a tablespoon?"*), the knife and the whisk – and then cooking a real recipe together, step by step, with the [Recipe Helper's](13-skills.md#teachers-and-music) cookbooks: *"let's make pancakes together"*. *"How much protein is in an egg?"* is answered per 100 g and per piece from the national food table nearest your language (Sweden, Norway, the UK, France) or the USDA's, always saying where the numbers are from. The safety advice is the country's own food agency's. *Not reviewed yet* – the safety and nutrition texts, and 12 of its 14 languages, which were translated without a native speaker. |
| <img src="../images/icons/ovos-skill-science-teacher.png" width="44"> | **[Science Teacher](https://github.com/emkay-voice/ovos-skill-science-teacher)** | Physics and chemistry worked out together: Ohm's law with the circuit on the board, weight on other worlds, the periodic table, float or sink, pH, temperature, energy and pressure, magnets – from about 2nd grade to grown-ups – and experiments at home with things from the kitchen. |
| <img src="../images/icons/ovos-skill-space-teacher.png" width="44"> | **[Space Teacher](https://github.com/emkay-voice/ovos-skill-space-teacher)** | The sky where you are: *"what can I see in the sky tonight?"*, when the Sun sets, the Moon's phase, the planets, shooting stars and the next eclipse you can see from here – worked out on the device, with no network – and a star map to hold over your head. Then lessons in four levels, from day and night to black holes, with NASA's pictures, and games: *how big? how far?*, *which planet?*, *myth or fact?* Rocket launches, the space station and who is in space need the internet and are off until you turn them on. *Not reviewed yet.* |
| <img src="../images/icons/ovos-skill-health-teacher.png" width="44"> | **[Health Teacher](https://github.com/emkay-voice/ovos-skill-health-teacher)** | Hygiene, germs, illness and medicine: a **hand washing buddy** that washes hands with you for 20–30 seconds, with a little song; coughing into your sleeve, being ill, the doctor and vaccines – then the immune system, antibiotics and a little first aid, and for teenagers and grown-ups resistance, side effects and reliable health information. Never doses or diagnoses: *"am I ill?"* gets a kind referral and the numbers to call. |
| <img src="../images/icons/ovos-skill-tooth-teacher.png" width="44"> | **[Tooth Teacher](https://github.com/emkay-voice/ovos-skill-tooth-teacher)** | A **brushing buddy** – two minutes with the jam band, a countdown and a mouth that lights up where to brush, also as a step in Day Plan's morning and bedtime – and calm talks in three levels about teeth, bacteria, sugar and acid, fluoride and floss; and *"how much sugar?"*: guess the sugar cubes in a can of cola and watch them drop. |

### Talks: me and the people around me

Some things are not learnt with right and wrong answers. These teachers hold
**talks**: a few calm sentences and small *"what would you do?"* or *"what do
you think?"* questions, where the teacher kindly explains whatever you
chose – nobody is ever wrong, and only *"talked about"* is kept. They follow
official sources, and until people who work with children (and, for the brain
teacher, professionals and patient organisations) have read them through, the
store marks them *not reviewed yet*.

| | Teacher | What it talks about |
|---|---|---|
| <img src="../images/icons/ovos-skill-brain-teacher.png" width="44"> | **[Brain Teacher](https://github.com/emkay-voice/ovos-skill-brain-teacher)** | *Me and my brain*: what the brain does, sleep, breaks and moving, feelings, and that all brains are different – then autism and ADHD at a child's level, strengths and what helps, being a good friend. Parts for teenagers, for parents and for adults with their own diagnosis. About **all** brains, so no child is labelled by using it; *"do I have ADHD?"* gets how an assessment goes, never an answer. Built on official Danish sources. |
| <img src="../images/icons/ovos-skill-rights-teacher.png" width="44"> | **[Rights Teacher](https://github.com/emkay-voice/ovos-skill-rights-teacher)** | Children's rights for children, in four levels: *"my body is mine"*, good and bad secrets and safe grown-ups (4–8); the UN Convention on the Rights of the Child, bullying and where to get help (9–12); rights in society (13–17); and for grown-ups: how to talk about boundaries, and what to do if a child tells you something. |
| <img src="../images/icons/ovos-skill-body-teacher.png" width="44"> | **[Body Teacher](https://github.com/emkay-voice/ovos-skill-body-teacher)** (working name) | The body, boundaries and families – later puberty and relationships – right for the child's age, as in school (in Denmark the compulsory *sundheds- og seksualundervisning*), following the WHO Europe and UNESCO standards. **Off until a grown-up in the home turns it on** in the control panel and chooses the highest level; until then it answers nothing about the subject. A draft for internal testing. |

The teacher family started with the ones that get you moving – they teach the same
way, by showing and doing it with you, and are described in [chapter 13](13-skills.md#teachers-and-music):

| | Teacher | What it teaches |
|---|---|---|
| <img src="../images/icons/ovos-skill-exercise-coach.png" width="44"> | **[Exercise coach](https://github.com/emkay-voice/ovos-skill-exercise-coach)** | Exercises at home with moving pictures and the jam band counting along. |
| <img src="../images/icons/ovos-skill-dance-teacher.png" width="44"> | **[Dance teacher](https://github.com/emkay-voice/ovos-skill-dance-teacher)** | Footprints that light up on the beat, a dancing figure, the count. |
| <img src="../images/icons/ovos-skill-music-teacher.png" width="44"> | **[Music teacher](https://github.com/emkay-voice/ovos-skill-music-teacher)** | Piano, guitar and bass – it shows, plays, listens to you and tells you what was right. |
| <img src="../images/icons/ovos-skill-drawing.png" width="44"> | **[Draw and Guess](https://github.com/emkay-voice/ovos-skill-drawing)** | *"Teach me to draw a cat"* – one part at a time, while you draw along on paper. |

The older **practice** skills – maths, geography, geometry and science practice, and the trivia quiz – are quizzes rather than teachers; they are in [chapter 13](13-skills.md#knowing-and-learning).

## How Emkay teaches

Every teacher teaches the same way, so if you know one, you know them all:

1. **I show you** – Emkay solves one out loud, step by step.
2. **We do one together** – Emkay asks the small questions on the way (*"let's fill up to ten first – how many more does 8 need?"*).
3. **You practise** – a handful on your own. A wrong answer gets a hint or an explanation of the mistake (*"I think you forgot the carry"*); a second wrong answer gets the whole working.

**Hearing and reading go together.** On a screen, everything the teacher says is
written while it is said – the problem big at the top, the working under it, the
line being said lit up. And it is written the way you write it by hand: a sum
set out with the carry small above the next column, a fraction as a fraction,
the time on a real clock face, a sentence lighting up word by word as it is read.

<img src="../images/pictures/teachers/maths-column-addition.svg" alt="Column addition on the board: 361 + 55 set out, the tens column lit up, 'Write 1 and carry 1'" width="370"> <img src="../images/pictures/teachers/maths-clock.svg" alt="A clock face with the hour hand between 10 and 11: 'the hour is still 10'" width="370">

<img src="../images/pictures/teachers/maths-fractions.svg" alt="A bar in five parts, three coloured, and ?/5 beside it" width="370"> <img src="../images/pictures/teachers/reading-sentence.svg" alt="The Reading Teacher: 'The dog ran after the ball', the word being read lit up" width="370">

**Everyone at their own level.** Four right out of five moves you up a level,
two wrong in a row moves you down. A level you have mastered comes back after
1, 3, 7 and 21 days, so it sticks. Each learner has their own place – *"it's
Sofie's turn"* switches to Sofie – and is the same learner in maths, reading and
words. In a **quiz**, several people take turns, each at their own level.

**Patience.** People think at their own pace, children most of all. After a question the teacher
waits – a full minute by default, up to five – and listens on without the wake
word, so a late answer is still heard. A long silence gets a kind *"take your
time"* and the question again. This is done the OpenVoiceOS way, with the
listener's hybrid mode, by
[ovos-patient-listening](https://github.com/emkay-voice/ovos-patient-listening) –
so it works on any OVOS device, not just Emkay, and the board games use it too.

*"Hint"*, *"say it again"*, *"I don't know"* and *"stop"* work in every teacher.

## Safe and calm

**A safety layer in every teacher.** If someone tells something serious – a
child or a grown-up, in the middle of a maths lesson too – the teacher stays calm and kind (*it was
good that you told me, and it's not your fault*), never asks questions or
promises to keep it secret, points to someone safe to talk to and
gives the country's helpline, stops the lesson, and keeps nothing
about it. It can't be turned off, and *"I need help"* works even in a teacher
that is switched off ([safety.md](https://github.com/emkay-voice/ovos-teacher-core/blob/main/docs/safety.md)).

**Calm mode.** Some people need the teachers to be calmer and more
predictable – children and grown-ups with autism or ADHD, many without any
diagnosis, and anyone tired at the end of the day. It is turned on per learner
in the control panel: short sentences, the same words each time, quiet praise, the
plan said and shown at the start, how many are left, more time to think – and
*"I need a break"* works for everyone ([calm.md](https://github.com/emkay-voice/ovos-teacher-core/blob/main/docs/calm.md)).

## For parents and school teachers

**A grade-by-grade map.** Every teacher has a curriculum map: one ladder for all
countries, by age, from pre-school (age 3) to grade 10. Each grade has goals,
and each goal is practised on levels of the topics; things best done away from
the screen (counting spoons in the drawer, singing nursery rhymes) are marked
as *practical* or *oral* goals. The map is the teacher's own reading of what
children of each age usually learn – **it is not an official national
curriculum**, and it says so.

**Guides to check it by.** Most of the teachers have a guide for teachers and
parents, in the repo and as a PDF: what the teacher is and is not, how a lesson
or a talk goes, every topic with the boards exactly as Emkay shows them, and the
curriculum map. They are made from the teachers themselves, so they show what
the teacher really says and does. The guides for the teachers that are not
reviewed yet say so, and are also what the reviewers read.

| Guide | | What else is in it |
|---|---|---|
| [Maths Teacher](https://github.com/emkay-voice/ovos-skill-math-teacher/blob/main/docs/guide/README.md) | [PDF](https://github.com/emkay-voice/ovos-skill-math-teacher/blob/main/docs/guide/emkay-maths-teacher-guide.pdf) | every topic with its levels and a worked example, homework help, and a sample progress report |
| [Reading Teacher](https://github.com/emkay-voice/ovos-skill-reading-teacher/blob/main/docs/guide/README.md) | [PDF](https://github.com/emkay-voice/ovos-skill-reading-teacher/blob/main/docs/guide/emkay-reading-teacher-guide.pdf) | every game with its levels, the boards, and the questions it answers |
| [AI Teacher](https://github.com/emkay-voice/ovos-skill-ai-teacher/blob/main/docs/guide/README.md) | [PDF](https://github.com/emkay-voice/ovos-skill-ai-teacher/blob/main/docs/guide/emkay-ai-teacher-guide.pdf) | the x-ray and the live demos on a big screen, a lesson plan per level with discussion questions, and worksheets with the key |
| [Copyright Teacher](https://github.com/emkay-voice/ovos-skill-copyright-teacher/blob/main/docs/guide/README.md) | [PDF](https://github.com/emkay-voice/ovos-skill-copyright-teacher/blob/main/docs/guide/emkay-copyright-teacher-guide.pdf) | a lesson as it really goes, lesson plans, and every topic |
| [Religion Teacher](https://github.com/emkay-voice/ovos-skill-religion-teacher/blob/main/docs/guide/README.md) | [PDF](https://github.com/emkay-voice/ovos-skill-religion-teacher/blob/main/docs/guide/emkay-religion-teacher-guide.pdf) | the comparison table, the calendar, and the questions it answers |
| [Brain Teacher](https://github.com/emkay-voice/ovos-skill-brain-teacher/blob/main/docs/guide/README.md) | [PDF](https://github.com/emkay-voice/ovos-skill-brain-teacher/blob/main/docs/guide/en/brain-teacher-guide.pdf) | every talk sentence by sentence with its source, the parts for grown-ups, and the review sheet – also [in Danish](https://github.com/emkay-voice/ovos-skill-brain-teacher/blob/main/docs/guide/da/README.md) |
| [Rights Teacher](https://github.com/emkay-voice/ovos-skill-rights-teacher/blob/main/docs/guide/README.md) | [PDF](https://github.com/emkay-voice/ovos-skill-rights-teacher/blob/main/docs/guide/emkay-rights-teacher-guide.pdf) | how a talk goes, every topic, and the facts with their sources |
| [Body Teacher](https://github.com/emkay-voice/ovos-skill-body-teacher/blob/main/docs/guide/README.md) | [PDF](https://github.com/emkay-voice/ovos-skill-body-teacher/blob/main/docs/guide/emkay-body-teacher-guide.pdf) | turning it on, a lesson word for word, the safety layer, and talking with your child yourself |
| [Science Teacher](https://github.com/emkay-voice/ovos-skill-science-teacher/blob/main/docs/guide/README.md) | [PDF](https://github.com/emkay-voice/ovos-skill-science-teacher/blob/main/docs/guide/emkay-science-teacher-guide.pdf) | every topic, the explanations, the experiments at home, and the data with its sources |
| [Space Teacher](https://github.com/emkay-voice/ovos-skill-space-teacher/blob/main/docs/guide/README.md) | [PDF](https://github.com/emkay-voice/ovos-skill-space-teacher/blob/main/docs/guide/en/space-teacher-guide.pdf) | also [in Danish](https://github.com/emkay-voice/ovos-skill-space-teacher/blob/main/docs/guide/da/README.md) |
| [Health Teacher](https://github.com/emkay-voice/ovos-skill-health-teacher/blob/main/docs/guide/README.md) | [PDF](https://github.com/emkay-voice/ovos-skill-health-teacher/blob/main/docs/guide/en/health-teacher-guide.pdf) | the hand washing buddy, every talk, what it never answers and where to call, the sources, and the review sheet – also [in Danish](https://github.com/emkay-voice/ovos-skill-health-teacher/blob/main/docs/guide/da/README.md) |
| [Tooth Teacher](https://github.com/emkay-voice/ovos-skill-tooth-teacher/blob/main/docs/guide/README.md) | [PDF](https://github.com/emkay-voice/ovos-skill-tooth-teacher/blob/main/docs/guide/emkay-tooth-teacher-guide.pdf) | the brushing buddy, every topic, how much sugar, the questions it answers, and the sources |

The Language, Code and Cooking Teachers don't have a guide yet.

**Seeing how it goes.** *"How am I doing in maths?"* gets a few sentences. The
[control panel](06-control-panel.md) has a page per teacher with the learners and
where each of them is, and the whole progress as a PDF. The
**staff room** (*lærerværelset*) puts it together: one overview per learner with
a section from every teacher – what has been practised, what is due for review
and the mistakes that keep coming back – as one PDF ([staffroom.md](https://github.com/emkay-voice/ovos-teacher-core/blob/main/docs/staffroom.md)).

<img src="../images/pictures/teachers/progress.svg" alt="Sofie's progress: 25 steps mastered, 78 % right, a bar per topic" width="560">

**Seeing it all.** *"Show me all the maths examples"* runs through every topic
with one worked example; *"show me examples of percentages"* runs one topic from
the easiest level to the hardest – nobody is asked anything and nothing is saved.
Handy for a teacher who wants to see what it can do (and for filming it).

## Private, like the rest of Emkay

The learners and their progress are kept in one plain file on the device,
shared by every teacher, and nothing is sent anywhere. The Language Teacher's
dictionary, example sentences and pictures are **offline** packages installed
with it; Emkay leaves OpenVoiceOS' translation plugins out on purpose, because
they send what is said out of the house. The AI Teacher's answers about privacy
come from how *this* device is set up right now – where speech is recognised,
whether anything listens to the room – never from a fixed text.

## Languages

The teachers speak all of Emkay's languages. English and Danish are written by
hand; the others are machine translated and only loosely read through –
corrections from native speakers are very welcome, in the repos or in
[OVOS Localize](https://openvoiceos.github.io/ovos-localize/). Engines never know
the language: alphabets, letter sounds, word lists and the way a time is said
(*"kvart over tre"*, *"halb vier"*) live in each language's own files, so a new
language is content, not code.

## How it is built

<img src="../images/icons/ovos-teacher-core.png" width="44"> **[ovos-teacher-core](https://github.com/emkay-voice/ovos-teacher-core)**
is a shared library for OpenVoiceOS teacher skills. It holds everything a
teacher needs that is not the school subject itself – the lesson, quick
practice, homework help, the quiz, the demo and the talk; the levels and the curriculum
maps (YAML); moving up and down and the reviews; the learners; the board; the
progress report and the staff room; the safety layer and calm mode; the shared
control-panel page and test helpers. So a new
teacher is **engines plus content**: an engine makes one kind of problem, with
its levels, worked steps, hints and typical mistakes, and checks an answer –
right, wrong or *nearly*. It is light, pure Python, so it runs on small devices
too. [How to make a teacher](https://github.com/emkay-voice/ovos-teacher-core/blob/main/docs/new-teacher.md)
walks through it with a small, whole example teacher of European capitals.

<img src="../images/icons/ovos-patient-listening.png" width="44"> **[ovos-patient-listening](https://github.com/emkay-voice/ovos-patient-listening)**
is the patient listening described above, as a library of its own.

Data under other licences is kept out of the Apache-2.0 code, in packages of their own
with their own credits:

| Package | What it is |
|---|---|
| [ovos-teacher-data-wiktionary](https://github.com/emkay-voice/ovos-teacher-data-wiktionary) | words in every Emkay language from Wiktionary – translations, meanings, other words (CC BY-SA 4.0) |
| [ovos-teacher-data-tatoeba](https://github.com/emkay-voice/ovos-teacher-data-tatoeba) | short example sentences with their translations, from Tatoeba (CC BY 2.0 FR) |
| [ovos-teacher-data-pictures](https://github.com/emkay-voice/ovos-teacher-data-pictures) | about 1,900 small pictures (Twemoji) with their names, 1 MB, shared by Emkay's teachers and games (CC BY 4.0) |
| ovos-teacher-data-food-[dk](https://github.com/emkay-voice/ovos-teacher-data-food-dk), [gb](https://github.com/emkay-voice/ovos-teacher-data-food-gb), [fr](https://github.com/emkay-voice/ovos-teacher-data-food-fr), [no](https://github.com/emkay-voice/ovos-teacher-data-food-no), [se](https://github.com/emkay-voice/ovos-teacher-data-food-se) | what is in the food – nutrients per 100 g from each country's own food table – for the Cooking Teacher |

The Code Teacher's hands-on part lives in Emkay Blocks: its lessons are data and its
test runner knows nothing of Blockly, so Emkay Code uses the same lessons, and
CI checks that every lesson's model solution passes its own tests – and that
the wrong ones don't ([blocks/learn](https://github.com/emkay-voice/blocks/blob/main/learn/README.md)).

Every teacher is an ordinary OpenVoiceOS skill: made for Emkay, working on any OVOS.
