"""Lecture 5. Pages refer to the supplied PDF including slide reveals.
The small RSA key illustrates arithmetic only. Oral questions are original.
"""
cards = [
    dict(section="RSA keys", title="A public check", pages="16–18",
         teach=r"Alice wants to sign many messages with one key. In this tiny **textbook RSA** example, Bob checks her signature by cubing it, dividing by $55$ and comparing the remainder with the message.",
         q=r"Does signature $4$ pass for message $9$?",
         choices=[
             (r"Yes, because $4^3$ leaves $9$.", None),
             (r"No, because $4^3$ is $64$.", r"There is one more step after cubing. Bob keeps the remainder."),
             (r"Only if $9^3$ leaves $4$.", r"Bob applies the public operation to the proposed signature, then compares the result with the message.")
         ],
         a=[r"Bob gets $4^3=4\cdot4\cdot4=64$. Since $64=55+9$, the remainder is $9$ and the check passes. We write $4^3\bmod 55=9$. The divisor $55$ is the **modulus**. The raised number $3$ in $4^3$ is the **exponent**.",
            r"Together these numbers form Alice’s public key. Alice needs to go the other way. Starting with $9$, how can she find a number whose cube leaves $9$? Her secret key will do this even for huge numbers. A **factor** divides a number exactly. Alice chose two **primes**, numbers above one whose only positive factors are one and themselves. She multiplied $5$ and $11$ to get $55$."]),

    dict(section="RSA keys", title="Counting eligible remainders", pages="16",
         teach=r"Alice multiplies two different primes $P$ and $Q$ to get modulus $N$. Among the remainders $0$ to $N-1$, the **totient** $\varphi(N)$ counts those sharing no factor greater than $1$ with $N$.",
         q=r"With $P=5$ and $Q=11$, how many of the $55$ remainders qualify?",
         choices=[
             (r"$39$", r"Subtracting both lists of multiples removes zero twice."),
             (r"$54$", r"Nonzero remainders such as $5$ and $11$ still share factors with $55$."),
             (r"$40$", None)
         ],
         a=[r"Since $55=5\cdot11$, remove multiples of either prime. There are $11$ multiples of $5$ from $0$ through $50$, and $5$ multiples of $11$ from $0$ through $44$. Only zero appears twice, so add one back.",
            r"$$55-11-5+1=40.$$",
            r"The same count gives $\varphi(N)=PQ-Q-P+1$, or $(P-1)(Q-1)$. The lecture writes $\mathbb Z_N$ for all remainders and $\mathbb Z_N^{\ast}$ for those we kept. Alice needs their count to choose an exponent that undoes cubing."]),

    dict(section="RSA keys", title="Two different moduli", pages="16–18",
         teach=r"Alice uses modulus $N=55$ and public exponent $e=3$. She needs a secret exponent $d$ so the product $ed$ leaves remainder $1$ when divided by the totient $\varphi(N)=40$. We call $d$ the **inverse** of $e$ modulo $40$.",
         q=r"Which secret exponent works?",
         choices=[
             (r"$d=37$", r"Multiplying by $3$ gives $111$. It leaves $1$ modulo $55$, but exponents use the totient here."),
             (r"$d=27$", None),
             (r"$d=13$", r"The product is $39$. It leaves $39$ when divided by $40$. We need remainder $1$.")
         ],
         a=[r"Since $3\cdot27=81=2\cdot40+1$, choose $27$. We write $ed\equiv1\pmod{\varphi(N)}$. The symbol $\equiv$ means both sides leave the same remainder. Use $40$ to choose the exponents and $55$ to sign and verify.",
            r"An inverse exists exactly when $e$ and the totient are **coprime**, meaning their greatest common divisor is one. We write $\gcd(e,\varphi(N))=1$.",
            r"Why care about common factors? If both numbers were even, their multiples could never differ by one. The same issue arises for any shared factor above one. For coprime numbers the **extended Euclidean algorithm** finds multiples that differ by one, here $81$ and $80$."]),

    dict(section="RSA keys", title="Why the powers cancel", pages="16–18",
         hint=r"Check each prime separately. What remainder do you get if the prime divides the input? What theorem applies otherwise?",
         q=r"Let $x$ be any remainder modulo $N=55$. Signing raises it to $27$, then checking raises the result to $3$. Why does this recover $x$, even if $x$ is divisible by $5$?",
         a=[r"Cubing $x^{27}$ multiplies three copies, giving $x^{81}$. Keeping only remainders at each step preserves the final remainder. We can check the two prime factors of $55$ separately.",
            r"For a prime $p$, **Fermat’s little theorem** says that $x^{p-1}$ leaves $1$ modulo $p$ whenever $p$ does not divide $x$.",
            r"Take $p=5$. If $5$ divides $x$, both $x$ and $x^{81}$ leave zero. Otherwise, write $x^{81}=x(x^4)^{20}$. Each group of four copies leaves $1$, so only the first $x$ matters.",
            r"For $11$, either both remainders are zero or we use $x^{81}=x(x^{10})^8$. Both primes divide $x^{81}-x$, so their product $55$ divides it too. That proves the check.",
            r"This explains the totient rule. For prime factors $P,Q$, choosing the exponent product to be one plus a multiple of $(P-1)(Q-1)$ lets us group the extra copies in sets of either $P-1$ or $Q-1$."]),

    dict(section="RSA keys", title="Which direction is hard?", pages="16–17",
         q=r"The RSA public key gives you the modulus $N$ and exponent $e$. Someone also gives you a uniformly random remainder $y$ modulo $N$, so each remainder is equally likely. What does the **RSA problem** ask you to return?",
         choices=[
             (r"A number $x$ with $x^e\bmod N=y$.", None),
             (r"The value of $y^e\bmod N$.", r"This applies the public operation in the easy direction."),
             (r"The two secret prime factors of $N$.", r"Factoring would help you solve the problem, but a correct root alone wins.")
         ],
         a=[r"The challenge fixes the target $y$ in advance. You must find its **root**, an input $x$ that the public operation sends to $y$.",
            r"For $N=55$ and $e=3$, target $y=13$ has root $7$ because $7^3=343=6\cdot55+13$. With only $55$ possibilities we could try them all. The **RSA assumption** concerns how often an efficient algorithm can find the root as the key size grows."]),

    dict(section="RSA keys", title="State the RSA assumption", pages="16–17", oral=True,
         q=r"Give the RSA assumption as an experiment. How do you choose the key and target, what does the algorithm receive, and how likely may it be to win?",
         a=[r"**Set up the experiment.** Let $k$ be the prime size in bits. Draw two distinct random $k$-bit primes $P,Q$. Compute the modulus $N=PQ$ and totient $\varphi(N)=(P-1)(Q-1)$. Choose the public exponent $e$ uniformly among numbers from $1$ to the totient that are coprime to it.",
            r"**Set the task.** Pick the target $y$ uniformly from $\mathbb Z_N$, the remainders modulo $N$. Give the algorithm $N,e,y$ and the size input $1^k$, a string of $k$ ones. It wins if it returns a remainder $x$ with $x^e\bmod N=y$.",
            r"**State the assumption.** Every efficient algorithm wins with **negligible** probability, counting randomness in the key, target and algorithm. For every fixed positive integer $c$, that chance eventually stays below $1/k^c$ as $k$ grows.",
            r"Efficient means **probabilistic polynomial time** (PPT). The algorithm may use random bits and its step count has a polynomial bound in $k$, for example $10k^3$. This assumption fixes a random target. Who fixes the message in the signature game?"]),

    dict(section="Textbook RSA and encoding", title="Who chose the message?", pages="18–20",
         q=r"In textbook RSA, signature $s$ passes for message $m$ when $s^e\bmod N=m$, with public exponent $e$ and modulus $N$. Without Alice’s help, which rule gives a valid pair for every starting remainder and RSA key?",
         choices=[
             (r"Pick a message and use it as its own signature.", r"That works for special messages such as zero, but cubing $4$ modulo $55$ gives $9$."),
             (r"Pick a signature and compute its message.", None),
             (r"Pick a message and raise it to $e$.", r"The public exponent checks a signature. Applying it to a message generally does not give the needed root.")
         ],
         a=[r"Choose $s$ first, then set $m=s^e\bmod N$. That is exactly the equality Bob will check. For instance, with $N=55$ and $e=3$, choosing $s=4$ gives $m=9$.",
            r"This fails **existential unforgeability under a no-message attack** (EUF-NMA). “Existential” means any one valid pair counts, even if the message is meaningless. “No-message” means nobody asked Alice to sign. The RSA assumption still makes sense because its challenger fixes the target first."]),

    dict(section="Textbook RSA and encoding", title="What squaring preserves", pages="20",
         q=r"A textbook RSA signature $4$ verifies for message $9$ by cubing modulo $55$. You square the signature to get $16$. Which message does it verify for?",
         choices=[
             (r"$18$, twice the message.", r"Squaring multiplies a number by itself. It does not generally double it."),
             (r"$9$, the original message.", r"Squaring the signature also changes the result of the public check here."),
             (r"$26$, the square of the message modulo $55$.", None)
         ],
         a=[r"Squaring before cubing gives the same result as cubing before squaring, since both give the sixth power. So $16^3=(4^3)^2$ leaves the same remainder as $9^2=81$, namely $26$.",
            r"More generally, raising a product to a power raises both factors to that power. Under one RSA key, multiplying signatures and taking the remainder therefore gives a signature on the product of the messages modulo the same number.",
            r"The lecture calls this **multiplicatively homomorphic**. What if Bob accepted only numbers that follow a particular format?"]),

    dict(section="Textbook RSA and encoding", title="Adding a prefix", pages="20–24",
         q=r"Bob reads the public RSA result as a block of bits, each a zero or one. He checks that the block ends with the claimed message but ignores the bits before it, called the prefix. Why could someone still choose a signature first and then supply a message?",
         a=[r"Anyone can run Bob’s public calculation on a candidate signature. Once it gives a block of the accepted length, the final bits tell us exactly which message to claim. Every possible prefix passes his test.",
            r"For example, if the block is $101001$ and messages have three bits, Bob accepts $001$. Adding extra bits during signing helps only if the verifier checks a meaningful constraint on the block."]),

    dict(section="Textbook RSA and encoding", title="Checking a formatted block", pages="23–36",
         teach=r"**PKCS #1 v1.5** uses a fixed RSA format. Each block has a marker, padding to fill space, a separator, a hash function identifier and the message’s hash value (digest).",
         q=r"The digest matches but the padding is wrong. What should Bob do?",
         choices=[
             (r"Reject the signature.", None),
             (r"Accept if the identifier matches.", r"The identifier names the hash function. It cannot validate padding."),
             (r"Fix the padding and accept.", r"Repairing bytes would let a different block pass.")
         ],
         a=[r"**Encoding** turns the message into a block with a precise format. Alice signs the block as a number. Bob recovers it with the public operation and compares every byte with a block he builds from the message.",
            dict(encoding=["00 01", "FF … FF", "00", "Hash information", "Digest"]),
            r"A **byte** is eight bits. Here two hexadecimal digits describe one byte. Each FF is eight ones. All the padding must match too.",
            r"The product of two valid blocks can fail this format check. That alone proves no security theorem. The lecture mentions proofs for variants with long digests."]),

    dict(section="Full-domain hashing", title="The full domain", pages="38–43",
         teach=r"**RSA-FDH** skips the separate padding step. A **full-domain hash** turns any message into a number across the entire range RSA can sign.",
         q=r"For modulus $N$, which inputs and outputs does the hash $H$ allow?",
         choices=[
             (r"Only $N$-bit strings to any remainder modulo $N$.", r"The modulus sets the output range. Messages may have any finite length."),
             (r"Any bit string to any remainder modulo $N$.", None),
             (r"Any bit string to nonzero remainders only.", r"The lecture includes every remainder, even zero.")
         ],
         a=[r"The hash $H$ accepts a message of any finite length and returns one remainder. We write this as",
            r"$$H:\{0,1\}^{\ast}\to\mathbb Z_N.$$",
            r"The star allows any finite sequence of zeros and ones, even the empty string. The arrow points to the possible outputs, the integers $0$ through $N-1$. With $N=55$, the range has $55$ values. It matches the range of a random RSA challenge."]),

    dict(section="Full-domain hashing", title="What Alice actually signs", pages="38–43",
         q=r"The hash function $H$ maps the message “blue” to $9$. Alice’s key uses secret exponent $27$, public exponent $3$ and modulus $55$. Which calculation checks a proposed RSA-FDH signature $s$?",
         choices=[
             (r"Does $9^3\bmod55$ equal $s$?", r"This applies the public operation to the hash. Bob needs to apply it to the signature."),
             (r"Does $s^{27}\bmod55$ equal $9$?", r"Only Alice should know the secret signing exponent."),
             (r"Does $s^3\bmod55$ equal $9$?", None)
         ],
         a=[r"Bob computes the hash of “blue” himself. Alice signed that hash by computing $9^{27}\bmod55=4$. Bob checks that $4^3\bmod55=9$, so he accepts.",
            dict(flow=[("Alice", "Secret exponent $27$"), ("Bob", "Public exponent $3$")],
                 steps=[(0,0,r"Hash “blue” to $9$."),(0,0,r"Sign $9$ to get $4$."),(0,1,r"“blue”, signature $4$"),(1,1,r"Hash “blue” to $9$."),(1,1,r"$4^3\bmod55=9$. Accept.")]),
            r"Bob never needs Alice’s secret. Both parties must use the same hash function so they agree about the number that the signature should recover."]),

    dict(section="Full-domain hashing", title="Define RSA-FDH", pages="16–18, 38–43", oral=True,
         q=r"Give the key generation, signing and verification algorithms for RSA-FDH. Why does verification accept an honestly generated signature?",
         a=[r"**Generate.** For size parameter $k$, sample distinct $k$-bit primes $P,Q$. Compute the modulus $N=PQ$ and totient $\varphi(N)=(P-1)(Q-1)$. Draw the public exponent $e$ uniformly from $1$ to the totient among values coprime to it. Compute $d$, the inverse of $e$ modulo the totient.",
            r"Publish $(N,e)$. The signing key $(N,d)$ uses the same public modulus and a private exponent. Both parties agree on a public full-domain hash $H$.",
            r"**Sign.** Hash message $m$ to a remainder $H(m)$. The Greek letter $\sigma$ (sigma) denotes the signature.",
            r"$$\sigma=H(m)^d\bmod N.$$",
            r"**Verify.** Bob hashes $m$ himself. Accept exactly when $\sigma$ is a remainder modulo $N$ and",
            r"$$\sigma^e\bmod N=H(m).$$",
            r"**Why it works.** The two powers combine to give $H(m)^{de}$ modulo $N$. The exponent product $de$ leaves $1$ modulo the totient, so RSA recovers the original hash, even if it shares a factor with $N$."]),

    dict(section="Full-domain hashing", title="What the hash must prevent", pages="38–46",
         q=r"Imagine “blue” and “orange” both hash to $9$. Alice signed only “blue” using RSA-FDH. Why would Bob accept the same signature on “orange”?",
         a=[r"Bob’s public calculation on the signature still gives $9$. He hashes “orange” and gets $9$ too. His check passes because it sees exactly the same numbers. Two different messages with the same hash form a **collision**.",
            r"Making such pairs hard to find is **collision resistance**. That addresses this substitution. To prove that every efficient forger has a tiny chance of winning, the lecture goes further. It studies an ideal hash whose answer for every new message is independently random."]),

    dict(section="Full-domain hashing", title="Name the RSA schemes", pages="20–23, 38–43", oral=True,
         q=r"An examiner asks which RSA signature schemes you know. Name some and explain one difference between the ways they prepare a message.",
         a=[r"**Textbook RSA** signs a message number directly. **PKCS #1 v1.5** signs a precisely formatted block containing a hash. **RSA-FDH** hashes into the entire set of remainders and signs that result.",
            r"All three raise a number to the secret exponent modulo the RSA modulus. They differ in which number reaches that step. Lecture 6 covers **RSA-PSS** (Probabilistic Signature Scheme) and **GHR** (Gennaro, Halevi and Rabin). For now, what would it take to prove RSA-FDH secure?"]),

    dict(section="The random oracle game", title="Ask the same question twice", pages="47–49",
         teach=r"In the **random oracle model** (ROM), everyone asks one ideal service for hashes. For each new message it independently draws and records a uniform random remainder.",
         q=r"Alice gets $9$ for “blue”. Bob asks for “blue” and a new input “red”. What does he get?",
         choices=[
             (r"Always $9$ twice.", r"The oracle remembers values by message. The entry for “blue” does not fix the entry for “red”."),
             (r"Two fresh random draws.", r"The result for “blue” was already fixed, even though Bob is a different caller."),
             (r"$9$, then a fresh draw that could be $9$.", None)
         ],
         a=[r"The service, called an **oracle**, keeps one table for all callers. Each request is a **query**. Filling a row only when someone first asks for it is called **lazy sampling**.",
            dict(table=[["Caller", "Input", "Answer"],["Alice","blue",r"$9$"],["Bob","blue",r"$9$"],["Bob","red","New draw"]]),
            r"For the toy modulus $55$, the chance of another $9$ on “red” is $1/55$, since exactly one of the $55$ equally likely remainders matches. Independent draws can coincide."]),

    dict(section="The random oracle game", title="A limit of the model", pages="50–58",
         q=r"Does a proof in the random oracle model automatically establish the same guarantee when the oracle is replaced by a particular hash program?",
         choices=[
             (r"No. The proof may rely on how ideal answers are chosen.", None),
             (r"Yes, if the program always repeats an answer.", r"Even a program that always returns zero repeats its answers. New inputs also need independent uniform outputs in the model."),
             (r"Yes, if finding collisions is difficult.", r"Difficulty finding equal outputs does not guarantee independent random answers on fresh inputs.")
         ],
         a=[r"Imagine a proof that needs to know a signature for some messages. In the ideal model it can choose a random signature first and use the public RSA calculation to fill in that message’s hash. We’ll check that the resulting answers obey the oracle rules.",
            r"With a fixed public hash program, anyone can run the code to check an answer. The proof has lost the freedom to fill in that table.",
            r"The lecture describes artificial schemes that are secure in the model yet fail for every efficient hash implementation. This shows why we must state the model when giving the theorem."]),

    dict(section="The random oracle game", title="What counts as fresh?", pages="46–49, 59–60",
         teach=r"A forger gets the public key and can request hashes and signatures. To win, it must sign a **fresh** message, one it never asked anyone to sign.",
         q=r"“Blue” and “red” were hashed. Only “blue” was signed. What wins?",
         choices=[
             (r"Another signature on “blue”.", r"The game checks whether the message was previously submitted for signing."),
             (r"A valid signature on “red”.", None),
             (r"Only an unhashed message.", r"Knowing a public hash places no restriction on the message used for the forgery.")
         ],
         a=[r"“Red” remains fresh. Asking for a hash reveals only the number the signature must recover. A signing request would supply the signature itself.",
            r"**EUF** means existential unforgeability. Any one fresh message wins if its signature verifies. **CMA** means chosen-message attack. The forger can adapt its requests to earlier answers. In this EUF-CMA game it can mix the two types of requests in any order."]),

    dict(section="The random oracle game", title="Which query comes first?", pages="59–64", oral=True,
         q=r"In the proof, why may we assume the forger asks for a message’s hash before requesting its signature or presenting it as the forgery? Does that force all hash requests to come first?",
         a=[r"The hash is public. A helper running the forger can insert a missing hash request just before that message is signed or submitted as the forgery. It can ignore the answer. The signer or verifier would consult the same table anyway, so the forger sees the same distribution of replies.",
            r"The order is local to **each message**. Hashing “blue”, signing “blue”, then hashing “red” is allowed. With $q_S$ signing requests the helper adds at most $q_S+1$ hash requests, including the final one.",
            r"We gain a useful guarantee. Every message we might have to sign or verify already has a row in the hash table."]),

    dict(section="Simulating the signer", title="Two games at once", pages="64–75",
         teach=r"Suppose a good forger exists. An RSA challenger gives a solver modulus $N$, public exponent $e$ and target $y$. The solver runs the forger to find a root $x$ with $x^e\bmod N=y$.",
         q=r"Which public key should it give the forger?",
         choices=[
             (r"The challenger’s $(N,e)$.", None),
             (r"A new key whose secret it knows.", r"That makes signing easy, but the eventual forgery would satisfy an equation for a different RSA key."),
             (r"The whole challenge $(N,e,y)$.", r"The public key in the real signature game consists of two values. The proof needs to keep the target’s role hidden.")
         ],
         a=[r"This is a **reduction**. If an efficient forger won often enough, our solver could use it to win the RSA game too often, contradicting the RSA assumption.",
            r"The solver receives a random target in the RSA game. Inside the signature game it gives the forger the same public key, then answers hash and signing requests itself.",
            r"For message $m$, signature $\sigma$ must satisfy $\sigma^e\bmod N=H(m)$, where $H$ is the hash oracle. If the hash equals $y$, that signature is the missing root! How can the solver sign other messages without the secret exponent?"]),

    dict(section="Simulating the signer", title="Choose the root first", pages="75–78",
         q=r"The solver can choose a fresh hash response for message $m$. It wants to know a signature in case the forger later asks. With public exponent $e$ and modulus $N$, how should it use a random remainder $r$?",
         choices=[
             (r"Give hash $r$ and keep $r^e\bmod N$ as the signature.", r"The public operation has to send the signature to the hash. Here it goes the other way."),
             (r"Give hash $r^e\bmod N$ and keep $r$ as the signature.", None),
             (r"Give hash $r$ and keep $r$ as the signature.", r"For instance, cubing $4$ modulo $55$ gives $9$, so $4$ would fail as a signature for the hash $4$.")
         ],
         a=[r"Choose $r$ uniformly. On the first hash request for $m$, return the hash $H(m)=r^e\bmod N$ and privately save $r$. For example, choosing $4$ and cubing modulo $55$ gives the hash $9$. If asked to sign, return $4$.",
            r"This is called **programming the oracle**. Repeats must use the same stored values. One question remains. Does choosing a random signature first give the same chances for every hash value as in the real game?"]),

    dict(section="Simulating the signer", title="Can the forger tell?", pages="16, 48, 78",
         q=r"If $r$ is a uniform random remainder modulo $N$ and $e$ is a valid public RSA exponent, why does $r^e\bmod N$ also look uniform? Could several inputs lead to the same output more often?",
         a=[r"RSA has an inverse. Raising the output to the secret exponent $d$ recovers the original input modulo $N$. If two inputs gave the same output, applying this inverse would have to recover both from the same number. They must be equal.",
            r"That makes the operation a **permutation**, a rearrangement of all $N$ remainders. Exactly one input gives each output. Each appears with probability $1/N$. Choosing fresh independent inputs for different messages gives independent answers too.",
            r"Even the signing replies match. Each hash has just one root, so the saved $r$ is exactly what Alice would have returned. We call this **simulation**. The solver reproduces the answers the forger expects without knowing $d$."]),

    dict(section="Simulating the signer", title="Hide the target", pages="78–82",
         teach=r"The solver guesses which message will be forged. It secretly picks a row number in advance and puts the RSA target $y$ there. Repeats reuse a row.",
         q=r"Requests are “blue”, “blue”, “red”. Which creates row two?",
         choices=[
             (r"“Blue”, on the second request.", r"That would change an existing hash. The index counts new table entries."),
             (r"Neither until a signing request.", r"The hash must already be fixed before the corresponding signing request."),
             (r"“Red”, on its first request.", None)
         ],
         a=[r"“Blue” occupies the first row. Its repeat is a lookup. “Red” creates the second row, so its hash becomes $y$. The solver gives every possible row number up to the query limit an equal chance of being the special one.",
            r"An ordinary row gets a uniform hash by choosing its root first. The special row also gets a uniform hash because the challenger picked $y$ independently at random. Even if two values happen to match, the hashes reveal nothing about the guess."]),

    dict(section="Simulating the signer", title="Signing without the key", pages="78–82",
         q=r"With modulus $55$ and exponent $3$, the solver chose root $4$ for “blue”, giving hash $9$. It assigned challenge $13$ to “red”. Which can it sign from stored roots?",
         choices=[
             (r"Only “blue”.", None),
             (r"Both, since it knows both hashes.", r"The challenger already supplies the hash. A signature must be a root."),
             (r"Neither without the secret exponent.", r"The solver stored a valid signature when choosing the hash for “blue”.")
         ],
         a=[r"For “blue”, the solver returns $4$ because $4^3\bmod55=9$. It has no stored root for “red”, so it stops if asked to sign “red”.",
            r"This is an **abort**. A winning forgery must be on a message never submitted for signing. If the solver guessed that message correctly, it never needs to abort."]),

    dict(section="Extracting the root", title="Read the forgery", pages="78–83",
         q=r"The solver set the hash of “red” to the RSA target $13$. The forger returns a valid signature $7$ on “red” under public exponent $3$ and modulus $55$. What does the solver send to its challenger, and why?",
         a=[r"Send $7$. Verification tells us that the signature cubed leaves the hash of “red”. Since that hash is the challenge, the signature must be the required root.",
            r"$$7^3\bmod55=343\bmod55=13.$$",
            r"This step is **extraction**. We use the verification equation to turn a valid forgery into the answer to the original problem. A forgery on an ordinary row would generally give a root of a different number."]),

    dict(section="Extracting the root", title="Draw the reduction", pages="64–82", oral=True,
         hint=r"Give the solver a table with one row per message. Which row needs a hash supplied from outside, and what is missing from that row?",
         q=r"Draw the RSA challenger, the solver and the forger. Show the hash and signature requests separately. Where does the unknown RSA root first appear on a successful run?",
         a=[r"The solver gets modulus $N$, public exponent $e$ and target $y$. It samples root $r$ for “blue” and puts $y$ in the second row for “red”. Write $\sigma^\ast$ for the forger’s final signature.",
            dict(flow=[("RSA",r"Target $y$"),("Solver","No secret key"),("Forger","Needs a fresh pair")],
                 steps=[(0,1,r"$N,e,y$"),(1,2,r"Key $(N,e)$"),(2,1,"Hash “blue”"),(1,2,r"$r^e\bmod N$"),(2,1,"Sign “blue”"),(1,2,r"$r$"),(2,1,"Hash “red”"),(1,2,r"$y$"),(2,1,r"“red”, $\sigma^\ast$"),(1,0,r"Root $\sigma^\ast$")]),
            r"The unknown root first appears when the forger signs “red”. Its signature satisfies $(\sigma^\ast)^e\bmod N=y$. The RSA challenger never signed anything for the solver."]),

    dict(section="Extracting the root", title="The cost of guessing", pages="64, 81–84",
         teach=r"The forger wins one run in five. There are at most ten distinct hash requests, including inserted ones. The solver guesses one of those ten positions uniformly.",
         q=r"What lower bound does the proof give on the solver’s chance of success?",
         choices=[
             (r"$1/5$", r"This counts every forgery, including ones whose message did not receive the target."),
             (r"$1/10$", r"Guessing a position correctly helps only on a run that also produces a valid fresh forgery."),
             (r"$1/50$", None)
         ],
         a=[r"Imagine a completed winning run of the real game. Exactly one position holds the first hash of the forged message. A hidden independent guess matches it with probability $1/10$.",
            r"Until an abort, every reply looks just as it would in the real game. On a matching winning run there is no abort, because the forged message is fresh. Thus the guaranteed chance is $(1/5)(1/10)=1/50$. This is a lower bound, even if some runs use fewer than ten positions."]),

    dict(section="Extracting the root", title="State the theorem", pages="46, 64, 83–84", oral=True,
         q=r"Under what assumptions is RSA-FDH secure? State the quantitative reduction and explain why losing a factor for the hash guess still proves security as the key size grows.",
         a=[r"**RSA-FDH is EUF-CMA secure in the random oracle model under the RSA assumption.** Even after adaptively requesting signatures and hashes, every efficient forger has negligible probability of signing a fresh message.",
            r"Suppose a forger $A$ wins with probability $\epsilon_A$ using at most $q_H$ hash requests after adding any missing requests. The solver $B$ runs it once, with extra work to simulate the replies. Its RSA success probability $\epsilon_B$ satisfies",
            r"$$\epsilon_B\ge\frac{\epsilon_A}{q_H}.$$",
            r"Equivalently, $\epsilon_A\le q_H\epsilon_B$. The RSA assumption makes the solver’s success negligible. The forger’s request count grows at most polynomially, so multiplying by that count still leaves a negligible probability.",
            r"For example, let $k$ measure key size and suppose $q_H\le k^2$. To get the forger’s chance below $1/k^3$, it suffices to get the solver’s chance below $1/k^5$, since $k^2/k^5=1/k^3$. Negligibility gives that bound eventually, and the same reasoning works for any fixed power."]),

    dict(section="A tighter proof", title="More chances to extract", pages="86–89",
         q=r"A forger asks for a million hashes but only three signatures. Why might the solver want to hide its RSA challenge in more than one hash? What goes wrong if it uses the identical target everywhere?",
         a=[r"Guessing one hash position gives only a one-in-a-million chance of picking the right row on a winning run. Many challenge rows would make a forgery more useful, provided the few signing requests still fall on ordinary rows.",
            r"Returning the identical target everywhere would make all hashes agree. An ideal hash almost never behaves that way for a large modulus.",
            r"A **tighter reduction** keeps more of the forger’s success probability. It uses the multiplication rule from textbook RSA to disguise the same target differently in each special row."]),

    dict(section="A tighter proof", title="Disguise the target", pages="89",
         teach=r"With modulus $55$ and exponent $3$, the solver picks random multiplier $2$ and hides target $13$ in the hash $13\cdot2^3\bmod55=49$. The forged signature is $14$.",
         q=r"How can the solver recover a cube root of $13$?",
         choices=[
             (r"Subtract $2$ from $14$.", r"The hash was multiplied by a cube. Subtracting from the signature does not undo multiplication."),
             (r"Divide $14$ by $2$ modulo $55$.", None),
             (r"Divide $14$ by $2^3$ modulo $55$.", r"That cube appears only after verification. The signature itself contains one factor of $2$.")
         ],
         a=[r"Modular division means multiplying by an inverse. Here $2$ has inverse $28$ because $2\cdot28=56$ leaves $1$ modulo $55$. So dividing the signature by $2$ gives $14\cdot28\bmod55=7$.",
            r"Why divide just once? Cubing the signature gives the disguised hash. In symbols, $14^3\equiv13\cdot2^3\pmod{55}$. Dividing the signature by $2$ divides its cube by $2^3$, cancelling exactly the extra factor. Check that $7^3\bmod55=13$."]),

    dict(section="A tighter proof", title="Why the disguise works", pages="16, 89",
         q=r"For public exponent $e$ and modulus $N$, a solver hides a fixed RSA target $y$ in a hash by returning $yr^e\bmod N$ with a fresh uniform remainder $r$. When does this give a uniform hash?",
         a=[r"**For uniform hashes, check the target.** The RSA power rearranges all remainders. If $y$ and $N$ are coprime, multiplying by $y$ is reversible and rearranges them again. Thus every output remains equally likely. If both were divisible by $5$, for example, every answer would be divisible by $5$.",
            r"**For extraction, check the multiplier.** A valid signature $s$ satisfies $s^e\equiv yr^e\pmod N$. If $r$ and $N$ are coprime, the solver can divide $s$ by $r$ modulo $N$. Raising that result to the power $e$ gives $y$.",
            r"With two large prime factors the exceptions are rare. For a prime factor $P$, just one in every $P$ consecutive remainders is a multiple of $P$. The next probability calculation tracks the hidden row choices separately from these exceptions."]),

    dict(section="A tighter proof", title="Which requests cost us?", pages="86–89",
         teach=r"Each row independently hides the challenge with probability $p$. The solver needs a challenge row for the forgery and ordinary rows for all signed messages.",
         q=r"How likely is that pattern for three distinct signed messages and one fresh forgery?",
         choices=[
             (r"$p(1-p)^3$", None),
             (r"$(1-p)p^3$", r"This puts the challenge on each signed message, where the solver needs to know a root."),
             (r"$p^4$", r"This would put the challenge on all four messages, leaving the signing requests unanswered.")
         ],
         a=[r"Imagine a winning run. Because the hashes hide the labels, the forger’s choices reveal no information about them. The forged message needs a challenge label, with chance $p$. Each signed message needs an ordinary label, with chance $1-p$. Independent choices let us multiply.",
            r"With $q_S$ distinct signed messages, the pattern has chance $p(1-p)^{q_S}$. Choosing $p=1/(q_S+1)$ balances the two demands. For three signatures we get",
            r"$$(1/4)(3/4)^3=27/256.$$",
            r"That’s about one in ten, even with a million hashes. Every other row may have either label, so the loss now depends on signing requests."]),

    dict(section="Concrete security", title="Why key size matters", pages="91–101",
         q=r"The RSA assumption describes growing key sizes. To choose a particular size, why does the lecture estimate the cost of factoring modulus $N$ into its two primes $P$ and $Q$?",
         a=[r"Knowing the factors would let us repeat key generation. We could compute the totient $\varphi(N)=(P-1)(Q-1)$ and find the inverse of the public exponent $e$ modulo that totient. That inverse is a valid secret exponent $d$.",
            r"This tells us that solving RSA costs **at most** the work of factoring plus a little arithmetic. It leaves open whether some other method could cost much less.",
            r"To estimate a safe size, the lecture makes an **extra assumption**. It treats the estimated work of a factoring algorithm called the **General Number Field Sieve** (GNFS) as a lower bound on work per RSA success. We need a way to compare that with a solver that sometimes fails."]),

    dict(section="Concrete security", title="Time per success", pages="102–106",
         teach=r"Each independent attempt on a fixed challenge costs $100$ operations and succeeds with probability $1/4$. We check each answer and stop at the first success.",
         q=r"How much work do we expect on average?",
         choices=[
             (r"$25$ operations.", r"Even one attempt already costs $100$ operations."),
             (r"$100$ operations.", r"That pays for just one try. Three times in four we must try again."),
             (r"$400$ operations.", None)
         ],
         a=[r"Let $W$ be the average total work. The first attempt always costs $100$. With probability $3/4$ it fails and we are back where we started, with another $W$ operations to expect.",
            r"$$W=100+(3/4)W.$$",
            r"Subtract three quarters of $W$ from both sides. That leaves $W/4=100$, so $W=400$. On average we pay for four attempts.",
            r"In general, divide the cost $t$ of one try by its fixed success chance $\epsilon$ (epsilon), assumed positive. The average work is $t/\epsilon$. This repeat-until-correct procedure is a **Las Vegas algorithm**. It checks every answer but has no fixed deadline."]),

    dict(section="Concrete security", title="The price of a loose bound", pages="106–110",
         q=r"A forger takes $2^{40}$ steps, succeeds with probability $1/4$ and uses at most $2^{10}$ hash requests, including any the helper adds. Ignoring the cost of simulating replies, what upper bound on RSA work per success follows from guessing one hash?",
         choices=[
             (r"At most $2^{42}$ steps.", r"This accounts for the forger’s success rate but omits the cost of the guess."),
             (r"At most $2^{52}$ steps.", None),
             (r"At most $2^{50}$ steps.", r"This includes the guess but treats the forger as always successful.")
         ],
         a=[r"One run must both produce a forgery and guess the right row. Since $4=2^2$, the solver’s chance is at least $(1/4)/2^{10}=1/2^{12}$. Dividing by this lower bound gives an upper estimate of work per success.",
            r"$$2^{40}\cdot2^{12}=2^{52}.$$",
            r"Dividing by one part in $2^{12}$ multiplies the cost by $2^{12}$. Multiplying powers of two adds their exponents.",
            r"Here the lecture compares algorithms by dividing time by success probability. If success is averaged over random keys, that ratio alone cannot tell us the expected waiting time for a particular fixed key."]),

    dict(section="Concrete security", title="Which way does the inequality go?", pages="106–115",
         q=r"Suppose the reduction would turn a successful forger into an RSA solver costing at most $2^{52}$ steps per success in the lecture’s estimate. Under its factoring-cost assumption, which benchmark would rule out that forger?",
         choices=[
             (r"A factoring estimate of $2^{60}$ steps.", None),
             (r"A factoring estimate of $2^{48}$ steps.", r"The solver might cost the full $2^{52}$. This bound gives no guarantee it would beat $2^{48}$."),
             (r"Any estimate above the cost of one forgery attempt.", r"The solver may need repeated attempts because it also has to guess a hash position.")
         ],
         a=[r"A solver costing at most $2^{52}$ would beat the assumed $2^{60}$ benchmark. That contradicts the assumption, so the hypothetical forger cannot meet its stated budget under that model.",
            r"Let $t_A$ count steps per forgery attempt, $\epsilon_A$ be its success probability and $q_H$ bound the hash requests, including those added by the helper. Ignoring simulation costs, choose the modulus length $n$ in bits so the estimated factoring cost $t_{\mathrm{GNFS}}(n)$ satisfies",
            r"$$t_{\mathrm{GNFS}}(n)>\frac{q_Ht_A}{\epsilon_A}.$$",
            r"If the estimate falls short, this proof is inconclusive. A proof with no success loss would remove $q_H$ and could justify a smaller modulus."]),

    dict(section="Concrete security", title="Explain the proof aloud", pages="38–46, 63–83, 110–114", oral=True,
         hint=r"Suppose the solver filled every row with a root it knew. How would a valid forgery relate to the target it was asked to solve?",
         q=r"An examiner interrupts your RSA-FDH proof. “If the solver can choose a signature and set the message’s hash to match it, why not do that for every message and avoid guessing?” How would you answer?",
         a=[r"If the solver chose every root itself, it could answer every signing request. But a forgery would then usually give back a root it already knew. That root would generally belong to a different target from the one the challenger supplied.",
            r"In the basic proof, the solver guesses which message will be forged and sets its hash to the target. If the guess is right on a winning run, freshness rules out a signing request for that message. Verification tells us the forgery supplies the missing root.",
            r"If asked how to improve the odds, explain that the tighter proof hides the target in several rows. It still needs to know a root on every row used for signing. Lecture 6 asks what changes if Alice adds fresh randomness each time she signs."]),
]
