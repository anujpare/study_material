"""Lecture 1. Page numbers refer to the lecture PDF including animation frames.
The update examples are original. The two-part message and public trigger
adapt Exercises 3 and 1.1 from Weeks 1–2. The trigger bound is additive.
"""

cards = [
    dict(section="Signing an update", title="Alice releases an app", pages="12–15, 18",
         teach=r"Alice publishes an app update. She uses a **secret key** to make a digital signature for that file. Anyone with her matching **public key** can check the signature.",
         q=r"Bob downloads the file and signature. Which key should his phone use?",
         choices=[
             (r"Bob’s own public key", r"Bob is checking who published the file. His own key would check his own signatures."),
             (r"Alice’s public key", None),
             (r"Alice’s secret key", r"Sharing this key would let every phone sign updates as Alice.")],
         a=[r"Bob needs **Alice’s public key** because Alice signed the update. A key is a string of data used by a signing or checking procedure. The scheme is **asymmetric** because the two keys have different jobs. Alice keeps the power to sign while every phone gets the power to check.",
            dict(flow=[("Alice", "Has her secret key"), ("Bob", "Has Alice’s public key")],
                 steps=[(0, 0, "Signs the update"), (0, 1, "File and signature"), (1, 1, "Checks them together")])]),

    dict(section="Signing an update", title="One changed instruction", pages="13–14, 23",
         q=r"Someone changes one instruction in Alice’s update and keeps her original signature. Why should Bob’s phone reject the download even if the filename is unchanged?",
         a=[r"Alice signed the **contents**. The update is the message, written $m$. A computer represents it as a sequence of zeros and ones called a **bitstring**. Changing an instruction changes that sequence.",
            r"Bob checks the signature against the sequence he actually received. If someone could reliably make it pass for a changed file Alice never signed, they could pass off new content as hers. Detecting such changes is the goal called **integrity**."]),

    dict(section="Signing an update", title="Who can read it?", pages="15–18, 23",
         q=r"Alice emails Bob a signed invitation as ordinary text. Eve sees the email in transit. What does the signature alone let Eve do if she knows Alice’s public key?",
         choices=[
             (r"Read only the signature", r"The invitation itself travelled as ordinary text."),
             (r"Change the date and sign as Alice", r"Knowing how to check a signature does not give Eve the secret signing key."),
             (r"Read the invitation and check it", None)],
         a=[r"Eve can read the message and check the signature just as Bob can. A signature supplies evidence about who signed these contents. Hiding them requires a separate protection called **encryption**.",
            r"The distinction shows up in the output. Verification answers “accept” or “reject.” Decryption recovers a hidden message. Calling signing “encryption in reverse” would miss this difference."]),

    dict(section="Signing an update", title="A substitute key", pages="13–14, 18",
         teach=r"**Authenticity** means the claimed signer really signed the message. Bob chooses which public key to check against.",
         q=r"Eve sends her own file, signature and public key, all labelled “Alice.” What could expose the switch?",
         choices=[
             (r"Use Alice’s trusted key", None),
             (r"Check twice with Eve’s key", r"Eve signed with the matching secret key, so her signature can pass twice."),
             (r"Ask Eve to attach the filename", r"Eve can copy any filename onto her own file.")],
         a=[r"Bob needs an independent reason to believe a particular key belongs to Alice. Otherwise Eve can supply a perfectly matching set of her own.",
            r"One way to establish this link is a **certificate**. An authority Bob already trusts signs a statement connecting Alice’s identity to her public key. Bob can check that statement before checking the update."]),

    dict(section="Signing an update", title="An exam opener", pages="12–18", oral=True,
         q=r"What two goals do digital signatures serve? Use one application to make the difference clear.",
         a=[r"**Authenticity** asks who signed. **Integrity** asks which contents they signed. For an app update, my phone uses the publisher’s trusted public key to check the signature on the file it received.",
            r"An impostor passing off their own key as the publisher’s challenges authenticity. Someone changing the file after the publisher signed it challenges integrity. Both matter even when the update is freely available to everyone."]),

    dict(section="Three algorithms", title="Creating a pair", pages="20–23",
         teach=r"For **key generation** $\mathsf{Gen}$, Alice chooses a positive integer $k$, the **security parameter**. Larger values may require longer keys. The input $1^k$ means a string of $k$ ones.",
         q=r"For $k=4$, which input does Alice use?",
         choices=[
             (r"$100$", r"This represents four in binary. The lecture uses one symbol for each unit of the parameter."),
             (r"$1111$", None),
             (r"$1$", r"Here the superscript counts repetitions. It is not ordinary exponentiation.")],
         a=[r"Four ones make the input length four. This lets us measure how much work key generation takes as $k$ grows. The tiny value here only illustrates the notation.",
            r"Write $\mathsf{pk}$ for the public key and $\mathsf{sk}$ for the secret key. The arrow says to run the procedure on the right and keep its outputs on the left.",
            r"$$(\mathsf{pk},\mathsf{sk})\leftarrow\mathsf{Gen}(1^k)$$",
            r"Key generation uses randomness, so two runs at the same setting can give different pairs."]),

    dict(section="Three algorithms", title="Reading the inputs", pages="13–14, 22–23",
         teach=r"Alice signs the update file, called message $m$, with her secret key $\mathsf{sk}$. We write $\sigma\leftarrow\mathsf{Sign}(\mathsf{sk},m)$, where $\sigma$ (sigma) is the resulting signature. Bob knows her public key $\mathsf{pk}$.",
         q=r"Which three inputs let Bob check this particular file?",
         choices=[
             (r"$\mathsf{pk},m,\sigma$", None),
             (r"$\mathsf{sk},m,\sigma$", r"Bob can verify without access to Alice’s secret key."),
             (r"$\mathsf{pk},\mathsf{sk},\sigma$", r"Without the message, the check could not tell which file Bob received.")],
         a=[r"Bob runs $\mathsf{Vfy}(\mathsf{pk},m,\sigma)$. The public key selects whose signature he checks, the message supplies the exact contents, and the signature supplies the evidence. The result is $1$ for accept or $0$ for reject.",
            r"The **message space** is the set of inputs allowed as messages. The notation $\{0,1\}^{\ast}$ means all finite bitstrings, including the empty string. Some schemes accept only one fixed length."]),

    dict(section="Three algorithms", title="What counts as efficient?", pages="20–23, 46–47",
         teach=r"A **probabilistic polynomial-time** procedure (PPT) may use randomness. For large input lengths $k$, its work is at most a constant times a fixed power of $k$.",
         q=r"Which running time grows too fast to qualify?",
         choices=[
             (r"$100k$ steps", r"Multiplying the length by a fixed number still gives a polynomial."),
             (r"$k^3$ steps", r"The exponent is fixed, so this is a polynomial."),
             (r"$2^k$ steps", None)],
         a=[r"With $2^k$ steps, each extra input symbol doubles the work. This is **exponential** growth. It eventually exceeds every fixed power of $k$, a standard growth fact used in this course.",
            r"The lecture requires all three signature procedures to be PPT. This allows randomness even though a particular procedure, such as verification, may always follow exactly the same steps on the same inputs."]),

    dict(section="Three algorithms", title="Write the scheme", pages="20–23", oral=True,
         q=r"Without using a particular app as an example, write down the three algorithms that define a digital signature scheme. What goes in and what comes out?",
         a=[r"The capital letter $\Sigma$ names the whole scheme. It consists of three probabilistic polynomial-time algorithms. Each runs efficiently and may use randomness.",
            r"**Generate.** For security parameter $k$, input $k$ ones to obtain a public key $\mathsf{pk}$ and a matching secret key $\mathsf{sk}$.",
            r"$$(\mathsf{pk},\mathsf{sk})\leftarrow\mathsf{Gen}(1^k)$$",
            r"**Sign.** For an allowed message $m$, the signer creates the signature $\sigma$.",
            r"$$\sigma\leftarrow\mathsf{Sign}(\mathsf{sk},m)$$",
            r"**Verify.** The checker uses the public key and returns $1$ for accept or $0$ for reject.",
            r"$$\mathsf{Vfy}(\mathsf{pk},m,\sigma)\in\{0,1\}$$",
            r"The symbol $\in$ means “is a member of.” Here the two numbers are the only possible results."]),

    dict(section="Three algorithms", title="An honest rejection", pages="24",
         teach=r"**Correctness** means every honest signature passes with the original message and matching public key. Probability measures chance from $0$ (impossible) to $1$ (certain).",
         q=r"One in a million key pairs rejects an honestly signed update. Is the scheme correct?",
         choices=[
             (r"Yes, failures are rare", r"The lecture requires certainty for every key pair the generator can produce."),
             (r"No, that pair is possible", None),
             (r"Yes, if no attacker caused it", r"Correctness tests honest use, so an attacker need never take part.")],
         a=[r"One possible failing pair is enough. For every security setting, every generated public and secret key pair $(\mathsf{pk},\mathsf{sk})$ and every allowed message $m$, let $\sigma$ be the result of signing $m$ with $\mathsf{sk}$. Then we require",
            r"$$\Pr[\mathsf{Vfy}(\mathsf{pk},m,\sigma)=1]=1.$$",
            r"Here $\Pr$ means probability over the random choices in signing and verification. The inner $1$ means acceptance. The outer $1$ means acceptance is certain."]),

    dict(section="Three algorithms", title="The always-yes verifier", pages="24–28",
         q=r"An app accepts every signature on every update. Does this satisfy correctness? What else would you need before trusting it?",
         a=[r"**Yes.** If the app accepts everything, it certainly accepts every honest signature. Correctness only tests that direction.",
            r"Now submit an update Alice never signed and any string as its signature. The app accepts that too. Producing an accepted signature for a new message is a **forgery**. To define security, we must specify what help an attacker gets and exactly what counts as success."]),

    dict(section="What the attacker gets", title="Who runs the test?", pages="27–29, 37–40",
         teach=r"A **security experiment** is a game. The **challenger** acts as an honest signer and checks the result. The **adversary** is the procedure trying to forge. In a **no-message attack** (NMA), it sees no signed examples.",
         q=r"What key material and examples does an NMA attacker receive?",
         choices=[
             (r"Only the public key", None),
             (r"One signed update and the public key", r"Even one signed example exceeds the NMA allowance."),
             (r"Both keys but no updates", r"The secret key would let the attacker run the honest signing procedure.")],
         a=[r"The adversary gets **only the public key** in this setup. It can run the public verification procedure on its own guesses without asking Alice for help.",
            r"NMA leaves out an important feature of app updates. Anyone who downloaded yesterday’s version may already have seen a genuine signature. A stronger test should let the adversary learn from signed examples."]),

    dict(section="What the attacker gets", title="Choosing in advance", pages="29–31",
         teach=r"A **signing query** requests a signature. In a **non-adaptive chosen-message attack** (naCMA), the attacker fixes all queries before seeing the public key or any replies.",
         q=r"Which request is allowed?",
         choices=[
             (r"Sign the key’s first eight bits", r"The attacker must submit its list before it sees the key."),
             (r"Use reply one as message two", r"The first signature arrives after the whole list is fixed."),
             (r"Sign two preselected files", None)],
         a=[r"The attacker can choose the files freely in advance. The restriction concerns **when** it chooses them. Write $m_1,m_2$ for the two files, $\sigma_1,\sigma_2$ for their respective signatures and $\mathsf{pk}$ for the public key.",
            dict(flow=[("Challenger", "Can generate keys"), ("Attacker", "Chooses both files")],
                 steps=[(1, 0, r"$m_1,m_2$"), (0, 0, "Signs both files"), (0, 1, r"$\mathsf{pk},\sigma_1,\sigma_2$")]),
            r"After receiving the reply, it can use everything it has learned to try a forgery."]),

    dict(section="What the attacker gets", title="One request is enough", pages="30–31",
         teach=r"In an **adaptive chosen-message attack** (CMA), the attacker first sees the public key. It may choose each request using that key and all previous replies.",
         q=r"After seeing the public key, an attacker asks Alice to sign its first eight bits. Which model allows this?",
         choices=[
             (r"NMA", r"NMA allows zero requests."),
             (r"CMA", None),
             (r"naCMA", r"The first request already depends on the public key, which naCMA withholds until the list is fixed.")],
         a=[r"**CMA** permits this request. The attacker learns the value of those eight bits only after seeing the key. It already used information unavailable when a non-adaptive attacker chooses its list.",
            r"With a second request, it could also ask for a signature on a message built from the first reply."]),

    dict(section="What the attacker gets", title="Who chooses the target?", pages="32–34, 51–53",
         teach=r"In **universal unforgeability** (UUF), the challenger assigns a random message. In **existential unforgeability** (EUF), the attacker chooses any message it never asked to have signed.",
         q=r"An attacker can forge for just one file. Which goal lets it choose that file?",
         choices=[
             (r"UUF only", r"In UUF the attacker must handle the assigned target."),
             (r"Both goals", r"With UUF, the special file would have to be assigned by chance."),
             (r"EUF only", None)],
         a=[r"In **EUF**, one example is enough. The attacker can choose its special file and show that a forgery exists. With **UUF**, it has to produce a signature for the file the challenger gave it.",
            r"For example, suppose the challenger chooses uniformly among a thousand files. Uniformly means each is equally likely. The special file comes up with probability $1/1000$, so that particular strategy rarely helps in UUF."]),

    dict(section="What the attacker gets", title="Reading both halves", pages="27–34, 51–53", oral=True,
         q=r"In the name EUF-CMA, what does each half tell you? What would change in UUF-NMA?",
         a=[r"**EUF** specifies the goal. The adversary wins with a valid signature on any message it never asked to have signed. **CMA** specifies its access. It sees the public key and may request signatures one at a time, using what it has seen so far.",
            r"In **UUF-NMA** the challenger gives it the public key and a uniformly chosen target from a finite message space, such as all strings of one fixed length. It has no signing requests. Only an accepted signature on that assigned target wins."]),

    dict(section="Winning the game", title="Fresh or replayed?", pages="38–43",
         teach=r"In EUF-CMA the challenger checks two things. The final signature must verify, and the final **message** must be fresh. Here fresh means absent from the list of signing requests.",
         q=r"An attacker requests a signature on update 7. Which outcome wins?",
         choices=[
             (r"A different valid signature on update 7", r"The signature changed, but update 7 is already on the list."),
             (r"A valid signature on unrequested update 8", None),
             (r"A rejected signature on unrequested update 8", r"Freshness alone is insufficient. Verification must also accept.")],
         a=[r"**Update 8 with an accepted signature** passes both checks. Reusing the signed copy of update 7 would be a **replay**. Even finding a second valid signature for that same file would leave the file on the request list.",
            r"The challenger records the messages precisely so it can distinguish a new signed file from another copy of an old one."]),

    dict(section="Winning the game", title="Two halves of an update", pages="38–43",
         q=r"A developer signs the left and right halves of a two-bit file separately, using a different key for each position. The checker accepts if both halves pass. After requesting $01$ and $10$, which fresh file can you authenticate by reusing the replies?",
         choices=[
             (r"$00$", None),
             (r"$01$", r"This file was already requested, so it fails freshness."),
             (r"None, since the keys differ", r"The left half stays on the left and the right half stays on the right. Each key still checks its original position.")],
         a=[r"Take the signature for the **left zero** from the first reply and the **right zero** from the second. Both signatures stay in the positions for which they were made.",
            dict(table=[["Requested file", "Left bit", "Right bit"], [r"$01$", "Use this zero", "Skip"], [r"$10$", "Skip", "Use this zero"]]),
            r"The checker accepts $00$ even though the attacker never requested it. The two checks authenticate the pieces individually. Neither checks that Alice approved the pieces together. This is a forgery of the combined scheme."]),

    dict(section="Winning the game", title="The examiner’s diagram", pages="37–43", oral=True,
         q=r"Draw one round of EUF-CMA and then the final forgery attempt. What must the challenger remember as rounds repeat?",
         a=[r"The challenger creates a public key $\mathsf{pk}$ and keeps its matching secret key. In round $i$, the attacker chooses a message $m_i$ and receives its signature $\sigma_i$. A star marks the attacker’s final message $m^{\ast}$ and proposed signature $\sigma^{\ast}$.",
            dict(flow=[("Challenger", "Has the key pair"), ("Attacker", "Knows the rules")],
                 steps=[(0, 1, r"$\mathsf{pk}$"), (1, 0, r"$m_i$"), (0, 0, r"Record and sign $m_i$"), (0, 1, r"$\sigma_i$"), (1, 0, r"$m^{\ast},\sigma^{\ast}$"), (0, 0, "Check validity and freshness")]),
            r"Each request may depend on earlier replies. After $q$ requests, call the set of requested messages $Q$. The attacker wins exactly when both lines hold.",
            r"$$\mathsf{Vfy}(\mathsf{pk},m^{\ast},\sigma^{\ast})=1$$",
            r"$$m^{\ast}\notin Q$$",
            r"The first line means verification accepts. The second says the message is absent from the set, even if the attacker made no requests at all."]),

    dict(section="Winning the game", title="How much help?", pages="42–45",
         q=r"A publisher would refuse to sign files chosen by strangers. Why does the security experiment still let an attacker request signatures on arbitrary allowed files?",
         a=[r"The definition should work across applications. A caller might influence the content of a signed receipt or certificate in ways the signature designer did not anticipate. Giving the attacker this freedom in the experiment covers many such uses at once.",
            r"An attacker facing tighter restrictions could imitate those restrictions inside the more generous game by asking only permitted questions. The requirement of a fresh final message prevents it from winning by simply asking for the answer."]),

    dict(section="Measuring security", title="How often does it work?", pages="46–47",
         teach=r"Fix a scheme $\Sigma$, an attacker $A$ and security parameter $k$. The EUF-CMA **advantage** $\mathrm{Adv}_{\Sigma,A}(k)$ in this game is the probability that $A$ wins a fresh run.",
         q=r"What should vary across runs when estimating this probability?",
         choices=[
             (r"Only the last message", r"The attacker may base that message on the public key and earlier replies."),
             (r"Only the attacker’s random choices", r"The key generator and possibly other procedures also make random choices."),
             (r"All random choices in the game", None)],
         a=[r"Run key generation anew. Let the same attacker follow its strategy with fresh randomness. Signing and verification also make fresh random choices if their algorithms call for any.",
            r"Three wins in a thousand runs that each start from scratch would give an **estimate** of $3/1000$. That leaves a harder question. How small must the real probability be as we raise the security parameter?"]),

    dict(section="Measuring security", title="Small enough for all powers", pages="48–49",
         teach=r"A win probability $p(k)$ is **negligible** if each positive integer $c$ has a threshold $k_0$ such that $p(k)<1/k^c$ for all security parameters $k\ge k_0$.",
         q=r"For $p(k)=1/k^2$, which $c$ disproves negligibility?",
         choices=[
             (r"$c=2$, since both sides match", None),
             (r"$c=1$, since both sides shrink", r"For every $k>1$, the probability $1/k^2$ really is smaller than $1/k$."),
             (r"None, since $p(k)$ tends to zero", r"The definition demands a particular rate of decrease. Approaching zero alone is insufficient.")],
         a=[r"Choose $c=2$. The required comparison becomes",
            r"$$1/k^2<1/k^2.$$",
            r"The two sides are always equal, so no threshold can make the strict inequality true. One failed choice of $c$ defeats a requirement that must hold for **every** $c$.",
            r"The threshold may depend on the chosen power. Once we reach that threshold, the comparison must keep holding for every larger setting."]),

    dict(section="Measuring security", title="A lucky guess", pages="48–49, 82–84",
         q=r"A toy signature is exactly $k$ bits long, with just one valid value for a given message. Here $k$ is the security parameter. If all guesses are equally likely, what is the chance that one guess works?",
         choices=[
             (r"$1/(2k)$", r"Every additional bit doubles the number of possibilities, so their count grows exponentially."),
             (r"$1/2^k$", None),
             (r"$0$ for large enough $k$", r"At every finite length, one of the guesses is valid.")],
         a=[r"Each bit has two possibilities. For three bits there are $2\cdot2\cdot2=8$ strings. With $k$ bits there are $2^k$ strings. Exactly one wins, giving probability $1/2^k$.",
            r"This chance is **negligible**. For any fixed positive integer $c$, exponential growth eventually puts $2^k$ above $k^c$. Taking reciprocals of positive numbers reverses the order, so $1/2^k<1/k^c$ from then on. This only evaluates the guessing strategy."]),

    dict(section="Measuring security", title="A complete definition", pages="38–49", oral=True,
         q=r"State EUF-CMA security precisely. Include who gets the key, what may be requested, both winning conditions and the required probability bound.",
         a=[r"For every probabilistic polynomial-time attacker $A$, the challenger generates a key pair at security parameter $k$ and sends the public key. The attacker can request signatures adaptively, with a number of requests bounded by a polynomial in $k$. It submits a message and a signature.",
            r"It wins exactly when verification accepts under that public key and the message was never requested. Let $p_A(k)$ be the chance of this joint event over all randomness in the experiment.",
            r"For each such attacker and every positive integer $c$, there must be a threshold $k_0$ such that",
            r"$$p_A(k)<1/k^c\quad\text{for all } k\ge k_0.$$",
            r"This says the win probability must be negligible for every efficient strategy, including ones we have yet to think of."]),

    dict(section="Measuring security", title="A fixed budget", pages="50",
         teach=r"With **concrete security** $(t,q,\varepsilon)$, any attacker using at most time $t$ and at most $q$ signing requests wins with probability at most $\varepsilon$.",
         q=r"The limit is ten requests. An attacker always wins with eleven. What follows?",
         choices=[
             (r"The guarantee fails", r"A counterexample must meet both resource limits."),
             (r"Ten must also suffice", r"The last reply could be essential to the attack."),
             (r"The guarantee doesn’t apply", None)],
         a=[r"The request limit specifies **which attackers** the guarantee covers. With eleven requests this attacker exceeds the budget. A separate argument would be needed to say what happens with ten.",
            r"The earlier **asymptotic** guarantee describes what eventually happens as the security parameter grows. This version lets us ask for a numerical bound at one chosen setting."]),

    dict(section="Comparing the games", title="Change one rule", pages="30–31, 38–49", oral=True,
         q=r"Give a precise definition of EUF-naCMA. Which step would you change to get EUF-CMA?",
         a=[r"In **EUF-naCMA**, an efficient attacker submits its entire list of messages before seeing either the public key or any signature. The challenger provides a freshly generated public key and signatures on that list under its matching secret key.",
            r"To win, the attacker must output a signature that verifies under this public key on a message outside its list. For every probabilistic polynomial-time attacker, the probability of winning over all random choices must be negligible in the security parameter.",
            r"In **EUF-CMA**, release the public key first and let each new request depend on earlier replies. Keep the winning conditions and probability requirement unchanged."]),

    dict(section="Comparing the games", title="Ordering the six games", pages="29–36", oral=True,
         q=r"How would you order the six security notions from weaker to stronger? Explain why giving the attacker an easier goal makes the security requirement stronger.",
         a=[r"Read each row from left to right and each column from top to bottom. Both moves strengthen the requirement on the scheme.",
            dict(table=[["No queries", "List first", "Adaptive"], ["UUF-NMA", "UUF-naCMA", "UUF-CMA"], ["EUF-NMA", "EUF-naCMA", "EUF-CMA"]]),
            r"Moving right, the attacker gains access. It can always ignore extra help. Moving down, forging for any fresh message suffices, so it can still try a randomly assigned target or choose an easier one.",
            r"**EUF-CMA** is strongest here. The table gives a partial order. Moving down but also left changes the two conditions in opposite directions, so the table alone cannot rank that pair."]),

    dict(section="Comparing the games", title="When timing matters", pages="30–31, 35–36",
         q=r"A faulty version of a scheme with EUF-CMA security publishes an independently chosen random trigger message in its public key. Signing it also reveals the secret key. Which attacker can deliberately request it?",
         choices=[
             (r"A CMA attacker", None),
             (r"A non-adaptive attacker (naCMA)", r"This attacker has already fixed its requests when it learns the trigger."),
             (r"An NMA attacker", r"This attacker sees the trigger but has no signing requests.")],
         a=[r"The **CMA attacker** reads the trigger and requests its signature. With the leaked key it signs a different message, which is fresh.",
            r"Suppose the trigger is uniform among the $2^k$ strings of length $k$, the security parameter. A list of $q$ requests fixed beforehand covers at most $q$ possible triggers. The chance of a leak is therefore at most $q/2^k$.",
            r"Without a hit, every reply is an ordinary signature. Any win then also passes the original check on a fresh message. We can bound the chance of winning by adding the chance of a hit to the original forgery bound. For polynomially many requests, that extra chance stays negligible because exponential growth beats every fixed polynomial."]),

    dict(section="Comparing the games", title="Which direction to prove?", pages="54–62",
         teach=r"We want to prove that EUF-CMA security implies UUF-NMA security. A **reduction** uses a hypothetical attacker against one guarantee to build an attacker against another.",
         q=r"Which starting point would prove this implication?",
         choices=[
             (r"Start with a break of EUF-CMA and break UUF-NMA", r"That would argue for the reverse implication between security guarantees."),
             (r"Start with a break of UUF-NMA and break EUF-CMA", None),
             (r"Start with a signer who knows the secret key", r"Both games withhold the secret key from the attacker.")],
         a=[r"Suppose an efficient attacker could win UUF-NMA with a non-negligible chance. If we could use it to win EUF-CMA with a non-negligible chance too, the original EUF-CMA guarantee would rule out that attacker.",
            r"This is proof by **contrapositive**. To show that one guarantee forces another, show that failure of the second would force failure of the first."]),

    dict(section="Comparing the games", title="Playing both roles", pages="51–54, 63–68",
         q=r"An attacker $A$ expects a public key and a uniformly chosen target in UUF-NMA. Our procedure $B$ receives only a public key from the EUF-CMA challenger. How can $B$ give $A$ exactly the game it expects?",
         a=[r"$B$ forwards the public key $\mathsf{pk}$ and draws a target message $m^{\ast}$ uniformly from the same finite message space, so the choice is unaffected by the key. It gives both to $A$. Call the returned signature $\sigma^{\ast}$.",
            dict(flow=[("Challenger", "Has keys"), ("B", "Runs A"), ("A", "Needs a target")],
                 steps=[(0, 1, r"$\mathsf{pk}$"), (1, 1, r"Draw $m^{\ast}$"), (1, 2, r"$\mathsf{pk},m^{\ast}$"), (2, 1, r"$\sigma^{\ast}$"), (1, 0, r"$m^{\ast},\sigma^{\ast}$"), (0, 0, "Verify")]),
            r"This is a **simulation**. The inputs have exactly the same probabilities as in the real target game. Since $A$ expects no signing replies, $B$ never needs the secret key."]),

    dict(section="Comparing the games", title="Where did we lose probability?", pages="63–70",
         q=r"The reduction $B$ picks a random target, gets a proposed signature from attacker $A$ and forwards both. It never requests a signature. If $A$ wins its target game with probability $p$, how often does $B$ win EUF-CMA?",
         choices=[
             (r"Less often, since the target is random", r"The original target game already used exactly this random choice."),
             (r"Always, since the message is fresh", r"The signature still has to verify."),
             (r"With the same probability $p$", None)],
         a=[r"The message is automatically fresh because $B$ made no signing requests. Both games now depend on the same verification check. The simulated inputs match the real ones, so the win probabilities are **equal**.",
            r"The only extra work is sampling the target and forwarding data, which is efficient for the lecture’s fixed-length messages. In fact, the proof works even with no signing access in the outer game. It already proves that EUF-NMA security implies UUF-NMA security."]),

    dict(section="Limits of security", title="Unlimited time", pages="74–81",
         q=r"Perfect security would rule out forgeries even with unlimited computation. Suppose an attacker gets only the public key and an assigned message. Why does public verification itself make a successful forgery possible?",
         a=[r"The attacker can try candidate signatures in order of increasing length and publicly check each one. **Correctness** guarantees that at least one valid signature exists for the assigned message. An exhaustive search eventually reaches it.",
            r"This rules out **information-theoretic security**, which would have to withstand unlimited computation. The search is simple if verification is deterministic, meaning the same inputs always give the same answer. If verification uses randomness, an unlimited attacker can test every possible sequence of random choices for each candidate and require acceptance every time. The running time bounds how many random bits need testing. An honest signature passes all such checks."]),

    dict(section="Limits of security", title="Variable-length signatures", pages="82–84",
         teach=r"Even a fast attacker might guess correctly. Suppose signatures can have any length from zero up to $L$ bits. There is one empty string, two one-bit strings and four two-bit strings.",
         q=r"If $L=2$, how many candidates must we account for?",
         choices=[
             (r"Four", r"Four counts only the strings with exactly two bits."),
             (r"Seven", None),
             (r"Eight", r"Eight is a convenient upper bound. The actual count here is one smaller.")],
         a=[r"The total is $1+2+4=7$. For maximum length $L$, let $S$ count all candidates. Each extra bit doubles the count for that length.",
            r"$$S=1+2+\cdots+2^L$$",
            r"Doubling this sum shifts every term one place. Subtracting the original cancels all but the largest new term and the initial one.",
            r"$$2S-S=2^{L+1}-1$$",
            r"An efficient attacker draws $L+1$ random bits, all strings equally likely. It erases everything through the first one, returning the empty string if every bit is zero. For example, $101$ gives $01$.",
            r"Every candidate can arise. Put a one in front of it and fill the remaining places on the left with zeros. At least one candidate is valid, so the chance of success is at least $1/2^{L+1}$."]),

    dict(section="Limits of security", title="Why both qualifications?", pages="74–86", oral=True,
         q=r"An examiner asks why the security definition says “every PPT attacker” and “negligible probability.” What goes wrong if we remove either qualification?",
         a=[r"**Why limit time?** PPT means probabilistic polynomial time. With unlimited time, an attacker can enumerate signatures and use public verification to find a valid one. Correctness guarantees success even for a target chosen by somebody else.",
            r"**Why allow a small chance?** Even an efficient attacker can guess a valid signature by luck. Requiring zero chance would exclude every correct scheme. We instead require every efficient attacker’s success probability to fall below every fixed inverse power of the security parameter eventually."]),
]
