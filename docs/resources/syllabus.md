---
code: RD00
title: Course Syllabus
date: 2027-01-06
due: 2027-01-07
type: reading
threads: Course
authors: [Kris Jordan]
---

!!! warning "Spring 2027 draft"
    Enrollment and submission links, the quiz schedule, and final exam and presentation times are provisional. Do not use prior-term submission links.


# Course Syllabus

## General Course Info

* **Title**: Foundations of Software Engineering
* **Term**: Spring 2027
* **Department**: Computer Science (COMP)
* **Course Number**: 423
* **Section**: 001 In-person MWF - 1:25pm to 2:15pm
* **Instructor**: [Kris Jordan](https://www.youtube.com/krisjordan)
    * E-mail: <kris@cs.unc.edu>
    * LinkedIn: <https://www.linkedin.com/in/krisjordan/>

## Course Description, Target Audience, and Prerequisites

This course introduces the fundamentals of software engineering. You will gain experience with technical communication, teamwork, design, project management, production environments, automation, and code review, using modern tools and best practices.

This course is for undergraduate Computer Science majors who want experience in software engineering.

Prerequisite courses: C or better in both COMP301 and COMP211.

## Course Objectives

{% set thread_path = "../threads" %}
{% include "_includes/thread_overview.html" %}

By the end of the semester, you should be able to demonstrate these 18 competencies in your individual work and your contributions to a team.

{% for key, thread in course_threads.items() %}
### {{ thread.name }}

{% include "_includes/competencies.html" %}

{% endfor %}
## Textbooks and Resources

You need a **GitHub account** for coursework and team repositories. A free account is sufficient. See [TK00](../tasks/tk00_devenv.md) for setup instructions.

### Required AI coding subscription

**Budget $20 per month for one paid coding agent plan.** You must maintain access to a professional-tier plan throughout Spring 2027 to participate in COMP 423. We use coding agents to practice defining tasks, reviewing changes, and independently verifying software. This expense replaces a textbook purchase. We provide readings and tutorials online through the course website and Canvas.

Choose **one** of these plans or a higher tier from the same provider. A student promotion that provides the required plan counts. A free-tier account alone does not.

* **[OpenAI ChatGPT Plus](https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus) (recommended)** costs $20 per month. Four monthly payments total $80 before tax. Most class demonstrations use the [OpenAI Codex extension for VS Code](https://developers.openai.com/codex/ide/). For our course tasks, we currently favor Codex over Claude because we expect students to complete more work within the plan's usage limits. Results vary by task and model.
* **[Anthropic Claude Pro](https://claude.com/pricing)** is also accepted ($20 per month when billed monthly).
* **[Google AI Pro](https://one.google.com/about/google-ai-plans/)** is also accepted.

### Student offers

Before subscribing, search your provider’s website for offers for university students. Check which plan the offer covers, who qualifies, and when and at what price the plan renews.

No separate API purchase is required. Follow each assignment's rules about when you may use an agent.

### Optional books

We may source chapters from the following books. You do not need to buy them, but they are excellent resources for your career:

* The Mythical Man-month, Fred Brooks
* Code Complete 2nd Edition, Steve McConnell
* The Pragmatic Programmer, Dave Thomas and Andrew Hunt
* Clean Code and Clean Agile, Robert Martin
* A Philosophy of Software Design, John Ousterhout

## Disclaimer

The instructor may change the syllabus and will announce any changes as early as possible. This semester represents a significant iteration over previous offerings to incorporate AI-enabled software engineering workflows and modern production systems. Expect more frequent updates than in typical courses. Check the course site regularly for changes.

## Modality: In-person

Lecture and office hours are your best resources. Both are in-person only; remote participation is not possible because we focus on group work.

Unlike many CS courses, software engineering is as much about communication and teamwork as it is about programming. You will work in pairs and teams all semester. Being a reliable teammate is critical to your success.

## Course Requirements and Policies

You should attend all lectures and check the course page for updates. Complete all assignments on time.

Please arrive at least five minutes early so class can start on time. Place your bag in the basket under your seat.

## Course Load Expectation

This course is rigorous. Communicating with teammates, reading, designing, and debugging will take significant time. You should expect to spend 3 hours in lecture and about 9 hours per week working outside of class.

We do not recommend taking COMP423 if you are enrolled in 17 or more credit hours.

## Grading Criteria

| Assessment | Weight |
| --- | ---: |
| Attendance and participation | 10% |
| Preparation, Practice, and Proficiency (PPP) | 40% |
| Class project — Simulator | 10% |
| Team project — CSXL | 30% |
| Final examination | 10% |

<span id="individual-coursework-40"></span>

<span id="preparation-practice-and-understanding-40"></span>

### Preparation, Practice, and Proficiency (PPP, 40%)

Your PPP grade reflects three complementary aspects of learning software engineering.

* **Preparation — Readings (RD).** Readings introduce you to concepts and prepare you to participate in class.
* **Practice — Tasks (TK).** Tasks give you experience applying these concepts to software engineering problems. You’ll complete some tasks in pairs. Both partners should be able to explain the full solution.
* **Proficiency — Task, Reading, and Lesson Quizzes (QZ).** Quizzes may ask you to apply concepts from tasks, readings, or class lessons. Most quizzes are individual. Each takes about 20 minutes.

You’ll earn a separate average for each category. **Your PPP grade is the lowest of the three averages.**

#### Why the lowest of three averages?

Taking the lowest of your three averages encourages you to develop proficiency in the aspect of the course you are least comfortable with.

In an era when AI agents can accomplish increasingly sophisticated software engineering tasks on your behalf, it is especially important that you develop the knowledge and judgment necessary to direct, evaluate, and take responsibility for their work.

*This grading approach is adapted from Carnegie Mellon University’s [15-122 course](https://www.cs.cmu.edu/~15122-archive/f26/about.shtml).*

<span id="how-your-grade-is-calculated"></span>

#### How your PPP grade is calculated

**1. Apply the drops.** We drop the two lowest reading scores and the lowest quiz score, including zeros. Every task score counts.

| Category | Scores dropped |
| --- | --- |
| Readings (RD) | Lowest two |
| Tasks (TK) | None |
| Task, Reading, and Lesson Quizzes (QZ) | Lowest one |

**2. Calculate three averages.** Use percentage scores on a 0–100 scale. Each remaining score counts equally within its group. Call the averages $R_{\mathrm{avg}}$ for readings, $T_{\mathrm{avg}}$ for tasks, and $Q_{\mathrm{avg}}$ for quizzes.

$$
\text{Average} = \frac{\text{Sum of retained scores}}{\text{Number of retained scores}}
$$

**3. Take the lowest average.**

$$
\mathrm{PPP} = \min(R_{\mathrm{avg}}, T_{\mathrm{avg}}, Q_{\mathrm{avg}})
$$

**4. Apply the 40% weight.** This category contributes up to 40 points toward your overall course grade.

$$
\text{Course points} = 0.40 \times \mathrm{PPP}
$$

#### Worked example

Suppose your averages after drops are 96% for readings, 92% for tasks, and 85% for quizzes. Your quiz average is the lowest, so your PPP grade is **85%**.

$$
\mathrm{PPP} = \min(96, 92, 85) = 85
$$

$$
0.40 \times 85 = 34
$$

You earn **34 of the 40 possible course points**.

University-approved absences are handled separately under UNC policy.

### Class project — Simulator (10%)

Everyone earns the same simulator score based on how well the class meets its shared goals. Share discoveries, coordinate decisions across groups, and help classmates resolve problems.

### Team project — CSXL (30%)

The [six-week project](../sprints/sp00-cfp.md#six-weeks-in-csxl) begins with team formation on March 15 and closes on April 26. Sprint 0 is due March 29, Sprint 1 on April 11, and Sprint 2 on April 25.

Your team will design, implement, test, and demonstrate features in the [CSXL application](https://csxl.unc.edu/). The weights below are percentages of your overall course grade.

* 5% — Sprint 0 (SP00), requirements and design
* 10% — Sprint 1 (SP01), implementation and integration
* 10% — Sprint 2 (SP02), verification and delivery
* 5% — Final presentation and submission

Peer evaluations inform the assessment of your individual contributions to team and paired work. The project does not require calls to an LLM API.

#### Peer reviews

During the project, give feedback aloud and in writing. Keep each written critique to **half a page**. We assess how useful your feedback is to the receiving team. Use these prompts, adapted from [MIT 6.1040's peer critiques](https://61040.github.io/fa26/assignments/c3/).

* **I like…** Which decision works well, and why?
* **I wish…** What would you change, and how would that help?
* **I wonder…** What question, alternative, or simplification should the team explore?

When you receive feedback, briefly explain what you changed, what you kept, and why.

### Final examination (10%)

The cumulative individual exam asks you to apply course concepts, analyze unfamiliar software, and justify engineering decisions. We will announce the exam and team presentation times when confirmed.

### Attendance and participation (10%)

Participate in classroom activities, technical discussions, and peer feedback. We follow UNC's official [Attendance, Grading, and Examination](https://catalog.unc.edu/policies-procedures/attendance-grading-examination/) policies.

You can miss up to four (4) classes without penalty or needing approval. After four absences, further missed classes will lower your participation grade unless they are university-approved.

### Regrade Requests

You have 48 hours to request a regrade after a grade is posted. Review your work first to understand any mistakes. If we graded something incorrectly, submit a request on Gradescope for that specific question. Do not use regrade requests to ask why something is wrong; come to office hours instead.

### Late policies

Class assignments are due by the end of the lesson on Gradescope.

Other assignments are due at 10:00pm on their due date.

Assignments with 10:00pm deadlines have a 2-hour grace period. After that, a 15% penalty applies. The late period lasts 48 hours.

#### Slip Days

We will drop the late penalties for your first four late assignments. This only removes the penalty; it does not count for assignments you don't turn in. We expect you to hand everything in!

### Grading Scale Breakdown

- A: 94-100
- A-: 90-93
- B+: 87-89
- B: 83-86
- B-: 80-82
- C+: 77-79
- C: 73-76
- C-: 70-72
- D: 60-69
- F: 59 or below

We round the final numerical course grade to the nearest whole number, with half points rounded up.

### Office Hour Expectations

Office hours are a great way to get help. We use the CSXL app to manage the queue; you will be enrolled automatically.

Office hours are **in-person in Sitterson Hall SN136**. Check the CSXL app for the current schedule.

To help our TAs support everyone, please follow these guidelines:

* TAs cannot help you with code you are working on that you cannot explain yourself. This is **especially important** to understand for AI-generated code: it is _your_ responsibility to be able to understand and explain code you are responsible for and you are responsible for all code that you write yourself or generate.

* TAs can help you for up to **20 minutes per day**. This ensures everyone gets help and encourages you to try solving problems on your own or with teammates first. Solving problems yourself is a vital skill for any engineer.

* Please write **thoughtful** help tickets. Explain the problem in detail and what you have already tried. We will help you make progress, but we may ask you to try reasoning through new problems on your own before returning.

### CSXL Team Project Licensing Agreement

You will work in a team of four to build a feature for an open-source project used by UNC CS students. We hope to merge the best projects into the production codebase. Because of this, your work will be licensed under the [MIT License](https://opensource.org/licenses/MIT), and you will receive proper credit for your contributions.

## Honor Code and Collaboration Policy

We encourage you to collaborate with classmates and staff where assignment instructions permit. Complete the final exam and all other work marked individual on your own. Follow each assignment's rules for AI assistance.

**Always cite your collaborators clearly on any work you turn in.**

Do not use AI tools to write your original text drafts. You may use them to get feedback on grammar or clarity, but we want to see your own writing and thinking,  especially for self-reflections.

If you use AI tools for code, you must cite the tools you use in your commits. In some tasks where we expect AI usage, we will require your prompt contexts to be committed to the repository as files of record and specify `git` workflows to show proof-of-work. **You must be able to explain any code you turn in.** You don't need to cite official documentation or standard library examples.

In earlier offerings of the course we had a "Google Rule": no more than 20% of the lines of code you add to an assignment should be written by AI. The world of software engineering is quickly changing, however. This semester there is no limit to AI code generation in projects. You are responsible for understanding and ensuring the correctness of the code you generate and submit, though. The more you generate, the more you need to understand and assume responsibility for.

### Code Review Test

We may ask you to explain any line of code you turned in. **Submitting code you do not understand is intellectually dishonest.** If you cannot explain your work, your grade will be penalized, and you may be reported to the honor court.

## Feedback

If you have suggestions or want to thank the TAs, please use the Spring 2027 course feedback route when announced. We are happy to make improvements when we can!

## University Statements and Resources

### Acceptable Use Policy

By attending the University of North Carolina at Chapel Hill, you agree to abide by the University of North Carolina at Chapel Hill policies related to the acceptable use of IT systems and services. The Acceptable Use Policy (AUP) sets the expectation that you will use the University’s technology resources responsibly, consistent with the University’s mission. In the context of a class, it’s quite likely you will participate in online activities that could include personal information about you or your peers, and the AUP addresses your obligations to protect the privacy of class participants. In addition, the AUP addresses matters of others’ intellectual property, including copyright. These are only a couple of typical examples, so you should consult the full Information Technology Acceptable Use Policy, which covers topics related to using digital resources, such as privacy, confidentiality and intellectual property.

Additionally, consult the Safe Computing at UNC website for information about data security policies, updates, and tips on keeping your identity, information, and devices safe.

### Data Security and Privacy

UNC-Chapel Hill is committed to fulfilling its responsibilities of transparency as a state-sponsored institution of higher learning, protecting certain types of information, and using information Carolina collects only for appropriate purposes. Consult the UNC-Chapel Hill Privacy Statement for additional information.

### University Compliance Office – Accommodations

University Compliance Office (UCO) Accommodations Team (Accommodations – UNC Compliance) receives requests for accommodations for disability, pregnancy and related conditions, and sincerely held religious beliefs and practices through the University’s Policy on Accommodations. UCO Accommodations team determines eligibility and reasonable accommodations consistent with state and federal laws.

### Counseling and Psychological Services

UNC-Chapel Hill is strongly committed to addressing the mental health needs of a diverse student body. The Heels Care Network website is a place to access the many mental health resources at Carolina. CAPS is the primary mental health provider for students, offering timely access to consultation and connection to clinically appropriate services. Go to the CAPS website or visit their facilities on the third floor of the Campus Health building for an initial evaluation to learn more. Students can also call CAPS 24/7 at 919-966-3658 for immediate assistance.

### Title IX Resources

Any student who is impacted by discrimination, harassment, interpersonal (relationship) violence, sexual violence, sexual exploitation, or stalking is encouraged to seek resources on campus or in the community. Reports can be made online to the UCO or by contacting the University’s Title IX Coordinator, Elizabeth Hall, or the Report and Response Managers in the University Compliance Office (UCO) (formerly the Equal Opportunity and Compliance Office).  Please note that I am designated as a Responsible Employee, which means I must report to the UCO any information I receive about the forms of misconduct listed in this paragraph.  If you’d like to speak with a confidential resource, those include Counseling and Psychological Services, the University’s Ombuds Office, and the Gender Violence Services Coordinators. Additional resources are available at safe.unc.edu.

### Policy on Non-Discrimination

As set out in the University’s Policy Statement on Non-Discrimination, the University is committed to providing an environment where all members of our community can learn, work, and thrive. Consistent with these principles and applicable laws, it is therefore the University’s policy not to discriminate on the basis of age, color, disability, gender, gender expression, gender identity, genetic information, national origin, race, religion, sex, sexual orientation or veteran status as consistent with the University’s Policy on Prohibited Discrimination, Harassment and Related Misconduct. No person, on the basis of protected status, shall be excluded from participation in, be denied the benefits of, or be subjected to unlawful discrimination, harassment, or retaliation under any University program or activity, including with respect to employment terms and conditions. The University will consider only relevant factors such as individual abilities and qualifications in admissions, hiring, disciplinary action, and all other decisions and will apply consistent standards of conduct and performance.

If you are experiencing harassment or discrimination, you can seek assistance and file a report through the Report and Response Coordinators (email reportandresponse@unc.edu or see additional contact info at safe.unc.edu) or the University Compliance Office. Please note that I am designated as a Responsible Employee, which means that I must report to the UCO any information I receive about harassment or discrimination.  If you’d like to speak with a confidential resource, those include Counseling and Psychological Services and the University’s Ombuds Office.

All students are expected to adhere to University policy and follow the guidelines of the UNC Student Code of Conduct. Additional information can be found at <https://studentconduct.unc.edu/>.

### Writing Center

For free feedback on any course writing projects, check out UNC’s Writing Center. Writing Center coaches can assist with any writing project, including multimedia projects and application essays, at any stage of the writing process. You don’t even need a draft to come visit. To schedule a 45-minute appointment, review quick tips, or request written feedback online, visit UNC’s Writing Center online.

### Syllabus Changes

The instructor reserves the right to make changes to the syllabus including project due dates and test dates. These changes will be announced as early as possible.
