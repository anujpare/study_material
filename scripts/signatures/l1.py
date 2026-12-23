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
         teach=r"Alice publishes software updates. Her computer generates two related keys for her. Her signing program uses the update file and her **secret key** to produce a **digital signature**. Anyone with her **public key** can check the signature.",
         q=r"Bob downloads the update and its signature. Which key does he need to check the signature?",
         choices=[
             (r"Bob’s public key", r"Bob would use this key to check a signature made with his own secret key."),
             (r"Alice’s public key", None),
             (r"Alice’s secret key", r"Alice uses that key to create signatures. Bob can check them without knowing it.")],
         a=[
             r"Bob uses Alice’s public key because it matches her secret key. Alice can let everyone verify her signatures while keeping the signing key private. This is an example of **asymmetric cryptography**.",
             dict(flow=[(r"Alice", r"Has her secret key"), (r"Bob", r"Has Alice’s public key")], steps=[(0, 0, r"Signs the file with her secret key"), (0, 1, r"File and signature"), (1, 1, r"Checks the signature on the file")]),
             r"What exactly did Alice sign?"]),

    dict(section=r"Signing an update", title=r"One changed instruction", pages=r"13–14, 23",
         q=r"Alice signs the data in a file called update.bin. The filename is stored separately and is left out of the signature calculation. Will the signature still verify if Bob renames the file? What if he edits an instruction instead?",
         a=[
             r"A computer stores a file as a sequence of zeros and ones. Each digit is a **bit**, and the sequence is called a **bitstring**.",
             r"In a digital signature scheme, the **message** $m$ is the exact bitstring the signer chooses to sign. In this example, $m$ consists of all the bits in the file. The filename is separate.",
             r"Renaming the file leaves $m$ unchanged, so the signature still verifies. Editing an instruction changes $m$, so Bob’s phone should reject the original signature.",
             r"The ability to detect changes to signed data is called **integrity**. To protect the filename as well, Alice would need to include it in the message."]),

    dict(section=r"Signing an update", title=r"Who can read it?", pages=r"15–18, 23",
         q=r"Alice publishes the update and its signature on a public website. She does not encrypt the update. Eve knows Alice’s public key. What can Eve do?",
         choices=[
             (r"Read only the signature", r"Anyone who can download the update can read it because Alice published it without encryption."),
             (r"Sign a new update as Alice", r"The public key lets Eve check signatures. Alice keeps the key used to create them secret."),
             (r"Read the update and verify the signature", None)],
         a=[
             r"Eve can read the update for the same reason Bob can. Alice published the file in a form anyone can read. Eve can also **verify** the signature, which means checking whether it is valid for this message under Alice’s public key.",
             r"Suppose Alice wants only Bob to read an early release. That is a different goal, called **confidentiality**. She can encrypt the file so that Bob needs a decryption key to read it. Signing alone leaves the file readable."]),

    dict(section=r"Signing an update", title=r"A substitute key", pages=r"13–14, 18",
         teach=r"Bob wants to know whether the update really came from Alice. This property is called **authenticity**. To check a signature, he needs a public key that he knows belongs to Alice.",
         q=r"Eve signs her own update and labels her public key “Alice”. How can Bob detect the substitution?",
         choices=[
             (r"Check the signature with a trusted copy of Alice’s public key", None),
             (r"Check it twice with the key Eve supplied", r"Eve signed with the secret key that matches the public key she sent. Both checks can succeed."),
             (r"Check that the filename is correct", r"Anyone can give a file the same name as Alice’s update.")],
         a=[
             r"Eve’s signature verifies under Eve’s key. Writing Alice’s name next to that key tells Bob nothing about who owns it.",
             r"One way to establish ownership is a **certificate**. An authority that Bob already trusts signs a statement identifying Alice and giving her public key.",
             r"Bob verifies this statement using the authority’s public key. He can then use Alice’s certified public key to verify the update."]),

    dict(section=r"Signing an update", title=r"An exam opener", pages=r"12–18",
         oral=True,
         q=r"Bob’s phone verifies a software update. What do authenticity and integrity each tell Bob, and what must he trust?",
         a=[
             r"**Authenticity** concerns the source of the update. Bob has evidence that the holder of Alice’s secret key signed it. To attribute the signature to Alice, he must know that the public key belongs to her and assume that nobody else has her secret key.",
             r"**Integrity** concerns the data Alice signed. Bob checks the signature against the exact sequence of bits he received. If someone changes an instruction, that sequence changes even if the filename stays the same.",
             r"These guarantees have limits. Alice could sign a program that contains a bug. A valid signature would still tell Bob who signed the program and which version of the data she signed."]),

    dict(section=r"Three algorithms", title=r"Creating a pair", pages=r"20–23",
         teach=r"An **algorithm** is a precise procedure. The key generation algorithm $\mathsf{Gen}$ takes a positive integer $k$ called the **security parameter**. We write its input as $1^k$, a string of $k$ ones.",
         q=r"What does the input look like when $k=4$?",
         choices=[
             (r"$100$", r"This represents four in binary. The lecture uses one symbol for each unit of the parameter."),
             (r"$1111$", None),
             (r"$1$", r"Here the raised number counts how many copies of one to write.")],
         a=[
             r"The input is 1111. Here the superscript tells us how many ones to write. This convention makes the length of the input equal to the security parameter.",
             r"The security parameter determines the size of the problem the scheme sets for an attacker. For example, increasing it may cause the algorithm to generate longer keys. It need not equal the number of bits in either key.",
             r"We write the public key as $\mathsf{pk}$ and the secret key as $\mathsf{sk}$. The arrow says to run the algorithm on the right and assign its two outputs to the names on the left.",
             r"$$(\mathsf{pk},\mathsf{sk})\leftarrow\mathsf{Gen}(1^k)$$",
             r"The algorithm uses randomness, so two runs with the same input can produce different key pairs."]),

    dict(section=r"Three algorithms", title=r"Reading the inputs", pages=r"13–14, 22–23",
         teach=r"Alice gives the signing algorithm $\mathsf{Sign}$ her secret key $\mathsf{sk}$ and the message $m$. We write the resulting signature as $\sigma$ (sigma). Bob knows Alice’s public key $\mathsf{pk}$.",
         q=r"Which inputs does Bob give the verification algorithm?",
         choices=[
             (r"$\mathsf{pk},m,\sigma$", None),
             (r"$\mathsf{sk},m,\sigma$", r"Bob can verify without access to Alice’s secret key."),
             (r"$\mathsf{pk},\mathsf{sk},\sigma$", r"Without the message, the check could not tell which file Bob received.")],
         a=[
             r"Bob runs $\mathsf{Vfy}(\mathsf{pk},m,\sigma)$. This tests whether the signature is valid for this exact message under Alice’s public key. The algorithm returns 1 if it accepts and 0 if it rejects.",
             r"Which values can Bob use for the message? Each signature scheme specifies a **message space**, the set of inputs it allows as messages. For example, a scheme for two-bit messages accepts 00, 01, 10 and 11 as possible inputs.",
             r"The notation $\{0,1\}^{\ast}$ means all finite sequences of zeros and ones. The star allows any length, including zero."]),

    dict(section=r"Three algorithms", title=r"What counts as efficient?", pages=r"20–23, 46–47",
         teach=r"Let $n$ be the number of bits in the input. A **probabilistic polynomial-time** (PPT) algorithm may use random bits. Its running time must be bounded by a constant times a fixed power of $n$ for all sufficiently large inputs.",
         q=r"Which step count grows too quickly to satisfy this definition?",
         choices=[
             (r"$100n$", r"This is 100 times the first power of the input length."),
             (r"$n^3$", r"The exponent stays at three as the input gets longer."),
             (r"$2^n$", None)],
         a=[
             r"Suppose an algorithm compares every bit with every bit, including itself. For 12 bits it makes $12\cdot12=144$ comparisons. For 24 bits it makes $24\cdot24=576$. Doubling the length multiplies the work by four.",
             r"This is polynomial growth. The definition gives an **upper bound** on the work. It does not say that every 12-bit input takes exactly 144 steps.",
             r"By contrast, $2^n$ doubles with every extra bit. It grows from 4,096 at 12 bits to over 16 million at 24 bits. Eventually it exceeds any fixed power of the length multiplied by any fixed constant.",
             r"In this course **efficient** means polynomial time. For key generation the input length is the number of ones. For signing it includes the lengths of both the key and the message."]),

    dict(section=r"Three algorithms", title=r"Write the scheme", pages=r"20–23",
         oral=True,
         q=r"Define a digital signature scheme. For each of its three algorithms, give the inputs and explain how the next algorithm uses the result.",
         hint=r"Alice sets up her keys once and signs each new message separately. Which information does Bob need to check one of those signatures?",
         a=[
             r"Write $\Sigma$ (capital sigma) for the scheme. Its three algorithms run in probabilistic polynomial time, so they are efficient and may use randomness. Each arrow points to the result.",
             r"**Generate.** For security parameter $k$, input $k$ ones to obtain a public key $\mathsf{pk}$ and a matching secret key $\mathsf{sk}$.",
             r"$$(\mathsf{pk},\mathsf{sk})\leftarrow\mathsf{Gen}(1^k)$$",
             r"**Sign.** The signer uses the secret key and an allowed message $m$ to create a signature $\sigma$ (lowercase sigma).",
             r"$$\sigma\leftarrow\mathsf{Sign}(\mathsf{sk},m)$$",
             r"**Verify.** The verifier checks the signature against the message using the public key. It returns $1$ for accept or $0$ for reject.",
             r"$$\mathsf{Vfy}(\mathsf{pk},m,\sigma)\in\{0,1\}$$",
             r"The symbol $\in$ means “is a member of.” Here the two numbers are the only possible results."]),

    dict(section=r"Three algorithms", title=r"An honest rejection", pages=r"24",
         teach=r"**Correctness** requires every honestly made signature to pass for the original message and matching public key. Probability measures chance from $0$ (impossible) to $1$ (certain).",
         q=r"Suppose one in a million key pairs causes an honest signature to be rejected. Does the scheme satisfy correctness?",
         choices=[
             (r"Yes, because failures are rare", r"The lecture requires acceptance for every key pair the generator can produce."),
             (r"No, because a genuine signature can fail", None),
             (r"Yes, because no one interfered", r"The definition already assumes that everyone follows the algorithms.")],
         a=[
             r"No. Choose any security parameter, any pair of public and secret keys $(\mathsf{pk},\mathsf{sk})$ the generator can produce, and any allowed message $m$. Even a pair that occurs very rarely must work.",
             r"Let $\sigma$ be the result of signing $m$ with $\mathsf{sk}$. The symbol $\Pr$ means probability. Correctness requires the verification algorithm $\mathsf{Vfy}$ to accept with certainty.",
             r"$$\Pr[\mathsf{Vfy}(\mathsf{pk},m,\sigma)=1]=1.$$",
             r"The first 1 is the verifier’s answer. The second 1 says that the probability of getting that answer is 100%, including any randomness used in signing or verification."]),

    dict(section=r"Three algorithms", title=r"The always-yes verifier", pages=r"24–28",
         q=r"An app accepts every signature on every update. Does this satisfy correctness? What else would you need before trusting it?",
         a=[
             r"Yes. **Correctness** requires the verifier to accept genuine signatures. A verifier that always answers yes meets that requirement.",
             r"Now suppose Eve submits a file that Alice never signed. Eve invents a signature, and the verifier accepts it. Eve has produced a **forgery**.",
             r"We also need **unforgeability**, which requires that producing such a forgery be computationally infeasible. To make this precise, we must specify what information Eve has and what she has to produce."]),

    dict(section=r"What the attacker gets", title=r"Who runs the test?", pages=r"27–29, 37–40",
         teach=r"A **security game** is an experiment with two participants. The **challenger** generates the keys and checks the result. The **adversary**, also called the attacker, tries to produce a forgery. In a **no-message attack** (NMA), it receives no signed examples.",
         q=r"What does the challenger give the adversary in this game?",
         choices=[
             (r"Only the public key", None),
             (r"One signed update and the public key", r"Even one signed example exceeds the NMA allowance."),
             (r"Both keys but no updates", r"The secret key would let the attacker run the honest signing procedure.")],
         a=[
             r"The challenger gives the adversary the public key and keeps the secret key private. The adversary can run the verification algorithm itself because verification uses only public information.",
             r"The term “no-message” means that the challenger provides no signatures. The adversary still has to submit a message and a signature for the final check.",
             r"This is a limited model. Anyone who has downloaded a previous update has already seen a signed message. The next two models allow the adversary to request signatures."]),

    dict(section=r"What the attacker gets", title=r"Choosing in advance", pages=r"29–31",
         teach=r"A **signing query** is a request to sign a message. In a **non-adaptive chosen-message attack** (naCMA), the adversary, Eve, submits all her requests before she sees the public key or any signature.",
         q=r"Which strategy can Eve use in this experiment?",
         choices=[
             (r"Choose a message based on the public key", r"Eve has to submit her list before she sees the key."),
             (r"Use the first signature as the second message", r"Eve has already chosen the second message when the first signature arrives."),
             (r"Submit two messages she chose in advance", None)],
         a=[
             r"Suppose Eve submits two files, each as a separate message. The challenger signs both with the same secret key. Write $m_1,m_2$ for the two files, $\sigma_1,\sigma_2$ for their respective signatures and $\mathsf{pk}$ for the public key.",
             dict(flow=[(r"Challenger", r"Holds the key pair"), (r"Attacker", r"Chooses both files")], steps=[(1, 0, r"$m_1,m_2$"), (0, 0, r"Signs both files"), (0, 1, r"$\mathsf{pk},\sigma_1,\sigma_2$")]),
             r"Only the requests are fixed in advance. The attacker can still use the key and both signatures when preparing its final answer."]),

    dict(section=r"What the attacker gets", title=r"One request is enough", pages=r"30–31",
         teach=r"In an **adaptive chosen-message attack** (CMA), the attacker sees the public key first. Each request can depend on that key and earlier replies.",
         q=r"Eve reads the public key and asks Alice to sign its first eight bits. Which model allows this?",
         choices=[
             (r"NMA", r"NMA allows zero requests."),
             (r"CMA", None),
             (r"naCMA", r"In naCMA, Eve submits the list before she learns the public key.")],
         a=[
             r"The relevant detail is **when Eve chooses the message**. Even a single request can depend on the public key. Only the adaptive game allows her to see the key before deciding which message she wants signed.",
             r"These three models specify Eve’s access to signatures. We still need a separate rule for the message on which Eve must produce a forgery."]),

    dict(section=r"What the attacker gets", title=r"Who chooses the target?", pages=r"32–34, 51–53",
         teach=r"Under **universal unforgeability** (UUF), the challenger chooses a random target message. Under **existential unforgeability** (EUF), Eve may choose any message she has never asked the challenger to sign.",
         q=r"Suppose Eve can produce a valid signature for just one particular file. Which rule lets her choose that file as the target?",
         choices=[
             (r"UUF only", r"In UUF the attacker must handle the assigned target."),
             (r"Both goals", r"With UUF, the special file would have to be assigned by chance."),
             (r"EUF only", None)],
         a=[
             r"Under EUF, one successful forgery on a message of Eve’s choice is enough. She can choose the file she knows how to sign as long as she never requested a signature on it.",
             r"Under UUF the challenger assigns the target. Suppose it chooses **uniformly** from 1,000 files, meaning that every file is equally likely. Eve can sign exactly one of those files. Her probability of success is therefore one in 1,000."]),

    dict(section=r"What the attacker gets", title=r"Reading both halves", pages=r"27–34, 51–53",
         oral=True,
         q=r"A security definition specifies both the adversary’s goal and the help it receives. How do EUF-CMA and UUF-NMA differ on these two points?",
         a=[
             r"**EUF** stands for existential unforgeability. The attacker wins by producing a valid signature on a message it never asked the challenger to sign. **CMA** means chosen-message attack. The attacker gets the public key first and can request signatures one at a time, using earlier replies to choose later requests.",
             r"**UUF** means universal unforgeability. The challenger gives the attacker a public key and a uniformly chosen target from a finite message space, such as all files of a fixed length. Only an accepted signature on that target wins. **NMA** means no-message attack, so the attacker gets no signed examples."]),

    dict(section=r"Winning the game", title=r"Fresh or replayed?", pages=r"38–43",
         teach=r"In the EUF-CMA game, the signature must verify and the message must be **fresh**. A message is fresh if Eve never asked the challenger to sign it.",
         q=r"Eve asked for a signature on update 7 only. Updates 7 and 8 contain different data. Which submission wins?",
         choices=[
             (r"A different valid signature on update 7", r"The signature changed, but update 7 is already on the list."),
             (r"A valid signature on unrequested update 8", None),
             (r"A rejected signature on unrequested update 8", r"Freshness alone is insufficient. Verification must also accept.")],
         a=[
             r"A valid signature on update 8 wins because the verifier accepts it and Eve never requested that message.",
             r"Returning the signature Eve received for update 7 is called a **replay**. Even a different valid signature on update 7 would fail the freshness requirement. The challenger records the messages Eve requested, so a change to the signature alone makes no difference."]),

    dict(section=r"Winning the game", title=r"Two halves of an update", pages=r"38–43",
         q=r"Alice signs the two bits of a message separately, using one key for the first position and another for the second. She signs 01 and 10. Which new message has a signed zero available in each position?",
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
         q=r"In the EUF-CMA game, the adversary may ask for signatures before it submits a possible forgery. Draw the exchange for one request. What information must the challenger keep to decide who wins?",
         a=[
             r"The challenger generates a key pair, sends the adversary the public key $\mathsf{pk}$ and keeps the secret key. In round $i$, the attacker chooses a message $m_i$ and receives its signature $\sigma_i$. A star marks the attacker’s final message $m^{\ast}$ and proposed signature $\sigma^{\ast}$.",
             dict(flow=[(r"Challenger", r"Has the key pair"), (r"Attacker", r"Knows the rules")], steps=[(0, 1, r"$\mathsf{pk}$"), (1, 0, r"$m_i$"), (0, 0, r"Record and sign $m_i$"), (0, 1, r"$\sigma_i$"), (1, 0, r"$m^{\ast},\sigma^{\ast}$"), (0, 0, r"Check validity and freshness")]),
             r"The challenger records each requested message in a set $Q$. Let $q$ count requests, including repeats. The attacker needs both a successful check by the verifier $\mathsf{Vfy}$ and a fresh message.",
             r"$$\mathsf{Vfy}(\mathsf{pk},m^{\ast},\sigma^{\ast})=1$$",
             r"$$m^{\ast}\notin Q$$",
             r"The $1$ means acceptance and $\notin$ means “is absent from.” If $q=0$, the set $Q$ is empty, so every message is fresh."]),

    dict(section=r"Winning the game", title=r"How much help?", pages=r"42–45",
         q=r"A software company would refuse to sign a stranger’s program. Why does the chosen-message game let Eve request a signature on any message the scheme allows?",
         a=[
             r"Consider a shop that signs electronic receipts. A customer chooses products and a delivery address. Those choices determine part of the message the shop signs.",
             r"In the chosen-message game Eve gets to choose the entire message. She can therefore request any receipt the customer could have obtained. If even Eve cannot produce a forgery, a customer with fewer choices cannot do so under the same assumptions.",
             r"This is why the definition allows more freedom than a particular application might give its users. Eve still has to produce a valid signature on a message she never requested."]),

    dict(section=r"Measuring security", title=r"How often does it work?", pages=r"46–47",
         teach=r"Fix a scheme $\Sigma$, an attacker $A$ and security parameter $k$. The **advantage** $\mathrm{Adv}_{\Sigma,A}(k)$ here is the probability that $A$ wins the EUF-CMA experiment.",
         q=r"If we repeat the experiment, which random choices should we make again?",
         choices=[
             (r"Only the last message", r"The attacker may base that message on the public key and earlier replies."),
             (r"Only the attacker’s random choices", r"The key generator and possibly other procedures also make random choices."),
             (r"All random choices in the game", None)],
         a=[
             r"In each run the challenger generates a new key pair. We run the same adversary each time, allowing it to draw new random bits. Signing and verification also make new random choices if their algorithms call for any.",
             r"Suppose the attacker wins three of a thousand runs. The fraction $3/1000$ estimates its win probability at this setting. This estimate concerns one value of $k$. A security definition also has to describe what happens to the probability of success as $k$ increases."]),

    dict(section=r"Measuring security", title=r"Small enough for all powers", pages=r"48–49",
         teach=r"Let $p(k)$ be the chance of winning at security parameter $k$. We call it **negligible** if, for every positive integer $c$, the inequality $p(k)<1/k^c$ holds for all sufficiently large $k$.",
         q=r"Suppose $p(k)=1/k^2$. Which choice of $c$ shows that this probability is not negligible?",
         choices=[
             (r"$c=2$, since both sides match", None),
             (r"$c=1$, since both sides shrink", r"For every $k>1$, the probability $1/k^2$ really is smaller than $1/k$."),
             (r"None, since $p(k)$ tends to zero", r"The definition demands a particular rate of decrease. Approaching zero alone is insufficient.")],
         a=[
             r"Choose $c=2$. The definition now requires",
             r"$$1/k^2<1/k^2.$$",
             r"The two sides are equal for every value of $k$. Increasing $k$ can never make the inequality true.",
             r"Why is it insufficient that the probability gets close to zero? For example, at $k=100$ the probability is only one in 10,000. Yet it still equals the bound we need it to fall below.",
             r"The definition lets us choose a different starting point for each power. Once we reach that point the inequality must hold from then on. If even one power fails this test, the probability is not negligible."]),

    dict(section=r"Measuring security", title=r"A lucky guess", pages=r"48–49, 82–84",
         q=r"In a small example, each signature is exactly $k$ bits long, where $k$ is the security parameter. For a given message just one signature works. If every string of that length is equally likely, what is the chance of guessing correctly?",
         choices=[
             (r"$1/(2k)$", r"Every additional bit doubles the number of possibilities, so their count grows exponentially."),
             (r"$1/2^k$", None),
             (r"$0$ for large enough $k$", r"At every finite length, one of the guesses is valid.")],
         a=[
             r"Each bit has two possible values. For example, three bits give $2\cdot2\cdot2=8$ strings. With $k$ bits the same reasoning gives $2^k$ equally likely strings. Exactly one is valid, so the probability is $1/2^k$.",
             r"Compare this with $1/k^2$. At $k=4$ the two chances are equal, but by $k=10$ we have $1/1024<1/100$. Early ties are fine because we care about what happens eventually.",
             r"For any fixed positive integer $c$, the exponential $2^k$ eventually stays above $k^c$. Dividing one by a larger positive number gives a smaller result. Thus $1/2^k<1/k^c$ from then on. This calculation bounds the success of a random guess. To prove unforgeability, we must also account for an adversary that chooses its answer more carefully."]),

    dict(section=r"Measuring security", title=r"A complete definition", pages=r"38–49",
         oral=True,
         q=r"State EUF-CMA security precisely. Include who gets the key, what may be requested, both winning conditions and the required probability bound.",
         hint=r"Suppose Eve returns the exact message and signature she received. Why does she lose even though verification succeeds?",
         a=[
             r"Fix a scheme $\Sigma$ and any probabilistic polynomial-time attacker $A$. At security parameter $k$ the challenger generates a key pair, sends the public key and keeps the secret key. The attacker may request signatures on allowed messages, choosing each after seeing earlier replies. Its time bound limits it to polynomially many requests.",
             r"The attacker submits a message and a signature. It wins if and only if verification accepts under that public key and the message was never requested. The **advantage** $\mathrm{Adv}_{\Sigma,A}(k)$ is the chance of this joint event over all random choices in the game.",
             r"For every such $A$ and every positive integer $c$, there must be a threshold $k_0$ such that the following holds for all $k\ge k_0$.",
             r"$$\mathrm{Adv}_{\Sigma,A}(k)<1/k^c.$$",
             r"This says each efficient attacker’s success must be negligible. The point at which the bound starts to hold can depend on the attacker and on the chosen power."]),

    dict(section=r"Measuring security", title=r"A fixed budget", pages=r"50",
         teach=r"**Concrete security** $(t,q,\varepsilon)$ means that any attacker using at most time $t$ and at most $q$ signing requests wins with probability at most $\varepsilon$ (epsilon).",
         q=r"A guarantee covers ten requests. An adversary always wins using eleven. What can we conclude?",
         choices=[
             (r"The guarantee is false.", r"To contradict the guarantee the adversary would have to obey both limits."),
             (r"Ten requests must also be enough.", r"The result may depend on the eleventh reply."),
             (r"The guarantee says nothing about this case.", None)],
         a=[
             r"The adversary exceeded the request limit. We would need to know how well it does when it must stop after the tenth reply.",
             r"Suppose $\varepsilon=1/1000$. At the chosen security setting, the guarantee bounds the win probability by one in a thousand for every attacker within budget. The time limit, query limit and probability bound can all change with the setting. The earlier **asymptotic** definition describes what happens as that setting grows."]),

    dict(section=r"Comparing the games", title=r"Change one rule", pages=r"30–31, 38–49",
         oral=True,
         q=r"In the non-adaptive chosen-message game (EUF-naCMA), when does the adversary choose its messages? State the full security definition, then explain what changes in the adaptive game.",
         a=[
             r"For **EUF-naCMA** the attacker first submits the complete list of messages it wants signed. Only then does the challenger supply a freshly generated public key and signatures on those messages under the matching secret key.",
             r"The attacker outputs a message and signature. It wins if and only if verification accepts under that public key and the message was absent from the list. Security requires every probabilistic polynomial-time attacker’s chance of winning, over all random choices, to be negligible in the security parameter.",
             r"For **EUF-CMA**, release the public key first and let each new request depend on earlier replies. The win conditions and probability requirement stay the same."]),

    dict(section=r"Comparing the games", title=r"Ordering the six games", pages=r"29–36",
         oral=True,
         q=r"How do the six security definitions compare? Why does giving an adversary more freedom make security harder to achieve?",
         a=[
             r"Read each column as a rule for requesting signatures. In the first row the challenger assigns the target message. In the second row the adversary may choose any message for which it has never requested a signature. In either row it must produce a valid signature on an unsigned message.",
             dict(table=[[r"No queries", r"List first", r"Adaptive"], [r"UUF-NMA", r"UUF-naCMA", r"UUF-CMA"], [r"EUF-NMA", r"EUF-naCMA", r"EUF-CMA"]]),
             r"Moving right gives the adversary more information or more freedom. For instance, an adaptive adversary can always choose its entire list in advance. It can therefore use any strategy allowed in the non-adaptive game.",
             r"Moving down also gives more freedom. An adversary that may choose the target can always draw a random target for itself. Security against the wider range of strategies implies security against the narrower range.",
             r"This is a **partial order**. EUF-CMA is the strongest requirement here and UUF-NMA the weakest. The table alone cannot rank UUF-CMA against EUF-NMA. One gives more access to signatures, the other more choice of target."]),

    dict(section=r"Comparing the games", title=r"When timing matters", pages=r"30–31, 35–36",
         q=r"Suppose a signing program behaves incorrectly on just one message, chosen at random and listed in the public key. Which model lets Eve see the public key before choosing what to have signed?",
         choices=[
             (r"A CMA attacker", None),
             (r"A non-adaptive attacker (naCMA)", r"By the time this attacker reads the key, its entire list is fixed."),
             (r"An NMA attacker", r"This attacker sees the public key but has no signing requests.")],
         a=[
             r"The adaptive game (CMA) lets Eve use the public key when choosing a request. In naCMA she submits the entire list first. How likely is a list chosen in advance to include the exceptional message?",
             r"Suppose the message consists of $k$ bits chosen independently of Eve’s list, with all $2^k$ strings equally likely. A list of $q$ requests contains at most $q$ distinct candidates. With three bits and two different requests the chance is $2/8$. In general it is at most $q/2^k$.",
             r"Until the exceptional message is requested, the signer behaves exactly like the original secure signer. A forgery in those runs is also a forgery in the original scheme. The remaining runs add at most $q/2^k$ to the probability of success.",
             r"For polynomially many requests this extra probability is negligible, since $2^k$ eventually outgrows every polynomial in $k$."]),

    dict(section=r"Comparing the games", title=r"Which direction to prove?", pages=r"54–62",
         teach=r"We want to prove EUF-CMA security implies UUF-NMA security. A **reduction** uses a hypothetical successful attacker in one game to build one in another.",
         q=r"To prove that EUF-CMA security implies UUF-NMA security, which adversary should we start with?",
         choices=[
             (r"An EUF-CMA adversary that we use to win UUF-NMA", r"This would start by assuming that the security guarantee we were given had failed."),
             (r"A UUF-NMA adversary that we use to win EUF-CMA", None),
             (r"An adversary that knows the secret key", r"Neither experiment gives the adversary the signing key.")],
         a=[
             r"We want to rule out an efficient adversary that often signs the random target in UUF-NMA. Suppose one exists. If we could use it to win EUF-CMA just as often with little extra work, we would contradict the security guarantee we started with.",
             r"This argument uses the **contrapositive**. To prove that the first guarantee implies the second, we show that a failure of the second would imply a failure of the first.",
             r"The next step is to explain how a program in the EUF-CMA game can supply everything the UUF-NMA adversary expects."]),

    dict(section=r"Comparing the games", title=r"Playing both roles", pages=r"51–54, 63–68",
         q=r"Attacker $A$ expects a public key and a uniformly chosen target in UUF-NMA. Our algorithm $B$ gets only a public key from the EUF-CMA challenger. How can $B$ give $A$ the game it expects?",
         hint=r"Which input does the EUF-CMA challenger already provide, and which input can the reduction choose for itself?",
         a=[
             r"The challenger gives $B$ a public key. To run $A$, the only additional information $B$ needs is a target message. It keeps the public key $\mathsf{pk}$ unchanged and draws a target $m^{\ast}$ uniformly from the same finite message space, independently of that key. Write $\sigma^{\ast}$ for the signature $A$ returns.",
             dict(flow=[(r"Challenger", r"Has keys"), (r"B", r"Runs A"), (r"A", r"Needs a target")], steps=[(0, 1, r"$\mathsf{pk}$"), (1, 1, r"Draw $m^{\ast}$"), (1, 2, r"$\mathsf{pk},m^{\ast}$"), (2, 1, r"$\sigma^{\ast}$"), (1, 0, r"$m^{\ast},\sigma^{\ast}$"), (0, 0, r"Verify")]),
             r"This is a **simulation**. Every possible key and target pair arrives with exactly the same chance as in the real target game. Since $A$ expects no signing replies, $B$ needs no secret key. It can forward the target and proposed signature as its own answer."]),

    dict(section=r"Comparing the games", title=r"Where did we lose probability?", pages=r"63–70",
         q=r"The reduction $B$ draws a random target for attacker $A$ and forwards that target with the signature $A$ returns. It requests no signatures. If $A$ wins UUF-NMA with probability $p$, how often does $B$ win EUF-CMA?",
         choices=[
             (r"Less often, since the target is random", r"The original target game already used exactly this random choice."),
             (r"Always, since the message is fresh", r"The signature still has to verify."),
             (r"With the same probability $p$", None)],
         a=[
             r"Since $B$ requests no signatures, the target message is fresh. Both games verify the same signature on the same message under the same key. Whenever $A$ wins, $B$ wins too, and whenever $A$ loses, $B$ loses. Their probabilities of success are equal.",
             r"The targets here are all bitstrings of a fixed length bounded by a polynomial in the security parameter. So $B$ can sample a target efficiently by choosing each bit independently, with equal chances for zero and one. If $A$ is efficient, so is $B$.",
             r"EUF-CMA security now forces $p$ to be negligible. That proves UUF-NMA security. Because $B$ never asks for signatures, even EUF-NMA security would have been enough."]),

    dict(section=r"Limits of security", title=r"Unlimited time", pages=r"74–81",
         q=r"Suppose we required security even against an adversary with unlimited time. Why would correctness and public verification make that requirement impossible?",
         a=[
             r"Fix a public key and an allowed message. **Correctness** guarantees that a valid signature exists because the honest signing algorithm can produce one. **Public verification** means that deciding whether a proposed signature is valid requires no secret information.",
             r"Every signature is a finite string of bits. For any given length there are only finitely many strings up to that length. With unlimited computation, the time required to check this finite set is no obstacle.",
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
             r"$$2S=2+4+\cdots+2^L+2^{L+1}$$",
             r"When we subtract the first line from the second, every term from 2 through $2^L$ cancels. This leaves $S=2^{L+1}-1$.",
             r"For a fixed message, correctness guarantees that at least one of these strings is a valid signature. A uniform guess therefore succeeds with probability at least $1/S$, which is greater than $1/2^{L+1}$. Even a very small chance can be positive."]),

    dict(section=r"Limits of security", title=r"Why both qualifications?", pages=r"74–86",
         oral=True,
         q=r"An examiner asks why the security definition says “every PPT attacker” and “negligible probability.” What goes wrong if we remove either qualification?",
         a=[
             r"The restriction to **probabilistic polynomial time** (PPT) specifies which adversaries the scheme must resist. An adversary with unlimited time could use public verification to identify a valid signature. Correctness guarantees that one exists for each allowed message.",
             r"The requirement of **negligible probability** specifies how rarely an efficient adversary may succeed. Even a random guess can be correct, so demanding a probability of exactly zero would exclude every correct scheme.",
             r"Together the two requirements define **computational security**. For each efficient adversary, the chance of winning must eventually be smaller than every fixed inverse power of the security parameter."]),
]
