"""Lecture 1. Page numbers refer to the lecture PDF including animation frames.
The update examples are original. The two-part message and public trigger
adapt Exercises 3 and 1.1 from Weeks 1–2. The trigger bound is additive.
"""

REASONING_AUDIT = {
    "1–5": "The file bytes are the message in this example. Renaming changes only metadata. Authenticity also requires a trusted public key and an uncompromised secret key.",
    "6–11": "Unary encoding makes the input length equal to the security parameter. Polynomial time bounds the work. Perfect correctness requires every genuine signature to pass, even for rare keys.",
    "12–20": "Request timing determines access. The goal determines who selects the target. For EUF, verification and absence from the request set are separate conditions.",
    "21–28": "A negligible bound must hold eventually for each fixed power. A fixed list of q requests covers at most q of the equally likely exceptional messages.",
    "29–34": "An independently sampled target preserves the target game distribution. With no requests the target is fresh. Public verification and correctness exclude unconditional security.",
}

cards = [
    dict(section=r"Signing an update", title=r"Alice releases an app", pages=r"12–15, 18",
         teach=r"Alice’s computer creates two related keys. Alice keeps her **secret key** private and shares her **public key**. She uses the secret key to sign a software update.",
         q=r"Which key does Bob use to check the signature on the update?",
         choices=[
             (r"Bob’s public key", r"Bob would use this key to check a signature made with his own secret key."),
             (r"Alice’s public key", None),
             (r"Alice’s secret key", r"Alice uses that key to create signatures. Bob can check them without knowing it.")],
         a=[
             r"Bob uses Alice’s public key. It matches the secret key she used to sign the update.",
             r"A **digital signature** is a value calculated from a secret key and the data being signed. Here Alice signed the data in the update file.",
             dict(flow=[(r"Alice", r"Has her secret key"), (r"Bob", r"Has Alice’s public key")], steps=[(0, 0, r"Signs the file with her secret key"), (0, 1, r"File and signature"), (1, 1, r"Checks the signature on the file")]),
             r"This use of two related keys is called asymmetric cryptography."]),

    dict(section=r"Signing an update", title=r"One changed instruction", pages=r"13–14, 23",
         setup=r"Alice signs all the data in update.bin. The filename is stored separately and is left out of the calculation.",
         q=r"Will the signature still verify if Bob renames the file? What if he edits an instruction?",
         a=[
             r"Renaming the file leaves the signed data unchanged, so the signature still verifies. Editing an instruction changes the data, so Bob’s phone should reject the original signature.",
             r"A computer represents the data as a sequence of zeros and ones. Each digit is a bit. The sequence is called a bitstring.",
             r"The **message** $m$ is the exact bitstring supplied for signing. Here $m$ consists of all the bits in the file. To protect the filename too, Alice would need to include it in $m$.",
             r"The ability to detect changes to the signed data is called **integrity**."]),

    dict(section=r"Signing an update", title=r"Who can read it?", pages=r"15–18, 23",
         setup=r"Alice posts a readable copy of the update and its signature on a public website. Eve has Alice’s public key.",
         q=r"What can Eve do with these three items?",
         choices=[
             (r"Read only the signature", r"Anyone who can download the update can read it because Alice published it without encryption."),
             (r"Sign a new update as Alice", r"The public key lets Eve check signatures. Alice keeps the key used to create them secret."),
             (r"Read the update and verify the signature", None)],
         a=[
             r"Eve can read the file and **verify** the signature. Verification checks whether the signature is valid for this message under Alice’s public key. Anyone with these three items can perform the same check as Bob.",
             r"Suppose only Bob should be able to read an early release. That goal is called **confidentiality**. Alice can encrypt the update, which turns it into data that Bob needs a decryption key to read. Signing the update leaves it readable."]),

    dict(section=r"Signing an update", title=r"A substitute key", pages=r"13–14, 18",
         teach=r"Bob wants evidence that the update came from Alice. This property is called **authenticity**. Eve signs her own update and labels her own public key “Alice”.",
         q=r"How can Bob detect the substitution?",
         choices=[
             (r"Check the signature with a trusted copy of Alice’s public key", None),
             (r"Check it twice with the key Eve supplied", r"Eve signed with the secret key that matches the public key she sent. Both checks can succeed."),
             (r"Check that the filename is correct", r"Anyone can give a file the same name as Alice’s update.")],
         a=[
             r"Eve’s signature verifies under Eve’s key. Writing Alice’s name next to that key tells Bob nothing about who owns it.",
             r"One way to establish ownership is a **certificate**. An authority that Bob already trusts signs a statement identifying Alice and giving her public key.",
             r"Bob starts with a public key he already trusts, such as the authority’s key installed on his phone. He checks the certificate with that key, then checks the update with the key the certificate identifies as Alice’s."]),

    dict(section=r"Signing an update", title=r"An exam opener", pages=r"12–18",
         oral=True,
         setup=r"Bob’s phone accepts a signed update. Later he discovers a bug in it.",
         q=r"What do authenticity and integrity tell Bob? What must he trust?",
         a=[
             r"Authenticity concerns who signed the update. The signature is evidence that the holder of Alice’s secret key signed it. To attribute it to Alice, Bob must trust that he has her genuine public key and that she alone controls the secret key.",
             r"Integrity concerns what she signed. Bob has evidence that he received the same data Alice signed.",
             r"Both properties can hold even if the program has a bug. The check compares the update with the signed data. It never tests how the program behaves."]),

    dict(section=r"Three algorithms", title=r"Creating a pair", pages=r"20–23",
         teach=r"An **algorithm** is a precise procedure. The key generation algorithm $\mathsf{Gen}$ takes a positive integer $k$ called the **security parameter**. We write its input as $1^k$, a string of $k$ ones.",
         q=r"What does the input look like when $k=4$?",
         choices=[
             (r"$100$", r"This represents four in binary. The lecture uses one symbol for each unit of the parameter."),
             (r"$1111$", None),
             (r"$1$", r"Here the raised number counts how many copies of one to write.")],
         a=[
             r"For $k=4$ we write $1111$. In this notation the raised number counts copies of the symbol 1. This makes the input length exactly $k$, which lets us describe how the work of generating keys grows with $k$.",
             r"A larger $k$ typically makes the scheme harder to defeat, for example by making the keys longer. The keys need not contain exactly $k$ bits.",
             r"We write the public key as $\mathsf{pk}$ and the secret key as $\mathsf{sk}$. The arrow says to run the algorithm on the right and assign its two outputs to the names on the left.",
             r"$$(\mathsf{pk},\mathsf{sk})\leftarrow\mathsf{Gen}(1^k)$$",
             r"The algorithm makes random choices, so two runs with the same input can produce different key pairs."]),

    dict(section=r"Three algorithms", title=r"Reading the inputs", pages=r"13–14, 22–23",
         teach=r"Alice gives the signing algorithm $\mathsf{Sign}$ her secret key $\mathsf{sk}$ and the message $m$. We write the resulting signature as $\sigma$ (sigma). Bob knows Alice’s public key $\mathsf{pk}$.",
         q=r"Which inputs does Bob give the verification algorithm?",
         choices=[
             (r"$\mathsf{pk},m,\sigma$", None),
             (r"$\mathsf{sk},m,\sigma$", r"Bob can verify without access to Alice’s secret key."),
             (r"$\mathsf{pk},\mathsf{sk},\sigma$", r"Without the message, the check could not tell which file Bob received.")],
         a=[
             r"Bob runs $\mathsf{Vfy}(\mathsf{pk},m,\sigma)$. It returns 1 if it accepts this signature for this message under Alice’s public key and 0 if it rejects.",
             r"Before any check, the scheme specifies which messages are allowed. This set is its **message space**. A scheme for two-bit messages allows 00, 01, 10 and 11. A three-bit message is outside that scheme’s input format.",
             r"A scheme that allows every finite bitstring has message space $\{0,1\}^{\ast}$. The star allows any length, including zero."]),

    dict(section=r"Three algorithms", title=r"What counts as efficient?", pages=r"20–23, 46–47",
         teach=r"Let $n$ be the number of bits in the input. A **probabilistic polynomial-time** (PPT) algorithm may use random bits. Its running time must be bounded by a constant times a fixed power of $n$ for all sufficiently large inputs.",
         q=r"Which step count grows too quickly to satisfy this definition?",
         choices=[
             (r"$100n$", r"This is 100 times the first power of the input length."),
             (r"$n^3$", r"The exponent stays at three as the input gets longer."),
             (r"$2^n$", None)],
         a=[
             r"Comparing every bit with every bit, including itself, takes $n^2$ comparisons. With 12 bits that gives $12\cdot12=144$. Doubling the length to 24 gives $24\cdot24=576$, four times as many.",
             r"PPT gives only an upper bound. Knowing that the input has 12 bits does not tell us how many steps a program takes.",
             r"The count $2^n$ doubles with each extra bit. It goes from 4,096 to over 16 million here. Eventually it exceeds any fixed power of $n$ times any fixed constant.",
             r"Here **efficient** means polynomial time. For $\mathsf{Gen}(1^k)$ the input has $k$ bits. For signing, count both the key and the message."]),

    dict(section=r"Three algorithms", title=r"Write the scheme", pages=r"20–23",
         oral=True,
         q=r"What are the three algorithms of a digital signature scheme? Give the inputs and output of each.",
         hint=r"Alice sets up her keys once and signs each new message separately. Bob receives the message and signature and already has one of the keys.",
         a=[
             r"A signature scheme $\Sigma$ (capital sigma) consists of three efficient algorithms. Each can use randomness and runs in polynomial time. An arrow points from a calculation to the result.",
             r"Key generation takes $k$ ones for security parameter $k$. It produces a public key $\mathsf{pk}$ and a matching secret key $\mathsf{sk}$.",
             r"$$(\mathsf{pk},\mathsf{sk})\leftarrow\mathsf{Gen}(1^k)$$",
             r"Alice signs an allowed message $m$ with the secret key. The result is a signature $\sigma$ (lowercase sigma).",
             r"$$\sigma\leftarrow\mathsf{Sign}(\mathsf{sk},m)$$",
             r"Bob checks the signature against the message using the public key. Verification returns 1 for acceptance or 0 for rejection.",
             r"$$\mathsf{Vfy}(\mathsf{pk},m,\sigma)\in\{0,1\}$$",
             r"The symbol $\in$ means “belongs to”. The set $\{0,1\}$ lists the two possible results."]),

    dict(section=r"Three algorithms", title=r"An honest rejection", pages=r"24",
         teach=r"**Correctness** requires every honestly made signature to pass for the original message and matching public key. Probability measures chance from 0 (impossible) to 1 (certain). One key pair in a million causes an honest signature to fail.",
         q=r"Does the scheme satisfy correctness?",
         choices=[
             (r"Yes, because failures are rare", r"The lecture requires acceptance for every key pair the generator can produce."),
             (r"No, because a genuine signature can fail", None),
             (r"Yes, because no one interfered", r"The definition already assumes that everyone follows the algorithms.")],
         a=[
             r"No. The requirement must hold for every security parameter, every key pair $(\mathsf{pk},\mathsf{sk})$ the generator can produce and every allowed message $m$. Even one possible key pair that fails violates it.",
             r"Let $\sigma$ be the result of signing $m$ with $\mathsf{sk}$. The symbol $\Pr$ means probability. Correctness requires the verification algorithm $\mathsf{Vfy}$ to accept with certainty.",
             r"$$\Pr[\mathsf{Vfy}(\mathsf{pk},m,\sigma)=1]=1.$$",
             r"The first 1 is the verifier’s answer. The second 1 says that the probability of getting that answer is 100%, including any randomness used in signing or verification."]),

    dict(section=r"Three algorithms", title=r"The always-yes verifier", pages=r"24–28",
         setup=r"An app accepts every signature on every update.",
         q=r"Does it satisfy correctness? What else would Bob need before trusting it?",
         a=[
             r"Yes. The app accepts every genuine signature, which is all that correctness requires.",
             r"Now suppose Eve submits a file that Alice never signed. Eve invents a signature, and the verifier accepts it. Eve has produced a **forgery**.",
             r"Bob also needs **unforgeability**. An efficient attacker should have only a very small chance of producing a forgery. To say exactly how small, we first need to specify what the attacker is allowed to see and what counts as success."]),

    dict(section=r"What the attacker gets", title=r"Who runs the test?", pages=r"27–29, 37–40",
         teach=r"In a **security game**, the challenger generates keys and checks the result. The adversary, Eve, tries to produce a forgery. In a **no-message attack** (NMA), Eve receives no signed examples.",
         q=r"What does Eve receive at the start of this game?",
         choices=[
             (r"Only the public key", None),
             (r"One signed update and the public key", r"Even one signed example exceeds the NMA allowance."),
             (r"Both keys but no updates", r"The secret key would let the attacker run the honest signing procedure.")],
         a=[
             r"The challenger sends the public key and keeps the secret key. Eve can check any proposed signature herself because verification uses only public information.",
             r"“No-message” describes the help Eve gets. The final check still involves a message and a signature. A person who has already downloaded a signed update has seen more than this game allows."]),

    dict(section=r"What the attacker gets", title=r"Choosing in advance", pages=r"29–31",
         teach=r"A **signing query** asks the challenger to sign a message. In a **non-adaptive chosen-message attack** (naCMA), Eve submits her entire list of queries before seeing the public key or any signature.",
         q=r"Which strategy can Eve use in this experiment?",
         choices=[
             (r"Choose a message based on the public key", r"Eve has to submit her list before she sees the key."),
             (r"Wait for the first reply to choose the next file", r"The list is fixed before the first reply arrives."),
             (r"Submit two messages she chose in advance", None)],
         a=[
             r"Eve requests signatures on files $m_1$ and $m_2$. The challenger signs both with the same secret key and returns the two signatures $\sigma_1,\sigma_2$ with the public key $\mathsf{pk}$.",
             dict(flow=[(r"Challenger", r"Signs each file"), (r"Eve", r"Chooses both files")], steps=[(1, 0, r"$m_1,m_2$"), (0, 0, r"Signs both files"), (0, 1, r"$\mathsf{pk},\sigma_1,\sigma_2$")]),
             r"Only the requests are fixed in advance. Eve may use the key and both replies to choose her final answer."]),

    dict(section=r"What the attacker gets", title=r"One request is enough", pages=r"30–31",
         teach=r"In an **adaptive chosen-message attack** (CMA), Eve sees the public key first. Each request can depend on that key and earlier replies. Suppose eight-bit messages are allowed.",
         q=r"Eve reads the public key and requests a signature on its first eight bits. Which model permits this?",
         choices=[
             (r"NMA", r"NMA allows zero requests."),
             (r"CMA", None),
             (r"naCMA", r"In naCMA, Eve submits the list before she learns the public key.")],
         a=[
             r"Only CMA lets Eve read the key and then choose a message to have signed. Even one request can depend on the key, so Eve can use this extra freedom before she has received a single signature.",
             r"This tells us how Eve obtains examples. A separate rule determines which message she must produce a forgery for."]),

    dict(section=r"What the attacker gets", title=r"Who chooses the target?", pages=r"32–34, 51–53",
         teach=r"Eve wants to forge a signature. Unforgeability is the scheme’s goal. With **universal unforgeability** (UUF), the challenger assigns a random target message. With **existential unforgeability** (EUF), Eve chooses a message she never requested.",
         q=r"Eve can sign just one file. Which rule lets her choose that file as the target?",
         choices=[
             (r"UUF only", r"In UUF the attacker must handle the assigned target."),
             (r"Both goals", r"With UUF, the special file would have to be assigned by chance."),
             (r"EUF only", None)],
         a=[
             r"EUF lets Eve choose that file. “Existential” means that a single new message with a valid signature is enough to win.",
             r"Under UUF, Eve has to sign the particular message the challenger gives her. Suppose it chooses uniformly from 1,000 files, so each file is equally likely. Just one is the file Eve can sign, which gives her a one-in-a-thousand chance of winning.",
             r"It is easier for Eve to win when she gets to choose. That makes EUF the stronger requirement for the scheme when her access to signatures stays the same."]),

    dict(section=r"What the attacker gets", title=r"Reading both halves", pages=r"27–34, 51–53",
         oral=True,
         q=r"In EUF-CMA and UUF-NMA, who chooses the target and what help does Eve receive?",
         a=[
             r"Read the part before the hyphen for the target and the part after it for access to signatures.",
             dict(table=[[r"Game", r"Target", r"Signing requests"], [r"EUF-CMA", r"Eve chooses", r"Adaptive"], [r"UUF-NMA", r"Challenger assigns", r"None"]]),
             r"In EUF-CMA, Eve can use the public key and earlier replies to choose each request. She wins with an accepted signature on an unrequested message.",
             r"In UUF-NMA, the challenger sends the public key and a uniformly chosen target. Eve must produce a valid signature for that target without seeing any signed example. A uniform choice here requires a finite message space, such as all files of a fixed length."]),

    dict(section=r"Winning the game", title=r"Fresh or replayed?", pages=r"38–43",
         teach=r"In EUF-CMA the signature must verify and the message must be **fresh**, meaning Eve never requested a signature on it. Eve asked for update 7 only. Updates 7 and 8 contain different data.",
         q=r"Which submission wins?",
         choices=[
             (r"A different valid signature on update 7", r"The signature changed, but update 7 is already on the list."),
             (r"A valid signature on unrequested update 8", None),
             (r"A rejected signature on unrequested update 8", r"Freshness alone is insufficient. Verification must also accept.")],
         a=[
             r"A valid signature on update 8 wins because the verifier accepts it and Eve never requested that message.",
             r"Returning the signature Eve received for update 7 is called a **replay**. Even a different valid signature on update 7 would fail the freshness requirement. The challenger records the messages Eve requested, so a change to the signature alone makes no difference."]),

    dict(section=r"Winning the game", title=r"Two halves of an update", pages=r"38–43",
         setup=r"Alice signs each bit of a two-bit message separately. She uses one key for the left position and one for the right. Bob checks each position on its own. Alice signs 01 and 10.",
         q=r"Which new message has a signed zero available in each position?",
         choices=[
             (r"00", None),
             (r"01", r"Alice signed 01, and its second bit is 1."),
             (r"Neither message, because the two keys differ", r"Each key corresponds to one position, and Alice signed a zero in both positions on separate occasions.")],
         a=[
             r"The first bit of 01 is zero. The second bit of 10 is also zero. The two signatures on these bits refer to the correct positions in 00.",
             dict(table=[[r"Message", r"Left bit", r"Right bit"], [r"$01$", r"Signed 0", r"Signed 1"], [r"$10$", r"Signed 1", r"Signed 0"]]),
             r"This example separates two claims. Alice approved a zero in each position on different occasions. She never approved the message 00. A verifier that checks only the individual bits cannot establish that Alice signed them together."]),

    dict(section=r"Winning the game", title=r"The examiner’s diagram", pages=r"37–43",
         oral=True,
         setup=r"In the EUF-CMA game, the adversary may ask for signatures before it submits a possible forgery.",
         q=r"Draw the exchange for one request. What information must the challenger keep to decide who wins?",
         a=[
             r"The challenger keeps the secret key and sends the public key $\mathsf{pk}$. In round $i$, Eve requests message $m_i$ and receives signature $\sigma_i$. Stars mark her final message $m^{\ast}$ and signature $\sigma^{\ast}$.",
             dict(flow=[(r"Challenger", r"Has the key pair"), (r"Attacker", r"Knows the rules")], steps=[(0, 1, r"$\mathsf{pk}$"), (1, 0, r"$m_i$"), (0, 0, r"Record and sign $m_i$"), (0, 1, r"$\sigma_i$"), (1, 0, r"$m^{\ast},\sigma^{\ast}$"), (0, 0, r"Check validity and freshness")]),
             r"The challenger keeps the public key and a set $Q$ of requested messages. Two requests for the same file count as $q=2$ requests but give just one entry in $Q$. Eve needs both conditions.",
             r"$$\mathsf{Vfy}(\mathsf{pk},m^{\ast},\sigma^{\ast})=1$$",
             r"$$m^{\ast}\notin Q$$",
             r"The $1$ means acceptance and $\notin$ means “is absent from”. With no requests, $Q$ is empty and every message is fresh."]),

    dict(section=r"Winning the game", title=r"How much help?", pages=r"42–45",
         setup=r"A software company would refuse to sign a stranger’s program.",
         q=r"Why does the chosen-message game let Eve request a signature on any message the scheme allows?",
         a=[
             r"Consider a shop that signs electronic receipts. A customer chooses products and a delivery address. Those choices determine part of the message the shop signs.",
             r"The chosen-message game lets Eve specify the entire receipt. She can therefore request every receipt that a real customer could obtain. A customer’s strategy is also available to Eve.",
             r"A bound on Eve’s chance of forging an unrequested receipt therefore covers customers with fewer choices, provided they have the same information and time limits."]),

    dict(section=r"Measuring security", title=r"How often does it work?", pages=r"46–47",
         teach=r"Fix a scheme $\Sigma$, an attacker $A$ and security parameter $k$. The **advantage** $\mathrm{Adv}_{\Sigma,A}(k)$ here is the probability that $A$ wins the EUF-CMA experiment.",
         q=r"If we repeat the experiment, which random choices should we make again?",
         choices=[
             (r"Only the last message", r"The attacker may base that message on the public key and earlier replies."),
             (r"Only the attacker’s random choices", r"The key generator and possibly other procedures also make random choices."),
             (r"All random choices in the game", None)],
         a=[
             r"In each run the challenger generates a new key pair. We run the same adversary each time, allowing it to draw new random bits. Signing and verification also make new random choices if their algorithms call for any.",
             r"Suppose the attacker wins three times in 1,000 runs. The observed fraction $3/1000$ estimates its win probability at this particular $k$. Another set of runs could give a different fraction. The security definition concerns the actual probability and how it changes as $k$ grows."]),

    dict(section=r"Measuring security", title=r"Small enough for all powers", pages=r"48–49",
         teach=r"Let $p(k)$ be the chance of winning at security parameter $k$. It is **negligible** if, for every positive integer $c$, we eventually have $p(k)<1/k^c$ for all larger $k$. Suppose $p(k)=1/k^2$.",
         q=r"Which choice of $c$ shows that this probability fails the test?",
         choices=[
             (r"$c=2$, since both sides match", None),
             (r"$c=1$, since both sides shrink", r"For every $k>1$, the probability $1/k^2$ really is smaller than $1/k$."),
             (r"None, since $p(k)$ tends to zero", r"The definition demands a particular rate of decrease. Approaching zero alone is insufficient.")],
         a=[
             r"Choose $c=2$. The probability and the bound are then identical. At $k=100$, both equal $1/10{,}000$. The test requires the probability to be strictly smaller.",
             r"This equality holds for every $k$, so there is no point beyond which the probability stays below this bound. A probability can approach zero and still fail to be negligible.",
             r"The order matters. You can pick any fixed power $c$. The starting point may depend on that power, but the inequality must hold from then on. One power for which this is impossible settles the question."]),

    dict(section=r"Measuring security", title=r"A lucky guess", pages=r"48–49, 82–84",
         setup=r"Each signature is exactly $k$ bits long, where $k$ is the security parameter. For one particular message only one signature works.",
         q=r"If every string of that length is equally likely, what is the chance of guessing correctly?",
         choices=[
             (r"$1/(2k)$", r"Every additional bit doubles the number of possibilities, so their count grows exponentially."),
             (r"$1/2^k$", None),
             (r"$0$ for large enough $k$", r"At every finite length, one of the guesses is valid.")],
         a=[
             r"Each bit has two possible values. For example, three bits give $2\cdot2\cdot2=8$ strings. With $k$ bits the same reasoning gives $2^k$ equally likely strings. Exactly one is valid, so the probability is $1/2^k$.",
             r"At $k=4$, this equals $1/k^2$. By $k=10$, we have $1/1024<1/100$. Early ties are allowed because the definition concerns sufficiently large $k$.",
             r"For any fixed positive integer $c$, the exponential $2^k$ eventually stays above $k^c$. A larger denominator gives a smaller fraction, so $1/2^k<1/k^c$ from then on. This shows a random guess has negligible success. A security proof must cover every efficient strategy."]),

    dict(section=r"Measuring security", title=r"A complete definition", pages=r"38–49",
         oral=True,
         q=r"State EUF-CMA security precisely. Include who gets the key, what may be requested, both winning conditions and the required probability bound.",
         hint=r"A replay passes verification but repeats a requested message. State both requirements for winning, then give the probability bound.",
         a=[
             r"Fix a scheme $\Sigma$ and any probabilistic polynomial-time attacker $A$. At security parameter $k$ the challenger generates a key pair, sends the public key and keeps the secret key. The attacker may request signatures on allowed messages, choosing each after seeing earlier replies. Its time bound limits it to polynomially many requests.",
             r"The attacker submits a message and a signature. It wins if and only if verification accepts under that public key and the message was never requested. The advantage $\mathrm{Adv}_{\Sigma,A}(k)$ is the chance of this joint event over all random choices in the game.",
             r"For every such $A$ and every positive integer $c$, there must be a threshold $k_0$ such that the following holds for all $k\ge k_0$.",
             r"$$\mathrm{Adv}_{\Sigma,A}(k)<1/k^c.$$",
             r"The threshold may depend on the attacker and the power. The definition allows occasional success, provided each efficient attacker’s chance of winning is negligible."]),

    dict(section=r"Measuring security", title=r"A fixed budget", pages=r"50",
         teach=r"**Concrete security** $(t,q,\varepsilon)$ means that any attacker using at most time $t$ and at most $q$ signing requests wins with probability at most $\varepsilon$ (epsilon). A guarantee covers ten requests.",
         q=r"An adversary always wins using eleven requests. What can we conclude?",
         choices=[
             (r"The guarantee is false.", r"To contradict the guarantee the adversary would have to obey both limits."),
             (r"Ten requests must also be enough.", r"The result may depend on the eleventh reply."),
             (r"The guarantee says nothing about this case.", None)],
         a=[
             r"The adversary exceeded the request limit. We would need to know how well it does when it must stop after the tenth reply.",
             r"Suppose $\varepsilon=1/1000$. At the chosen security setting, the guarantee bounds the win probability by one in a thousand for every attacker within budget. The time limit, query limit and probability bound can all change with the setting. The earlier **asymptotic** definition describes what happens as that setting grows."]),

    dict(section=r"Comparing the games", title=r"Change one rule", pages=r"30–31, 38–49",
         oral=True,
         q=r"State EUF-naCMA security in the order the game is played. What changes in EUF-CMA?",
         a=[
             r"For EUF-naCMA the attacker first submits the complete list of messages it wants signed. Only then does the challenger supply a freshly generated public key and signatures on those messages under the matching secret key.",
             r"The attacker outputs a message and signature. It wins if and only if verification accepts under that public key and the message was absent from the list. Security requires every probabilistic polynomial-time attacker’s chance of winning, over all random choices, to be negligible in the security parameter.",
             r"In EUF-CMA the challenger sends the public key first. Eve can then use it and each reply to decide what to request next. Only the order and freedom of choice change."]),

    dict(section=r"Comparing the games", title=r"Ordering the six games", pages=r"29–36",
         oral=True,
         q=r"How do the six games compare? Why does more freedom for Eve mean a stronger security requirement?",
         a=[
             r"Read across to change who picks the target and down to change Eve’s access to signatures. Eve must always produce a valid signature for an unrequested message.",
             dict(table=[[r"Requests", r"Assigned", r"Eve picks"], [r"None", r"UUF-NMA", r"EUF-NMA"], [r"List first", r"UUF-naCMA", r"EUF-naCMA"], [r"Adaptive", r"UUF-CMA", r"EUF-CMA"]]),
             r"Moving down gives Eve more freedom. She can always ignore it. For instance, an adaptive attacker can plan a list before seeing the key and then request exactly those messages.",
             r"Moving right also gives Eve more freedom. If she can choose the target, she can still draw one at random. A guarantee that covers more strategies also covers every strategy in the smaller set.",
             r"This is a **partial order**, meaning that the comparison leaves some pairs unranked. EUF-CMA is strongest and UUF-NMA weakest here. Comparing UUF-CMA with EUF-NMA trades access to signatures for control of the target."]),

    dict(section=r"Comparing the games", title=r"When timing matters", pages=r"30–31, 35–36",
         setup=r"The signer treats one message differently. It picks that message uniformly from eight three-bit strings and lists it in the public key. Eve plans two requests.",
         q=r"Who can include that message with certainty?",
         choices=[
             (r"A CMA attacker", None),
             (r"A non-adaptive attacker (naCMA)", r"By the time this attacker reads the key, its entire list is fixed."),
             (r"An NMA attacker", r"This attacker sees the public key but has no signing requests.")],
         a=[
             r"In CMA Eve reads the key first. In naCMA she chooses first. Two distinct requests cover two of eight possibilities, giving a $2/8$ chance of a match.",
             r"For $k$ bits there are $2^k$ equally likely choices. A fixed list of $q$ requests covers at most $q$ of them. The chance of a match is at most $q/2^k$.",
             r"With no match the signer follows the original secure scheme, so a forgery also works there. Even if Eve always wins on a match, this adds at most $q/2^k$ to her win probability.",
             r"If $q$ grows at most polynomially, this extra chance is negligible because $2^k$ eventually outgrows every polynomial."]),

    dict(section=r"Comparing the games", title=r"Which direction to prove?", pages=r"54–62",
         teach=r"We want to show that EUF-CMA security implies UUF-NMA security. A **reduction** uses a hypothetical successful attacker in one game to build an attacker in another.",
         q=r"Which attacker should we assume exists to start the proof?",
         choices=[
             (r"An EUF-CMA adversary that we use to win UUF-NMA", r"This would start by assuming that the security guarantee we were given had failed."),
             (r"A UUF-NMA adversary that we use to win EUF-CMA", None),
             (r"An adversary that knows the secret key", r"Neither experiment gives the adversary the signing key.")],
         a=[
             r"We want to rule out an efficient adversary that often signs the random target in UUF-NMA. Suppose one exists. If we could use it to win EUF-CMA just as often with little extra work, we would contradict the security guarantee we started with.",
             r"This argument uses the **contrapositive**. To prove that the first guarantee implies the second, we show that a failure of the second would imply a failure of the first."]),

    dict(section=r"Comparing the games", title=r"Playing both roles", pages=r"51–54, 63–68",
         setup=r"Attacker $A$ expects a public key and a uniformly chosen target in UUF-NMA. Our algorithm $B$ gets only a public key from the EUF-CMA challenger.",
         q=r"How can $B$ give $A$ the game it expects?",
         hint=r"The challenger already supplies the key. The other input is a message chosen without using that key.",
         a=[
             r"The challenger supplies the public key $\mathsf{pk}$. Algorithm $B$ draws a target $m^{\ast}$ uniformly from the same finite message space as in UUF-NMA, independently of the key. Write $\sigma^{\ast}$ for the signature $A$ returns.",
             dict(flow=[(r"Challenger", r"Has keys"), (r"$B$", r"Runs $A$"), (r"$A$", r"Needs a target")], steps=[(0, 1, r"$\mathsf{pk}$"), (1, 1, r"Draw $m^{\ast}$"), (1, 2, r"$\mathsf{pk},m^{\ast}$"), (2, 1, r"$\sigma^{\ast}$"), (1, 0, r"$m^{\ast},\sigma^{\ast}$"), (0, 0, r"Verify")]),
             r"This is a **simulation**. The key comes from the real key generator, and $B$ draws the target with the same probabilities as the UUF-NMA challenger. Every key and target pair is therefore just as likely in both experiments. Since $A$ expects no signing replies, $B$ needs no secret key."]),

    dict(section=r"Comparing the games", title=r"Where did we lose probability?", pages=r"63–70",
         setup=r"The reduction $B$ draws a random target for attacker $A$ and forwards that target with the signature $A$ returns. It requests no signatures.",
         q=r"If $A$ wins UUF-NMA with probability $p$, how often does $B$ win EUF-CMA?",
         choices=[
             (r"Less often, since the target is random", r"The original target game already used exactly this random choice."),
             (r"Always, since the message is fresh", r"The signature still has to verify."),
             (r"With the same probability $p$", None)],
         a=[
             r"Since $B$ requests no signatures, the target message is fresh. Both games verify the same signature on the same message under the same key. Whenever $A$ wins, $B$ wins too, and whenever $A$ loses, $B$ loses. Their probabilities of success are equal.",
             r"For a fixed target length, $B$ chooses each bit with equal chances for zero and one, independently of earlier bits. This makes every target equally likely. The length grows at most polynomially in the security parameter, so the extra work is efficient.",
             r"EUF-CMA security now forces $p$ to be negligible. That proves UUF-NMA security. Because $B$ never asks for signatures, even EUF-NMA security would have been enough."]),

    dict(section=r"Limits of security", title=r"Unlimited time", pages=r"74–81",
         setup=r"Suppose we required security even against an adversary with unlimited time.",
         q=r"Why would correctness and public verification make that requirement impossible?",
         a=[
             r"Fix a public key and an allowed message. Correctness guarantees that a valid signature exists because the honest signing algorithm can produce one. Public verification means that deciding whether a proposed signature is valid requires no secret information.",
             r"An honest signature has a finite length. For any such length there are finitely many strings up to that length, so unlimited computation removes the obstacle of checking them.",
             r"If verification uses randomness, an honest signature still has to pass for every possible choice of random bits. The running time limits how many such bits the verifier can use, so there are only finitely many choices to consider.",
             r"Security that holds even with unlimited computation is called **information-theoretic security**. Publicly verifiable signatures can offer only a computational guarantee against forgery."]),

    dict(section=r"Limits of security", title=r"Variable-length signatures", pages=r"82–84",
         teach=r"Even a fast attacker might guess correctly. Let $L$ be the maximum signature length in bits. Count every length up to $L$, including the empty string.",
         q=r"For $L=2$, how many candidates are there?",
         choices=[
             (r"Four", r"Four counts only the strings with exactly two bits."),
             (r"Seven", None),
             (r"Eight", r"Eight is a convenient upper bound. The actual count here is one smaller.")],
         a=[
             r"There is one empty string, two strings of length one and four strings of length two. Together they give $1+2+4=7$ candidates.",
             r"Let $S$ be the number of strings of length at most $L$. There are $2^j$ strings of each length $j$. Writing the sum twice shows why it has a simple formula.",
             r"$$S=1+2+4+\cdots+2^L$$",
             r"$$2S=2+4+\cdots+2^{L+1}$$",
             r"When we subtract the first line from the second, every term from 2 through $2^L$ cancels. This leaves $S=2^{L+1}-1$.",
             r"For a fixed message, correctness guarantees that at least one of these strings is a valid signature. A uniform guess therefore succeeds with probability at least $1/S$, which is greater than $1/2^{L+1}$. Even a very small chance can be positive."]),

    dict(section=r"Limits of security", title=r"Why both qualifications?", pages=r"74–86",
         oral=True,
         setup=r"The security definition limits the attacker to probabilistic polynomial time (PPT) and permits a negligible chance of success.",
         q=r"Why would unlimited time or a requirement of zero success each cause a problem?",
         a=[
             r"With unlimited time, the attacker could identify a valid signature using public verification. Correctness guarantees that at least one exists for each allowed message.",
             r"Even with a strict time limit, an attacker can guess. A correct guess has positive probability, so demanding zero success would rule out every correct scheme.",
             r"The course therefore uses **computational security**. For every efficient adversary, the chance of winning must be negligible as the security parameter grows."]),
]
