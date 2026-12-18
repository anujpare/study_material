"""Lecture 5. Pages refer to the supplied PDF including slide reveals.
The small RSA key illustrates arithmetic only. Oral questions are original.
"""
cards = [
    dict(section="RSA keys", title="A public check", pages="16–18",
         teach=r"Alice signs with her secret key. Bob checks with her public key. In this **textbook RSA** example, he cubes the signature, divides by $55$ and accepts if the remainder equals the message.",
         q=r"Does signature $4$ pass for message $9$?",
         choices=[
             (r"Yes, because $4^3$ leaves $9$.", None),
             (r"No, because $4^3$ is $64$.", r"There is one more step after cubing. Bob keeps the remainder."),
             (r"Only if $9^3$ leaves $4$.", r"Bob applies the public operation to the proposed signature, then compares the result with the message.")
         ],
         a=[r"Bob gets $4^3=64=55+9$, so the check passes. We write this as $4^3\bmod 55=9$. The number after “mod” is the **modulus**.",
            r"Anyone can check this pair. Alice faces the reverse task when she starts with $9$. How does she find a number whose cube leaves $9$? Her secret key will let her do this even when the numbers are enormous."]),

    dict(section="RSA keys", title="Counting eligible remainders", pages="16",
         teach=r"RSA multiplies distinct primes $P$ and $Q$ to get the modulus $N$. The set $\mathbb Z_N$ contains the remainders from $0$ to $N-1$. The **totient** $\varphi(N)$ counts those that share no factor greater than $1$ with $N$.",
         q=r"With $P=5$ and $Q=11$, how many of the $55$ remainders qualify?",
         choices=[
             (r"$39$", r"Subtracting both lists of multiples removes zero twice."),
             (r"$54$", r"Nonzero remainders such as $5$ and $11$ still share factors with $55$."),
             (r"$40$", None)
         ],
         a=[r"There are $11$ multiples of $5$ and $5$ multiples of $11$ among $0$ to $54$. Only zero appears in both lists. Subtract both lists and add one because we counted zero twice.",
            r"$$55-11-5+1=40.$$",
            r"The same count gives $\varphi(N)=PQ-Q-P+1$, which factors as $(P-1)(Q-1)$. Alice uses this number to choose two exponents that undo each other."]),

    dict(section="RSA keys", title="Two different moduli", pages="16–18",
         teach=r"Alice uses modulus $N=55$ and public exponent $e=3$. For her secret exponent $d$, she wants the product $ed$ to leave remainder $1$ when divided by the totient $\varphi(N)=40$. This makes $d$ the **modular inverse** of $e$ modulo $40$.",
         q=r"Which secret exponent works?",
         choices=[
             (r"$d=37$", r"Multiplying by $3$ gives $111$. It leaves $1$ modulo $55$, but exponents use the totient here."),
             (r"$d=27$", None),
             (r"$d=13$", r"The product is $39$. It leaves $39$ when divided by $40$. We need remainder $1$.")
         ],
         a=[r"Since $3\cdot27=81=2\cdot40+1$, the secret exponent is $27$. We write $ed\equiv1\pmod{\varphi(N)}$. The symbol $\equiv$ means both sides leave the same remainder.",
            r"An inverse exists exactly when $\gcd(e,\varphi(N))=1$, meaning their greatest common divisor is one. A shared factor would divide both $ed$ and any multiple of $\varphi(N)$, so their difference could never be one. When their greatest common divisor is one, we call them **coprime**. In that case the extended Euclidean algorithm finds such a difference and gives $d$."]),

    dict(section="RSA keys", title="Why the powers cancel", pages="16–18",
         q=r"Let $x$ be any remainder modulo $N=55$. Signing raises it to $27$, then checking raises the result to $3$. Why does this recover $x$, even if $x$ is divisible by $5$?",
         a=[r"A power of a power multiplies the exponents. We need to explain why $x^{81}$ and $x$ have the same remainder modulo $55$.",
            r"First work modulo $5$. If $5$ divides $x$, both remainders are zero. Otherwise **Fermat’s little theorem** says $x^4\equiv1\pmod 5$ because $5$ is prime. So $x^{81}=x(x^4)^{20}$ leaves the same remainder as $x$.",
            r"Modulo $11$, the same argument uses $x^{81}=x(x^{10})^8$. Both distinct primes divide the difference $x^{81}-x$, so their product $55$ divides it too. This works in general. With prime factors $P,Q$, the product of the exponents exceeds one by a multiple of $(P-1)(Q-1)$, so the same reasoning works modulo each prime."]),

    dict(section="RSA keys", title="Which direction is hard?", pages="16–17",
         q=r"The RSA public key gives you the modulus $N$ and exponent $e$. Someone also gives you a uniformly random remainder $y$ modulo $N$, so each remainder is equally likely. What does the **RSA problem** ask you to return?",
         choices=[
             (r"A number $x$ with $x^e\bmod N=y$.", None),
             (r"The value of $y^e\bmod N$.", r"This applies the public operation in the easy direction."),
             (r"The two secret prime factors of $N$.", r"Factoring would help you solve the problem, but a correct root alone wins.")
         ],
         a=[r"The challenge fixes the target $y$ in advance. You must find its **root**, an input $x$ that the public operation sends to $y$.",
            r"For the toy key $N=55$ and $e=3$, a target $y=13$ has root $7$ because $7^3=343=6\cdot55+13$. The RSA assumption concerns the difficulty of doing this efficiently as the key size grows."]),

    dict(section="RSA keys", title="State the RSA assumption", pages="16–17", oral=True,
         q=r"Give the RSA assumption as an experiment. How do you choose the key and target, what does the algorithm receive, and how likely may it be to win?",
         a=[r"Let the security parameter $k$ set the prime size. Draw two distinct random $k$-bit primes $P,Q$. Set $N=PQ$ and $\varphi(N)=(P-1)(Q-1)$. Sample $e$ uniformly from $1$ through $\varphi(N)$ subject to $\gcd(e,\varphi(N))=1$.",
            r"Draw an independent uniform target $y$ in $\mathbb Z_N$, the set of remainders modulo $N$. Give the algorithm $A$ the size input $1^k$ (a string of $k$ ones) and $N,e,y$. It wins if it returns a remainder $x$ with $x^e\bmod N=y$.",
            r"For every **probabilistic polynomial-time** (PPT) algorithm, meaning one allowed randomness and time bounded by a polynomial in $k$, the probability $\Pr[x^e\bmod N=y]$ over the key, target and algorithm’s randomness is **negligible**. For every fixed positive integer $c$, it eventually stays below $1/k^c$."]),

    dict(section="Textbook RSA and encoding", title="Who chose the message?", pages="18–20",
         q=r"In textbook RSA, a signature $s$ passes for message $m$ when $s^e\bmod N=m$, using public exponent $e$ and modulus $N$. Which rule produces a valid pair for every starting remainder and every RSA key without asking Alice to sign?",
         choices=[
             (r"Pick a message and use it as its own signature.", r"That works for special messages such as zero, but cubing $4$ modulo $55$ gives $9$."),
             (r"Pick a signature and compute its message.", None),
             (r"Pick a message and raise it to $e$.", r"The public exponent checks a signature. Applying it to a message generally does not give the needed root.")
         ],
         a=[r"Choose $s$ first, then set $m=s^e\bmod N$. That is exactly the equality Bob will check. For instance, with $N=55$ and $e=3$, choosing $s=4$ gives $m=9$.",
            r"This breaks **existential unforgeability under a no-message attack** (EUF-NMA). One valid pair suffices even with no signing requests. The RSA problem is different because someone else fixes the target first."]),

    dict(section="Textbook RSA and encoding", title="What squaring preserves", pages="20",
         q=r"A textbook RSA signature $4$ verifies for message $9$ by cubing modulo $55$. You square the signature to get $16$. Which message does it verify for?",
         choices=[
             (r"$18$, twice the message.", r"Squaring multiplies a number by itself. It does not generally double it."),
             (r"$9$, the original message.", r"Squaring the signature also changes the result of the public check here."),
             (r"$26$, the square of the message modulo $55$.", None)
         ],
         a=[r"Squaring before cubing gives the same result as cubing before squaring, since both give the sixth power. So $16^3=(4^3)^2$ leaves the same remainder as $9^2=81$, namely $26$.",
            r"More generally, raising a product to a power raises both factors to that power. This **multiplicative** property lets two signatures yield a signature on the product of their messages modulo the same number. How could we stop the product from being a useful new message?"]),

    dict(section="Textbook RSA and encoding", title="Adding a prefix", pages="20–24",
         q=r"Suppose Bob reads the public RSA result as a block of bits. He checks that it ends with the claimed message but ignores the bits before it, called the prefix. Why could someone still choose a signature first and then supply a message?",
         a=[r"Anyone can run Bob’s public calculation on a candidate signature. Once it gives a block of the accepted length, the final bits tell us exactly which message to claim. Every possible prefix passes his test.",
            r"For example, if the block is $101001$ and messages have three bits, Bob accepts $001$. Adding extra bits during signing helps only if the verifier checks a meaningful constraint on the block."]),

    dict(section="Textbook RSA and encoding", title="Checking a formatted block", pages="23–36",
         teach=r"**PKCS #1 v1.5** encodes messages for RSA. Each block contains a signature marker, padding to fill space, a separator, a hash identifier and the message’s hash value (digest).",
         q=r"The digest matches but the padding is wrong. What should Bob do?",
         choices=[
             (r"Reject the signature.", None),
             (r"Accept if the identifier matches.", r"The identifier names the hash function. It cannot validate padding."),
             (r"Fix the padding and accept.", r"Repairing bytes would let a different block pass.")
         ],
         a=[r"Alice raises the encoded block to her secret exponent modulo the RSA modulus. Bob applies the public operation and compares every byte with the block he builds from the message. Here the bytes are in hexadecimal.",
            dict(encoding=["00 01", "FF … FF", "00", "Hash information", "Digest"]),
            r"Multiplying two blocks need not produce a valid block. That alone proves no security theorem. The lecture discusses proofs for particular long-digest variants and failures caused by incomplete checks."]),

    dict(section="Full-domain hashing", title="The full domain", pages="38–43",
         teach=r"**RSA-FDH** uses a **full-domain hash**. Alice hashes each message directly into the full set of possible RSA inputs.",
         q=r"For modulus $N$, which inputs and outputs does the hash $H$ allow?",
         choices=[
             (r"Only $N$-bit strings to any remainder modulo $N$.", r"The modulus sets the output range. Messages may have any finite length."),
             (r"Any bit string to any remainder modulo $N$.", None),
             (r"Any bit string to nonzero remainders only.", r"The lecture includes every remainder, even zero.")
         ],
         a=[r"Write the function as",
            r"$$H:\{0,1\}^{\ast}\to\mathbb Z_N.$$",
            r"The left side means all finite strings of zeros and ones. The right side means the integers $0$ through $N-1$. With $N=55$, all $55$ results are possible. This range matters later because an RSA challenge can be any one of those results."]),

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
         a=[r"**Generate.** For size parameter $k$, sample distinct $k$-bit primes $P,Q$. Set $N=PQ$ and $\varphi(N)=(P-1)(Q-1)$. Draw the public exponent $e$ uniformly from $1$ to $\varphi(N)$ among values coprime to it. Compute $d$, its inverse modulo $\varphi(N)$. Publish $(N,e)$ and keep $(N,d)$ secret.",
            r"**Sign.** Hash the message $m$ to a remainder $H(m)$ modulo $N$. Return the signature $\sigma=H(m)^d\bmod N$.",
            r"**Verify.** Accept exactly when the signature is a remainder modulo $N$ and $\sigma^e\bmod N=H(m)$. Substituting the signing rule gives $H(m)^{de}$ modulo $N$. The RSA inverse property recovers the original hash because $de\equiv1\pmod{\varphi(N)}$."]),

    dict(section="Full-domain hashing", title="What the hash must prevent", pages="38–46",
         q=r"Two distinct messages, “blue” and “red”, have the same hash. Alice signed only “blue” using RSA-FDH. Why can Bob also accept that signature on “red”?",
         a=[r"Bob compares the public RSA result with the hash of the message he sees. Switching the message keeps the expected value unchanged here. A pair of different inputs with equal outputs is a **collision**.",
            r"Making such pairs hard to find is **collision resistance**. It addresses this particular substitution. The lecture’s proof needs another property too. It must be able to supply fresh hash answers that look uniformly random while keeping some of their RSA roots."]),

    dict(section="Full-domain hashing", title="Name the RSA schemes", pages="20–23, 38–43", oral=True,
         q=r"An examiner asks which RSA signature schemes you know. Name some and explain one difference between the ways they prepare a message.",
         a=[r"**Textbook RSA** signs a message number directly. **PKCS #1 v1.5** signs a precisely formatted block containing a hash. **RSA-FDH** hashes into the entire set of remainders and signs that result.",
            r"All three raise a number to the secret exponent modulo the RSA modulus. They differ in which number reaches that step. The lecture also names **RSA-PSS** (Probabilistic Signature Scheme) and **GHR** (Gennaro, Halevi and Rabin) as other RSA constructions."]),

    dict(section="The random oracle game", title="Ask the same question twice", pages="47–49",
         teach=r"In the **random oracle model** (ROM), everyone shares one hash table. For each new message the oracle independently draws and records a uniform random remainder.",
         q=r"Alice gets $9$ for “blue”. What does Bob get for “blue”, then “red”?",
         choices=[
             (r"Always $9$ twice.", r"The oracle remembers values by message. The entry for “blue” does not fix the entry for “red”."),
             (r"Two fresh random draws.", r"The result for “blue” was already fixed, even though Bob is a different caller."),
             (r"$9$, then a fresh draw that could be $9$.", None)
         ],
         a=[r"All callers share one table. Filling a row only when someone needs it is called **lazy sampling**.",
            dict(table=[["Caller", "Input", "Answer"],["Alice","blue",r"$9$"],["Bob","blue",r"$9$"],["Bob","red","New draw"]]),
            r"For the toy modulus $55$, the chance of another $9$ on “red” is $1/55$, since exactly one of the $55$ equally likely remainders matches. Independent draws can coincide."]),

    dict(section="The random oracle game", title="A limit of the model", pages="50–58",
         q=r"Does a proof in the random oracle model automatically establish the same guarantee when the oracle is replaced by a particular hash program?",
         choices=[
             (r"No. The proof may rely on how ideal answers are chosen.", None),
             (r"Yes, if the program always repeats an answer.", r"Even a program that always returns zero repeats its answers. New inputs also need independent uniform outputs in the model."),
             (r"Yes, if finding collisions is difficult.", r"Difficulty finding equal outputs does not guarantee independent random answers on fresh inputs.")
         ],
         a=[r"The proof may choose what a new entry contains, provided the visible answers follow exactly the random oracle rules. A fixed public hash program already determines every entry. The proof cannot freely assign one.",
            r"The lecture discusses artificial schemes that are secure in this ideal model yet fail for every efficient implementation of the hash. That shows a limit of the proof method. It gives no such attack on RSA-FDH."]),

    dict(section="The random oracle game", title="What counts as fresh?", pages="46–49, 59–60",
         teach=r"Given the public key, a forger can request hashes and signatures based on earlier replies. Winning requires a valid signature on a message never submitted for signing.",
         q=r"Both “blue” and “red” were hashed. Only “blue” was signed. What wins?",
         choices=[
             (r"Another signature on “blue”.", r"The game checks whether the message was previously submitted for signing."),
             (r"A valid signature on “red”.", None),
             (r"Only an unhashed message.", r"Knowing a public hash places no restriction on the message used for the forgery.")
         ],
         a=[r"“Red” remains fresh. Asking for a hash reveals only the number the signature must recover. A signing request would supply the signature itself.",
            r"**EUF** means existential unforgeability. Any one new signed message wins if the signature verifies. **CMA** means chosen-message attack. The forger can adapt its signing requests to earlier answers. Together these define the EUF-CMA game."]),

    dict(section="The random oracle game", title="Which query comes first?", pages="59–64", oral=True,
         q=r"In the proof, why may we assume the forger asks for a message’s hash before requesting its signature or presenting it as the forgery? Does that force all hash requests to come first?",
         a=[r"The hash is public. A helper running the forger can insert a missing hash request just before that message is signed or submitted as the forgery. It can ignore the response. The signer or verifier would consult the same table anyway, so the forger sees the same distribution of replies.",
            r"The order is local to **each message**. Hashing “blue”, signing “blue”, then hashing “red” is allowed. If there are $q_S$ signing requests, the helper adds at most $q_S+1$ hash requests, including the final one."]),

    dict(section="Simulating the signer", title="Two games at once", pages="64–75",
         teach=r"This **reduction** uses a forger to solve RSA. A challenger supplies modulus $N$, public exponent $e$ and random target $y$. The solver needs a root $x$ with $x^e\bmod N=y$. It acts as the forger’s signer and hash oracle.",
         q=r"Which public key should it give the forger?",
         choices=[
             (r"The challenger’s $(N,e)$.", None),
             (r"A new key whose secret it knows.", r"That makes signing easy, but the eventual forgery would satisfy an equation for a different RSA key."),
             (r"The whole challenge $(N,e,y)$.", r"The public key in the real signature game consists of two values. The proof needs to keep the target’s role hidden.")
         ],
         a=[r"The same public operation must appear in both games. For a message $m$ and proposed signature $\sigma$, the forger needs $\sigma^e\bmod N=H(m)$, where $H$ is the hash oracle.",
            r"If the solver arranges for the forged message to hash to $y$, the signature itself will be the missing root. First the solver must convince the forger that it can sign other messages, even though it never received the secret exponent."]),

    dict(section="Simulating the signer", title="Choose the root first", pages="75–78",
         q=r"The solver can choose a fresh hash response for message $m$. It wants to know a signature in case the forger later asks. With public exponent $e$ and modulus $N$, how should it use a random remainder $r$?",
         choices=[
             (r"Give hash $r$ and keep $r^e\bmod N$ as the signature.", r"The public operation has to send the signature to the hash. Here it goes the other way."),
             (r"Give hash $r^e\bmod N$ and keep $r$ as the signature.", None),
             (r"Give hash $r$ and keep $r$ as the signature.", r"For instance, cubing $4$ modulo $55$ gives $9$, so $4$ would fail as a signature for the hash $4$.")
         ],
         a=[r"Choose $r$ uniformly. Store the hash $H(m)=r^e\bmod N$ along with the private entry $r$. Returning $r$ later passes the public check by construction.",
            r"This is called **programming the oracle**. The solver chooses how to produce an answer for a new message. It must still give the same answer on every repeat, and the first answer must have exactly the right distribution."]),

    dict(section="Simulating the signer", title="Can the forger tell?", pages="16, 48, 78",
         q=r"If $r$ is a uniform random remainder modulo $N$ and $e$ is a valid public RSA exponent, why does $r^e\bmod N$ also look uniform? Could several inputs lead to the same output more often?",
         a=[r"RSA has an inverse. Raising the output to the secret exponent $d$ recovers the original input modulo $N$. If two inputs gave the same output, applying this inverse would have to recover both from the same number. They must be equal.",
            r"That makes the operation a **permutation**, a rearrangement of all $N$ remainders. Exactly one input gives each output. Each appears with probability $1/N$. Choosing fresh independent inputs for different messages gives independent answers too."]),

    dict(section="Simulating the signer", title="Hide the target", pages="78–82",
         teach=r"The solver knows ordinary hash roots. It secretly chooses a position uniformly among possible new rows. Only there does it return the random RSA target $y$.",
         q=r"The requests are “blue”, “blue”, “red”. Which request gets $y$ if the guess is row two?",
         choices=[
             (r"“Blue”, on the second request.", r"That would change an existing hash. The index counts new table entries."),
             (r"Neither until a signing request.", r"The hash must already be fixed before the corresponding signing request."),
             (r"“Red”, on its first request.", None)
         ],
         a=[r"“Blue” occupies the first row. Its repeat is a lookup. “Red” creates the second row, so its hash becomes $y$.",
            r"The special answer has the same uniform distribution as every ordinary answer because the challenger sampled $y$ uniformly and independently. The forger sees the hashes, while the solver privately remembers which roots it knows."]),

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
         q=r"Draw the RSA challenger, the solver and the forger. Show the hash and signature requests separately. Where does the unknown RSA root enter the drawing?",
         a=[r"The solver gets the modulus $N$, public exponent $e$ and target $y$. Here its secret guess is the second new hash. It samples an ordinary root $r$ for “blue”. The hash of “red” is $y$, whose root the solver needs.",
            dict(flow=[("RSA",r"Target $y$"),("Solver","No secret key"),("Forger","Needs a fresh pair")],
                 steps=[(0,1,r"$N,e,y$"),(1,2,r"Key $(N,e)$"),(2,1,"Hash “blue”"),(1,2,r"$r^e\bmod N$"),(2,1,"Sign “blue”"),(1,2,r"$r$"),(2,1,"Hash “red”"),(1,2,r"$y$"),(2,1,r"“red”, $\sigma^\ast$"),(1,0,r"Root $\sigma^\ast$")]),
            r"The unknown root arrives as the forgery signature $\sigma^\ast$. Its validity means $(\sigma^\ast)^e\bmod N=y$. The RSA challenger never signed anything for the solver."]),

    dict(section="Extracting the root", title="The cost of guessing", pages="64, 81–84",
         teach=r"The forger wins one run in five. There are at most ten distinct hash requests, including inserted ones. The solver guesses one of those ten positions uniformly.",
         q=r"What minimum success probability does the proof guarantee the solver?",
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
            r"Equivalently, $\epsilon_A\le q_H\epsilon_B$. An efficient forger makes only polynomially many requests. By the RSA assumption, $\epsilon_B$ eventually falls below every inverse polynomial. Multiplying it by a polynomial still leaves a negligible probability."]),

    dict(section="A tighter proof", title="More chances to extract", pages="86–89",
         q=r"A forger asks for a million hashes but only three signatures. Why might the solver want to hide its RSA challenge in more than one hash? What goes wrong if it uses the identical target everywhere?",
         a=[r"Guessing one hash position gives only a one-in-a-million chance of picking the right row on a winning run. Many challenge rows would make a forgery more useful, provided the few signing requests still fall on ordinary rows.",
            r"Returning one identical value on every challenge row would create conspicuous repetitions. The **tighter reduction** disguises the same target differently for each row so each new hash still looks independently random."]),

    dict(section="A tighter proof", title="Disguise the target", pages="89",
         teach=r"With modulus $55$ and exponent $3$, the solver picks random multiplier $2$ and hides target $13$ in the hash $13\cdot2^3\bmod55=49$. The forged signature is $14$.",
         q=r"How can the solver recover a cube root of $13$?",
         choices=[
             (r"Subtract $2$ from $14$.", r"The hash was multiplied by a cube. Subtracting from the signature does not undo multiplication."),
             (r"Divide $14$ by $2$ modulo $55$.", None),
             (r"Divide $14$ by $2^3$ modulo $55$.", r"That cube appears only after verification. The signature itself contains one factor of $2$.")
         ],
         a=[r"The signature gives $14^3\equiv13\cdot2^3\pmod{55}$. Dividing both sides by $2^3$ makes the left side $(14/2)^3$. The answer is $7$, whose cube leaves $13$.",
            r"Modular division means multiplying by an inverse. Here $2$ and $55$ share no factor, so $2$ has the inverse $28$ since $2\cdot28=56$. Indeed, $14\cdot28\bmod55=7$."]),

    dict(section="A tighter proof", title="Why the disguise works", pages="16, 89",
         q=r"For public exponent $e$ and modulus $N$, a solver hides a fixed RSA target $y$ in a hash by returning $yr^e\bmod N$ with a fresh uniform remainder $r$. When does this give a uniform hash?",
         a=[r"When $y$ shares no factor with $N$, multiplying by $y$ is reversible modulo $N$. The RSA power also rearranges all remainders. Applying both operations to the random $r$ therefore keeps the answer uniform.",
            r"To extract from a signature $s$, the solver returns $s/r$ modulo $N$. Its $e$-th power is $y$, since $s^e\equiv yr^e\pmod N$. This division requires $r$ to have an inverse.",
            r"For large primes the exceptions are rare. A nonzero remainder sharing a factor with $N$ reveals a prime factor by the greatest common divisor, which lets the solver compute the secret exponent. A zero target has root zero. A zero multiplier can be treated as a failed attempt."]),

    dict(section="A tighter proof", title="Which requests cost us?", pages="86–89",
         teach=r"Each row independently hides the challenge with probability $p$. The solver needs a challenge row for the forgery and ordinary rows for all signed messages.",
         q=r"How likely is that pattern for three distinct signed messages and one fresh forgery?",
         choices=[
             (r"$p(1-p)^3$", None),
             (r"$(1-p)p^3$", r"This puts the challenge on each signed message, where the solver needs to know a root."),
             (r"$p^4$", r"This would put the challenge on all four messages, leaving the signing requests unanswered.")
         ],
         a=[r"The forgery needs one challenge label, with chance $p$. Each signing request needs an ordinary label, with chance $1-p$. The hidden choices are independent, so their chances multiply. Other hash requests may have either label.",
            r"With $q_S$ distinct signed messages the expression becomes $p(1-p)^{q_S}$. Choosing $p=1/(q_S+1)$ balances the two demands. For three signatures the chance is $(1/4)(3/4)^3=27/256$, even with a million hashes. The lecture’s bound loses a factor growing roughly with the number of signatures."]),

    dict(section="Concrete security", title="Why key size matters", pages="91–101",
         q=r"Suppose someone can factor an RSA modulus $N$ into its two primes $P$ and $Q$. How does that give a signing key when the public exponent $e$ is known? Why does the lecture estimate factoring time?",
         a=[r"From the factors, compute the totient $\varphi(N)=(P-1)(Q-1)$. Now find the inverse of $e$ modulo this totient. That inverse is the secret signing exponent $d$.",
            r"The lecture uses a factoring algorithm called the **General Number Field Sieve** (GNFS) as a cost benchmark. It makes the extra assumption that solving RSA cannot be done faster in expected work than that estimate. Factoring solves RSA, but the reverse direction has not been established here."]),

    dict(section="Concrete security", title="Time per success", pages="102–106",
         teach=r"Each independent attempt on a fixed challenge costs $100$ operations and succeeds with probability $1/4$. We check each answer and stop at the first success.",
         q=r"How much work do we expect on average?",
         choices=[
             (r"$25$ operations.", r"Even one attempt already costs $100$ operations."),
             (r"$100$ operations.", r"That pays for just one try. Three times in four we must try again."),
             (r"$400$ operations.", None)
         ],
         a=[r"Let $W$ be the average total work. The first attempt always costs $100$. With probability $3/4$ it fails and we are back where we started. Thus $W=100+(3/4)W$, so $W/4=100$ and $W=400$.",
            r"In general, for cost $t$ and fixed success chance $\epsilon>0$ per independent attempt, the same reasoning gives $t/\epsilon$. This describes an average. No fixed number of tries guarantees success."]),

    dict(section="Concrete security", title="The price of a loose bound", pages="106–110",
         q=r"A hypothetical forger takes $2^{40}$ steps, succeeds with probability $1/4$ and makes at most $2^{10}$ hash requests. Use the lecture’s time-per-success estimate and ignore simulation overhead. What RSA work estimate follows from guessing one hash?",
         choices=[
             (r"At most $2^{42}$ steps.", r"This accounts for the forger’s success rate but omits the cost of the guess."),
             (r"At most $2^{52}$ steps.", None),
             (r"At most $2^{50}$ steps.", r"This includes the guess but treats the forger as always successful.")
         ],
         a=[r"The solver succeeds with probability at least $(1/4)/2^{10}=1/2^{12}$. Dividing the work per run by that lower bound gives the lecture’s upper estimate",
            r"$$2^{40}\cdot2^{12}=2^{52}.$$",
            r"This compares work per success. If success was averaged over random keys, the estimate alone cannot tell us how many attempts a particular fixed key would require."]),

    dict(section="Concrete security", title="Which way does the inequality go?", pages="106–115",
         q=r"Suppose the reduction would turn a successful forger into an RSA solver costing at most $2^{52}$ steps per success in the lecture’s estimate. Under its factoring-cost assumption, which benchmark would rule out that forger?",
         choices=[
             (r"A factoring estimate of $2^{60}$ steps.", None),
             (r"A factoring estimate of $2^{48}$ steps.", r"A solver costing $2^{52}$ would then be slower than factoring, so there is no contradiction."),
             (r"Any estimate above the cost of one forgery attempt.", r"The solver may need repeated attempts because it also has to guess a hash position.")
         ],
         a=[r"A solver costing at most $2^{52}$ would beat the assumed $2^{60}$ benchmark. That contradicts the assumption, so the hypothetical forger cannot meet its stated budget under that model.",
            r"If a forger costs $t_A$ steps, succeeds with probability $\epsilon_A$ and makes at most $q_H$ hash requests, the lecture chooses the modulus length $n$ in bits so that the estimated factoring cost $t_{\mathrm{GNFS}}(n)$ satisfies",
            r"$$t_{\mathrm{GNFS}}(n)>\frac{q_Ht_A}{\epsilon_A}.$$",
            r"A hypothetical reduction with no success loss removes the factor $q_H$. It can therefore justify a smaller modulus for the same goal."]),

    dict(section="Concrete security", title="Explain the proof aloud", pages="38–46, 63–83, 110–114", oral=True,
         q=r"An examiner interrupts your RSA-FDH proof. “If the solver can choose a signature and set the message’s hash to match it, why not do that for every message and avoid guessing?” How would you answer?",
         a=[r"If the solver chose every root itself, it could answer every signing request. But a forgery would then usually give back a root it already knew. It would have no reason to solve the particular RSA challenge.",
            r"The solver needs one hash to equal the challenger’s target. It guesses which new hash will belong to the forged message. A correct guess means no signing request for that message, and the final verification equation gives the missing root. The price is a loss in guaranteed success proportional to the hash-query bound."]),
]
