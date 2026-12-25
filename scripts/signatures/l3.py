"""Lecture 3. References use PDF pages, including progressive reveals.
The oral drills adapt FS25 reports on the choice of OTS, correctness,
prime-exponent RSA and drawing the reduction. Small examples are original.
"""
REASONING_AUDIT = {
    "1–8": "Verification must depend on the message. Distinguish the length of the power cycle from the modulus used to multiply group elements.",
    "9–19": "Prime order makes each nonzero exponent invertible. For a fixed request the relation between the target exponent and signature is one-to-one, preserving their joint probabilities.",
    "20–25": "Count units by excluding multiples of each prime and restoring the overlap. Euler’s theorem explains why the secret and public exponents undo one another on units.",
    "26–32": "The base and target are units. Both public exponentiation and multiplication by a unit are reversible, so the simulated target has the required distribution.",
    "33–40": "A nonzero message difference smaller in magnitude than the prime exponent is coprime to it. The comparison of success probabilities conditions on whether the challenge is a unit. Unforgeability and key recovery are distinct claims.",
}

cards = [
    dict(section=r"One signature", title=r"A dangerous signature", pages=r"4–5, 11–12",
         teach=r"Alice publishes the hash of a random secret string. To sign “Pay 5”, she sends the string itself. Bob hashes it and compares the result with the published hash.",
         q=r"What has Bob actually checked?",
         choices=[
             (r"Alice approved this particular message.", r"The verification rule never uses the message."),
             (r"The string has the published hash.", None),
             (r"Only Alice can know the secret string.", r"Bob received the string as part of the signature.")],
         a=[
             r"Bob has checked that the string gives the published hash. His calculation never uses “Pay 5”. It would give exactly the same result for “Pay 50”.",
             r"Suppose the function is one-way. Before seeing any signature, an efficient observer has only a negligible chance of supplying a matching string. That is true whether the challenger assigns the message (UUF-NMA) or the observer chooses it (EUF-NMA).",
             r"Once Alice signs, the observer knows a matching string. The check still ignores the message. A scheme can therefore meet both no-message guarantees and fail as soon as the game allows one signing request."]),

    dict(section=r"One signature", title=r"When is the request made?", pages=r"4–5, 23–29",
         teach=r"In the one-time game EUF-1-naCMA, Eve chooses one message before she sees Alice’s public key. She then receives that key and a signature on her message. To win, she needs a valid signature on a different message.",
         q=r"Which change makes this game adaptive?",
         choices=[
             (r"Pick the message after seeing the key.", None),
             (r"Allow two signing requests.", r"Two requests exceed the one-time limit. Adaptivity changes when the request can be chosen."),
             (r"Allow a forgery on the same message.", r"Both tests require a new message.")],
         a=[
             r"In EUF-1-CMA, Eve sees the key before choosing her request. For example, she could ask Alice to sign a message that depends on a value in the public key. She still gets only one signature.",
             r"The order also matters for the proof. In the non-adaptive game, the program playing Alice’s role knows the request while preparing the public key. In the adaptive game it must send the key before it knows the request."]),

    dict(section=r"One signature", title=r"Why change schemes?", pages=r"2–9, 65",
         setup=r"In a Lamport key each position has two secret strings. The bit at that position selects one to reveal.",
         q=r"If Alice signs a 256-bit digest of a file, how many strings does her signature contain?",
         choices=[
             (r"One string for the file", r"The digest still has 256 positions. Each one needs a signature component."),
             (r"512 strings", r"Alice stores two strings for each position but reveals only one of them."),
             (r"256 strings", None)],
         a=[
             r"Alice stores $2\cdot256=512$ strings and sends 256 of them. If each string has 256 bits, her signature contains $256\cdot256=65{,}536$ bits, even for a short file.",
             r"Hashing fixes the number of positions and requires collision resistance. It still leaves Alice sending one string per position.",
             r"The next two schemes each represent a signature by a single number for messages in a specified range. The first uses powers of a number. The second uses RSA. The number of bits needed to write each signature still depends on the parameters."]),

    dict(section=r"Powers and remainders", title=r"A repeating sequence", pages=r"13–18",
         teach=r"To work **modulo 11**, keep the remainder after division by 11. Start at 1 and multiply by 3 at each step. The values are $1,3,9,5,4$. For instance, $9\cdot3=27=2\cdot11+5$.",
         q=r"What comes immediately after 4?",
         choices=[
             (r"0", r"Only a multiple of 11 leaves remainder zero. The product here is 12."),
             (r"1", None),
             (r"3", r"The sequence returns to its starting value before it reaches 3 again.")],
         a=[
             r"Since $4\cdot3=12$ leaves 1, the sequence starts over. The exponent counts factors of 3. Before the first step, $3^0=1$.",
             dict(table=[[r"Exponent", r"0", r"1", r"2", r"3", r"4", r"5"], [r"Value", r"1", r"3", r"9", r"5", r"4", r"1"]]),
             r"These values form a **group** under multiplication modulo 11. Combining the factors of two powers gives another power in the cycle. Regrouping factors or multiplying by 1 leaves the product unchanged.",
             r"Every member has an inverse, a partner giving product 1. For example, $3\cdot4\equiv1\pmod{11}$. The symbol $\equiv$ means the remainders agree. The group is **cyclic** because powers of 3 reach every member."]),

    dict(section=r"Powers and remainders", title=r"Which number repeats?", pages=r"13–18",
         setup=r"The **generator** $g=3$ produces five distinct powers modulo 11 before repeating. The group’s **order**, or size, is $p=5$.",
         q=r"Which earlier power equals $g^7$ in this group?",
         choices=[
             (r"$g^2$", None),
             (r"$g^4$", r"The exponent changes by 5 when the value repeats. Going back from 7 to 4 changes it by only 3."),
             (r"$g^0$", r"The exponent 7 is not a multiple of the cycle length 5.")],
         a=[
             r"After five multiplications we are back at 1. Seven multiplications therefore give the same result as two. In symbols, $g^7=g^5g^2=1\cdot g^2=9$.",
             r"The numbers 11 and 5 have different jobs. When we multiply members of the group, we take the remainder modulo 11. When we count steps around the cycle, we can subtract 5 from the exponent without changing the result.",
             r"For a cycle of length $p$, the possible exponent remainders are 0 through $p-1$. We write this set as $\mathbb Z_p$. For example, in our group $g^4g^3=g^7=g^2$ because the seven factors include one complete cycle."]),

    dict(section=r"Powers and remainders", title=r"How to divide", pages=r"13–16, 21–22",
         teach=r"We now work with exponents modulo 5. Dividing by 2 means multiplying by its inverse $2^{-1}$. This is 3 because $2\cdot3\equiv1\pmod5$.",
         q=r"Which number $s$ solves $2s\equiv3\pmod5$?",
         choices=[
             (r"$s=3$", r"With $s=3$, the product is 6, which leaves 1. We need 3."),
             (r"$s=1$", r"Multiplying 1 by 2 gives remainder 2. We need remainder 3."),
             (r"$s=4$", None)],
         a=[
             r"Multiply both sides by 3. On the left, $6s$ has the same remainder as $s$ because 6 leaves 1. On the right, $3\cdot3=9$ leaves 4. Checking $s=4$ gives $2\cdot4=8$, which leaves 3.",
             r"The **modulus** is the number we divide by to take a remainder. A number has an inverse precisely when it shares no factor above 1 with the modulus. A prime $p$ has only 1 and itself as positive divisors and is greater than 1. Every remainder from 1 to $p-1$ therefore has an inverse. We write this set as $\mathbb Z_p^{\ast}$."]),

    dict(section=r"Powers and remainders", title=r"The unknown exponent", pages=r"17–20",
         setup=r"The powers of $g=3$ modulo 11 are $1,3,9,5,4$ starting at exponent 0. The **discrete logarithm** of 9 is the exponent $x$ in this cycle for which $g^x=9$.",
         q=r"Which exponent gives 9?",
         choices=[
             (r"$x=3$", r"The third value is 9, but we start counting exponents at zero."),
             (r"$x=2$", None),
             (r"$x=9$", r"Nine is the result of raising the generator to a power. The question asks for the exponent.")],
         a=[
             r"The exponent is 2 because $3^2=9$. The discrete logarithm problem, abbreviated DLog, asks us to go from a group element back to its exponent for the specified generator.",
             r"Computing a power is efficient even when its exponent is large. For example, squaring $g$ gives $g^2$. Squaring again gives $g^4$. Multiplying $g^4g^2g$ gives $g^7$ because the exponents add to seven. Each squaring doubles the exponent.",
             r"For any exponent, its binary digits tell us which powers of two to add. We need at most one squaring and one multiplication per digit. The forward calculation is therefore efficient even for long exponents. The assumption in the next card concerns the reverse direction."]),

    dict(section=r"Powers and remainders", title=r"What hard means", pages=r"17–20",
         teach=r"The **DLog assumption** requires every efficient program’s chance of finding the random exponent to be negligible as the security parameter $k$ grows.",
         q=r"Which observation would contradict the assumption?",
         choices=[
             (r"An efficient program wins with probability $1/k^3$ at every size.", None),
             (r"A program succeeds once in our group of five elements.", r"A result in one small group says nothing about how the probability changes with the security parameter."),
             (r"An efficient program occasionally guesses correctly.", r"Even a negligible chance can be positive. We need to know how the probability changes with size.")],
         a=[
             r"The program that succeeds with probability $1/k^3$ violates the assumption. For every $k>1$, its chance exceeds $1/k^4$, so it fails the negligible probability test.",
             r"In the experiment, $g$ generates a group of prime order $p$. The challenger draws $x$ uniformly from $\mathbb Z_p$, including zero. The program sees $1^k$, the group description, $g$ and $g^x$. It wins by returning $x$.",
             r"The chance includes the random choice of $x$ and any randomness the program uses. The assumption concerns a family of groups that changes with $k$. Our five-element example only illustrates the calculation."]),

    dict(section=r"DLog signing", title=r"Which values are public?", pages=r"21–22",
         teach=r"Let $g$ generate a group of prime order $p$. Alice chooses secret exponents $x$ and $\omega$ (omega). She computes $h=g^x$ and $c=g^\omega$.",
         q=r"Which public key contains the generator and both powers without listing a secret exponent?",
         choices=[
             (r"$g,x,c$", r"This discloses the exponent that produced the public value $h$."),
             (r"$g,h,\omega$", r"This discloses the exponent that produced the public value $c$."),
             (r"$g,h,c$", None)],
         a=[
             r"Alice draws $x$ uniformly from the nonzero remainders modulo $p$. She will need to divide by $x$ when signing. She chooses $\omega$ independently and uniformly from all remainders, including zero, because she never divides by it.",
             r"Alice keeps $(x,\omega)$ secret. She publishes $(g,h,c)$ so that Bob can check signatures using the powers alone.",
             r"For example, take $g=3$ modulo 11, $x=2$ and $\omega=4$. Then $h=3^2=9$ and $c=3^4\bmod11=4$. The value $c$ is the result Bob expects when he combines the message and signature."]),

    dict(section=r"DLog signing", title=r"Design the check", pages=r"21–22",
         teach=r"Bob accepts a message $m$ and signature $\sigma$ if $g^m h^\sigma=c$. Here $g$ generates a group of prime order $p$, and $h=g^x$ and $c=g^\omega$ use Alice’s secrets $x,\omega$. Both $m$ and $\sigma$ are remainders modulo $p$.",
         q=r"What is the exponent of $g$ on the left?",
         choices=[
             (r"$m+x\sigma$", None),
             (r"$(m+x)\sigma$", r"Only the factor $h$ is raised to the signature power. The message exponent stays unchanged."),
             (r"$m+x+\sigma$", r"Raising a power to another power multiplies the exponents.")],
         a=[
             r"Since $h=g^x$, each copy of $h$ contributes $x$ factors of $g$. There are $\sigma$ copies, so $h^\sigma$ contributes $x\sigma$ factors in total. The term $g^m$ contributes another $m$.",
             r"$$g^m h^\sigma=g^{m+x\sigma}$$",
             r"Powers of $g$ agree exactly when their exponents differ by whole cycles of length $p$. Since $c=g^\omega$, Alice needs $m+x\sigma\equiv\omega\pmod p$. Bob checks the powers without knowing the secrets."]),

    dict(section=r"DLog signing", title=r"Find the signature", pages=r"21–22",
         setup=r"Alice needs $m+x\sigma\equiv\omega\pmod p$ for message $m$ and signature $\sigma$. Her secrets are $x,\omega$, and $p$ is the prime group order.",
         q=r"How does she find $\sigma$, and why must $x$ be nonzero?",
         hint=r"First subtract the message $m$ from both sides. The remaining multiplier of $\sigma$ is $x$. Think about when it has an inverse.",
         a=[
             r"Alice knows the message and both secrets. The only unknown is the signature. Subtracting $m$ from both sides gives",
             r"$$x\sigma\equiv\omega-m\pmod p.$$",
             r"Because $p$ is prime and $x$ is nonzero, the inverse $x^{-1}$ exists. Multiplying both sides by it leaves just $\sigma$ on the left.",
             r"$$\sigma=(\omega-m)x^{-1}\bmod p$$",
             r"If $x$ were zero, $x\sigma$ would always be zero. No choice of signature could make Bob’s check pass unless $m=\omega$. This is why key generation excludes zero for $x$."]),

    dict(section=r"DLog signing", title=r"Sign a number", pages=r"21–22",
         setup=r"Use the signing rule $\sigma=(\omega-m)x^{-1}\bmod p$. Alice’s secrets are $x=2$ and $\omega=4$, the message is $m=1$ and the group order is $p=5$.",
         q=r"Which signature $\sigma$ does she send?",
         choices=[
             (r"3", r"This is the difference before dividing by the secret $x$."),
             (r"4", None),
             (r"1", r"Multiplying the difference by 2 gives 1 modulo 5. Division requires multiplying by the inverse of 2.")],
         a=[
             r"Alice works modulo 5. The difference is $\omega-m=4-1=3$. The inverse of 2 is 3 because $2\cdot3=6$ leaves 1. Multiplying gives $3\cdot3=9$, which leaves 4. Alice sends 4.",
             r"Bob uses the public values $g=3$, $h=9$ and $c=4$. He works modulo 11. To check $3^1\cdot9^4$, he squares 9 and gets 81, which leaves 4. Squaring 4 gives 16, which leaves 5. Finally $3\cdot5=15$ leaves 4, exactly the target $c$."]),

    dict(section=r"DLog signing", title=r"Prove correctness", pages=r"21–22",
         oral=True,
         q=r"How would you show an examiner that every honestly generated DLog signature passes verification?",
         a=[
             r"Take a generator $g$ of prime order $p$. Alice’s secrets $x\ne0$ and $\omega$ give the public powers $h=g^x$ and $c=g^\omega$. For message $m$ she returns the signature $\sigma=(\omega-m)x^{-1}$ modulo $p$.",
             r"Bob computes $g^m h^\sigma=g^{m+x\sigma}$. Substitute Alice’s signature in the exponent. All exponent calculations below use modulo $p$.",
             r"$$x\sigma\equiv x(\omega-m)x^{-1}$$",
             r"Since $xx^{-1}\equiv1\pmod p$, this leaves $\omega-m$. Adding $m$ gives $\omega$, so Bob obtains $g^\omega=c$ for every allowed message. That proves correctness. It says nothing about the success of someone else after seeing a signature."]),

    dict(section=r"The DLog proof", title=r"What would a forgery solve?", pages=r"23–29",
         teach=r"In the security proof, a program called the solver plays two roles. It receives a DLog challenge, a generator $g$ and a power $h=g^x$ for an unknown exponent $x$. It also plays the signer for a hypothetical one-time forger.",
         q=r"What must the reduction return to the challenger?",
         choices=[
             (r"The requested signature", r"The forger needs this signature to start. It does not answer the challenger’s question."),
             (r"The forged signature", r"The challenger asks for a discrete logarithm. A signature is the adversary’s answer to a different question."),
             (r"The hidden exponent $x$", None)],
         a=[
             r"The DLog challenger requires $x$. A valid signature alone would answer the wrong question.",
             r"The reduction must first give the forger a public key and signature with the same probabilities as in a real signing experiment. This is the simulation step.",
             r"It must then show that a successful forgery gives the solver the required exponent. This is the extraction step. If both steps are efficient and preserve success, a forger that wins too often would contradict the DLog assumption."]),

    dict(section=r"The DLog proof", title=r"Build the key last", pages=r"29–32",
         setup=r"The forger requests message $m$ first. The solver knows the generator $g$ and public power $h$ but neither secret exponent. It can still choose the public target $c$.",
         q=r"How can it guarantee a signature $\sigma$ satisfying $g^m h^\sigma=c$?",
         choices=[
             (r"Pick $\sigma$ first and set $c=g^m h^\sigma$.", None),
             (r"Pick $c$ first and take a discrete logarithm.", r"That would require solving the very sort of hard problem we need the forger for."),
             (r"Choose $c$ and $\sigma$ independently.", r"Only one target matches a given signature. Independent choices need not pass the check.")],
         a=[
             r"The solver draws $\sigma$ uniformly from the remainders modulo the group order. With $g=3$, $h=9$, $m=1$ and $\sigma=4$, it sets $c=3\cdot9^4\bmod11=4$. The check passes because the solver used the left side to define the right side.",
             r"This works because the forger chose $m$ before receiving the public key $(g,h,c)$. In the adaptive game the solver would already have sent $c$. Passing the check establishes validity. The proof also needs the right probabilities for the key and signature."]),

    dict(section=r"The DLog proof", title=r"Could the forger tell?", pages=r"29–32",
         setup=r"In a real signature, $m$ is the requested message, $x$ is a nonzero secret and $\omega$ is a uniform secret modulo the prime order $p$.",
         q=r"Why does drawing the signature $\sigma$ uniformly first give the same probabilities as signing normally?",
         a=[
             r"For fixed $m$ and $x$, every signature determines exactly one value $\omega=(m+x\sigma)\bmod p$. Each $\omega$ determines one signature too, because multiplication by the nonzero $x$ is reversible modulo $p$.",
             r"For $m=1$, $x=2$ and $p=5$, read each column as one matching pair.",
             dict(table=[[r"$\sigma$", r"0", r"1", r"2", r"3", r"4"], [r"$\omega$", r"1", r"3", r"0", r"2", r"4"]]),
             r"Alice chooses a value in the bottom row uniformly. The solver chooses a value in the top row uniformly. Each row contains every remainder once, so either procedure selects each column with probability $1/5$.",
             r"For each pair, the public target is the same because $g^m h^\sigma=g^\omega$, where $g$ is the generator and $h=g^x$. If $h=1$, the solver already knows $x=0$. Otherwise the challenge exponent is uniform over the required nonzero values."]),

    dict(section=r"The DLog proof", title=r"Cancel the hidden value", pages=r"33–38",
         setup=r"In the proof, two accepted pairs use the same public key. Write $m$ and $m^\ast$ for their different messages, $\sigma$ and $\sigma^\ast$ for their signatures and $p$ for the prime group order.",
         q=r"Why must the signatures differ modulo $p$?",
         a=[
             r"The verification rule for this scheme is $g^m h^\sigma=c$. Here $g$ generates the group, and $h$ and $c$ are the other two public key elements.",
             r"If the signatures were equal, both checks would contain the same factor $h^\sigma$. Multiplying both sides by its group inverse cancels it, leaving $g^m=g^{m^\ast}$.",
             r"The allowed messages are the integers from 0 through $p-1$. Within this single cycle each exponent gives a different power of $g$. Equal powers would therefore imply equal messages, contradicting our assumption.",
             r"This establishes why the difference of the two signatures is nonzero modulo $p$. Since $p$ is prime, that difference has an inverse. The reduction relies on this fact."]),

    dict(section=r"The DLog proof", title=r"One key used twice", pages=r"35–38",
         setup=r"Alice’s secret multiplier is $x=2$ and the group order is 5. The pairs (message, signature) are $(1,4)$ and $(3,3)$.",
         q=r"What remainder do both $1+4x$ and $3+3x$ give modulo 5?",
         choices=[
             (r"1", r"The first expression includes four copies of 2. Remember to add the message as well."),
             (r"4", None),
             (r"3", r"The second expression is 3 plus three copies of 2. Reduce the full sum modulo 5.")],
         a=[
             r"For the first pair Alice gets $1+4\cdot2=9$. For the second she gets $3+3\cdot2=9$ as well. Both leave remainder 4 after division by 5.",
             r"Both sums give the exponent of Alice’s public target, so both honest signatures pass. Correctness still holds. The one-time security theorem covers an observer who receives only one reply, so it gives no guarantee after these two replies."]),

    dict(section=r"The DLog proof", title=r"Draw the DLog reduction", pages=r"23–34",
         oral=True,
         q=r"Draw the DLog reduction. Who receives the signing request, and how does the solver’s success compare with the forger’s?",
         a=[
             r"The challenger supplies the generator $g$ and $h=g^x$ for hidden exponent $x$. The forger requests message $m$ and receives a key with target $c$ and a signature $\sigma$. Stars mark the forgery.",
             dict(flow=[(r"DLog test", r"Knows $x$"), (r"Solver", r"Needs $x$"), (r"Forger", r"Chooses $m$")], steps=[(0, 1, r"$g,h$"), (2, 1, r"$m$"), (1, 1, r"Draw $\sigma$, set $c=g^m h^\sigma$"), (1, 2, r"$(g,h,c),\sigma$"), (2, 1, r"$m^\ast,\sigma^\ast$"), (1, 1, r"$x=\frac{m-m^\ast}{\sigma^\ast-\sigma}$"), (1, 0, r"$x$")]),
             r"The solver gets the request. Subtracting the exponent equations cancels the shared target exponent. The divisor is nonzero modulo the prime order, so it has an inverse.",
             r"If $h=1$, the answer is $x=0$. Otherwise the solver wins whenever the forger wins. It runs the forger once and adds efficient work. The DLog assumption therefore implies EUF-1-naCMA security."]),

    dict(section=r"RSA arithmetic", title=r"Which divisors work?", pages=r"40–42",
         teach=r"RSA uses a modulus $N$ made by multiplying two distinct primes. Here $N=5\cdot11=55$. A **unit** is a remainder with an inverse. It shares no factor greater than 1 with $N$.",
         q=r"Which number can we divide by modulo 55?",
         choices=[
             (r"10", r"Both 10 and 55 are divisible by 5. Every multiple of 10 stays divisible by 5 after reduction modulo 55."),
             (r"22", r"Both 22 and 55 are divisible by 11, so no multiple of 22 gives remainder 1."),
             (r"2", None)],
         a=[
             r"We can divide by 2 because neither 5 nor 11 divides it. Its inverse is 28 because $2\cdot28=56$, which leaves remainder 1 modulo 55. Multiplying by 28 therefore undoes multiplication by 2.",
             r"Write $\mathbb Z_N$ for all remainders from 0 to $N-1$ and $\mathbb Z_N^{\ast}$ for the units. The **greatest common divisor** is the largest positive integer dividing both numbers. A remainder $a$ is a unit exactly when $\gcd(a,N)=1$.",
             r"In DLog we are given a power and asked for the exponent. In the RSA problem, the exponent is public. The unknown is the number raised to that power."]),

    dict(section=r"RSA arithmetic", title=r"Count the units", pages=r"40–42",
         setup=r"Euler’s **totient** $\varphi(N)$ counts the units modulo $N$. A remainder is a unit modulo 55 if neither 5 nor 11 divides it.",
         q=r"For $N=5\cdot11=55$, how many of the 55 remainders are units?",
         choices=[
             (r"$55-11-5+1=40$", None),
             (r"$55-11-5=39$", r"Zero is divisible by both primes, so both subtractions removed it."),
             (r"$55-2=53$", r"Every multiple of either prime shares a factor with 55, including 10 and 22.")],
         a=[
             r"Start with the 55 possible remainders. There are 11 multiples of 5, from 0 through 50, and five multiples of 11, namely 0, 11, 22, 33 and 44. Both lists include zero, so subtracting both counts removes zero twice. We add one back to get $55-11-5+1=40$.",
             r"For two distinct primes $P$ and $Q$, let $N=PQ$. There are $Q$ multiples of $P$ and $P$ multiples of $Q$ among the remainders. Only zero appears in both lists. The same count gives",
             r"$$\varphi(N)=PQ-Q-P+1$$",
             r"$$=(P-1)(Q-1).$$",
             r"Alice knows both primes, so she can calculate the totient when she generates her keys."]),

    dict(section=r"RSA arithmetic", title=r"Two different moduli", pages=r"40–42",
         teach=r"Alice chooses a public exponent $e$ coprime to the totient $\varphi(N)$, meaning their greatest common divisor is 1. She wants a secret exponent $d$ with $ed\equiv1\pmod{\varphi(N)}$.",
         q=r"For modulus $N=55$, totient 40 and $e=7$, which $d$ works?",
         choices=[
             (r"8", r"Seven times 8 is 56. This gives remainder 1 modulo 55, but we need remainder 1 modulo 40."),
             (r"23", None),
             (r"7", r"Seven squared leaves remainder 9 modulo 40.")],
         a=[
             r"The choice $d=23$ works because $7\cdot23=161=4\cdot40+1$. The extended Euclidean algorithm finds an inverse efficiently using repeated division with remainders.",
             dict(table=[[r"Task", r"Modulus"], [r"Relate exponents $e,d$", r"$\varphi(N)=40$"], [r"Raise a value to a power", r"$N=55$"]]),
             r"Alice publishes $N$ and $e$. She keeps $d$, the totient and the primes private. The number 40 matters because raising any unit to power 40 gives 1 modulo 55, as Euler’s theorem guarantees."]),

    dict(section=r"RSA arithmetic", title=r"Why the powers undo", pages=r"40–42",
         oral=True,
         setup=r"Let $u$ be a unit modulo $N$. The product of the public exponent $e$ and the secret exponent $d$ leaves remainder 1 modulo the totient $\varphi(N)$.",
         q=r"Why does raising $u$ to $d$ and then to $e$ give back $u$ modulo $N$?",
         a=[
             r"**Euler’s theorem** says $u^{\varphi(N)}\equiv1\pmod N$ for any unit $u$. For example, modulo 55 we have $u^{40}\equiv1$. Raising $u$ to 23 and then to 7 multiplies the exponents. Of the $23\cdot7=161$ factors of $u$, four groups of 40 each give 1. One factor of $u$ remains.",
             r"In general, $ed=1+t\varphi(N)$ for a whole number $t$. This means there is one factor $u$ left after forming $t$ groups of $\varphi(N)$ factors each. Each group gives 1 modulo $N$.",
             r"$$(u^d)^e=u^{1+t\varphi(N)}$$",
             r"$$=u\,(u^{\varphi(N)})^t\equiv u\cdot1^t=u.$$",
             r"An **RSA root** of $u$ is a number whose public power gives $u$ modulo $N$. We have shown that Alice can compute such a root by raising $u$ to her secret exponent $d$."]),

    dict(section=r"RSA arithmetic", title=r"State the RSA assumption", pages=r"40–44",
         oral=True,
         q=r"State the RSA problem and the RSA assumption. What does the challenger choose, what is public, and what counts as success?",
         a=[
             r"The challenger draws two distinct random primes $P,Q$ of sizes set by security parameter $k$. It computes $N=PQ$ and $\varphi(N)=(P-1)(Q-1)$. It draws $e$ uniformly from positive integers below $\varphi(N)$ coprime to it. Independently it draws $y$ uniformly from all remainders $\mathbb Z_N$, including zero.",
             r"The challenger publishes $1^k$ and $(N,e,y)$. A successful answer is a remainder $x$ between 0 and $N-1$ whose public power gives the target.",
             r"$$x^e\equiv y\pmod N.$$",
             r"This equation defines success in the **RSA problem**. The **RSA assumption** says that for every efficient algorithm the chance of success is negligible in $k$. The probability includes the random choices of the challenger and the algorithm."]),

    dict(section=r"RSA arithmetic", title=r"Which RSA assumption?", pages=r"43–46, 51–52",
         teach=r"To sign $n$-bit messages, Alice draws the exponent $e$ uniformly from primes satisfying $2^n<e<\varphi(N)$ and coprime to $\varphi(N)$, the totient of the RSA modulus $N$.",
         q=r"For $n=2$ and $\varphi(N)=40$, which exponent qualifies?",
         choices=[
             (r"3", r"Three is prime and coprime to 40, but the specified lower bound is $2^2=4$."),
             (r"5", r"Five divides 40. It cannot have an inverse modulo 40."),
             (r"7", None)],
         a=[
             r"Seven is prime, lies between $2^2=4$ and 40, and shares no factor above 1 with 40. The **prime-exponent RSA assumption** concerns this particular choice of exponents. A guarantee averaged over all eligible integers need not hold for this smaller set of primes.",
             r"The two-bit strings 00, 01, 10 and 11 represent 0, 1, 2 and 3. In general, $n$ bits represent 0 through $2^n-1$. The gap between distinct messages is therefore smaller than $e$. Since $e$ is prime, its only positive divisors are 1 and itself, so the gap and $e$ are coprime."]),

    dict(section=r"RSA signing", title=r"Complete the public key", pages=r"45–50, 53–54",
         teach=r"Alice publishes modulus $N$, prime exponent $e$, base $J$ and target $c$. She keeps the inverse exponent $d$ private. Bob accepts message $m$ and signature $\sigma$ when $J^m\sigma^e\equiv c\pmod N$.",
         q=r"How should Alice choose $J,c$ to ensure that $J$ and every valid $\sigma$ are invertible?",
         choices=[
             (r"Pick independent units for both.", None),
             (r"Pick any two nonzero remainders.", r"A nonzero number can still share a prime factor with the modulus and lack an inverse."),
             (r"Pick a unit $c$ and set $J=0$.", r"For a positive message the left side would then be zero, so it could never equal a unit.")],
         a=[
             r"Alice chooses $J$ and $c$ independently and uniformly from the units. This ensures that $J^m$ has an inverse, so she can divide by it when signing.",
             r"Any accepted $\sigma$ must also be a unit. If a prime divided both $\sigma$ and $N$, it would divide the product $J^m\sigma^e$. Subtracting multiples of $N$ preserves that divisibility, so the remainder could never be the unit $c$.",
             r"Page 46 of the PDF allows all remainders $\mathbb Z_N$. We use the units $\mathbb Z_N^{\ast}$ so that the divisions in the signing rule and proof are defined."]),

    dict(section=r"RSA signing", title=r"Work back from verification", pages=r"47–50",
         setup=r"Bob checks $J^m\sigma^e\equiv c\pmod N$ with public base $J$, message $m$, signature $\sigma$, exponent $e$, target $c$ and modulus $N$. The base and target are units.",
         q=r"Which value should Alice raise to her secret inverse exponent $d$?",
         choices=[
             (r"$cJ^m$", r"Bob already multiplies by this message factor. Alice needs to undo the factor before taking a root."),
             (r"$c/J^m$", None),
             (r"$J^m/c$", r"Dividing both sides of Bob’s check by the message factor puts it in the denominator.")],
         a=[
             r"Alice divides both sides by $J^m$ to obtain $\sigma^e\equiv c/J^m\pmod N$. Raising both sides to $d$ undoes the public power on the left. Her signing rule is",
             r"$$\sigma=(c/J^m)^d\bmod N.$$",
             r"Take $N=55$, $J=18$, $m=2$, $c=2$ and $d=23$. The square $18^2$ leaves 49. Dividing by 49 means multiplying by 9 because $49\cdot9=8\cdot55+1$.",
             r"The value inside the parentheses is $2\cdot9=18$. Its root is 2. To see why, use the public exponent $e=7$. Since $2^7=128$ leaves 18, raising 18 to the inverse exponent 23 must return 2."]),

    dict(section=r"RSA signing", title=r"Verify a tiny example", pages=r"47–50",
         setup=r"The public RSA key has modulus $N=55$, exponent $e=7$, base $J=18$ and target $c=2$. Bob receives message $m=2$ and signature $\sigma=2$.",
         q=r"Does $J^m\sigma^e\bmod N$ equal the target?",
         choices=[
             (r"No, the result is 49.", r"This is just the message factor $18^2$ reduced modulo 55."),
             (r"No, the result is 18.", r"This is the signature power alone. The check also includes the message factor."),
             (r"Yes, the result is 2.", None)],
         a=[
             r"Bob first computes the part that depends on the message. The square $18^2=324$ leaves remainder 49 modulo 55. He then computes the part that depends on the signature. The power $2^7=128$ leaves remainder 18.",
             r"Multiplying these remainders gives $49\cdot18=882$. Since $882=16\cdot55+2$, the result is 2. This equals the public target, so Bob accepts.",
             r"The number 2 plays three different roles in this example. The message is the input Alice wanted to sign. The signature is what she computed. The target was already part of her public key before she signed anything. These three numbers need not be equal."]),

    dict(section=r"RSA signing", title=r"Present the RSA scheme", pages=r"45–50",
         oral=True,
         q=r"Give the three algorithms of the RSA one-time scheme for $n$-bit messages. Which values does Bob need?",
         a=[
             r"Alice chooses large distinct random primes $P,Q$, forms $N=PQ$ and computes the totient $\varphi(N)=(P-1)(Q-1)$. She draws a prime $e$ uniformly among those coprime to the totient with $2^n<e<\varphi(N)$. She computes $d=e^{-1}\bmod\varphi(N)$ and keeps the primes, totient and $d$ private.",
             r"She independently selects the base $J$ and target $c$ uniformly from the units modulo $N$. Her public key is $(N,e,J,c)$. To sign, Alice interprets the message $m$ as an integer from 0 to $2^n-1$. She returns",
             r"$$\sigma=(c/J^m)^d\bmod N.$$",
             r"Bob needs the public key, the message and the signature $\sigma$. He checks that the message is in range and accepts exactly when $J^m\sigma^e\equiv c\pmod N$."]),

    dict(section=r"RSA signing", title=r"Justify the final equality", pages=r"47–50",
         oral=True,
         setup=r"With public base $J$ and target $c$ both units modulo $N$, Alice signs message $m$ as $\sigma=(c/J^m)^d\bmod N$. The public exponent $e$ and secret exponent $d$ are inverses modulo the totient.",
         q=r"Why does Bob recover $c$?",
         a=[
             r"Write $u=c/J^m$ modulo $N$. This is a unit because it has inverse $J^m/c$. Alice sends $u^d$ reduced modulo $N$. Raising that to $e$ gives $u$ back because $ed$ leaves remainder 1 modulo the totient and Euler’s theorem applies to $u$.",
             r"Bob then multiplies by the message factor. Modulo $N$ his check becomes",
             r"$$J^m\sigma^e\equiv J^m u$$",
             r"$$\equiv J^m(c/J^m)\equiv c.$$",
             r"The last equality follows because multiplying by $J^m$ undoes Alice’s division by that same value. This proves correctness for every allowed message."]),

    dict(section=r"The RSA proof", title=r"Place the challenge", pages=r"51–52, 55–61",
         setup=r"The RSA challenger supplies a unit $y$ modulo $N$ and a prime exponent $e$. The adversary requests message $m$ before seeing the key.",
         q=r"How can the reduction use $y$ as the public base $J$ and produce a valid signature $\sigma$ without the secret exponent?",
         choices=[
             (r"Set $J=y$, draw a unit $\sigma$ uniformly and use $c=J^m\sigma^e\bmod N$.", None),
             (r"Set $J=y$, draw $c$ and sign with the secret exponent.", r"The challenge supplies no secret exponent. The solver needs to avoid using it."),
             (r"Pick an unrelated $J$, draw $\sigma$ and use $c=J^m\sigma^e\bmod N$.", r"The check would pass, but the eventual root of $J$ would solve the wrong challenge.")],
         a=[
             r"The challenge asks for a root of $y$. Setting $J=y$ makes the public base the very number in that question. The other public value, $c$, is the target of Bob’s verification check.",
             r"Since the solver already knows $m$, it can choose $\sigma$ first and compute the matching $c$ using Bob’s equation. This guarantees acceptance.",
             r"Validity alone is insufficient for the proof. The forger must also see each possible public key and signature with the same probability as in honest signing."]),

    dict(section=r"The RSA proof", title=r"Why simulation is exact", pages=r"55–61",
         setup=r"For a fixed message $m$, the solver draws a uniform signature $\sigma$ from the units and sets $c=J^m\sigma^e\bmod N$. Here $J$ is the public base, a unit modulo $N$, and $e$ is the RSA exponent.",
         q=r"Why is the simulated target $c$ uniform among units?",
         hint=r"Consider whether two different signatures could give the same target if each operation can be reversed.",
         a=[
             r"Fix a base $J$ and a message $m$. Raising a unit to $e$ is reversible because raising the result to the inverse exponent $d$ restores the original unit. Multiplication by $J^m$ is also reversible because this factor has an inverse.",
             r"Combining two reversible operations gives a one-to-one correspondence. Every possible target $c$ has exactly one starting signature $\sigma$. If every starting signature is equally likely, every target is equally likely too.",
             r"This argument works for each choice of $J$. Thus the target is independent of the base, just as in real key generation. For the resulting key and message, the unique matching signature is the one Alice would have produced."]),

    dict(section=r"The RSA proof", title=r"Cancel the shared target", pages=r"62–64",
         setup=r"An honest message and signature $(m,\sigma)$ and a fresh forgery $(m^\ast,\sigma^\ast)$ both pass under base $J$, exponent $e$ and target $c$ modulo $N$. A star marks the second pair. All factors are units.",
         q=r"Which relation follows from $J^m\sigma^e\equiv c\equiv J^{m^\ast}(\sigma^\ast)^e$?",
         choices=[
             (r"$J^{m-m^\ast}\equiv(\sigma/\sigma^\ast)^e$", r"The original signature factor is on the left. Moving it to the right puts it in the denominator."),
             (r"$J^{m-m^\ast}\equiv(\sigma^\ast/\sigma)^e$", None),
             (r"$J^{m-m^\ast}\equiv(\sigma^\ast-\sigma)^e$", r"Removing multiplicative factors requires division. Subtraction does not cancel those factors.")],
         a=[
             r"Both sides equal $c$. Divide them by the same unit $J^{m^\ast}\sigma^e$. On the left this cancels the signature power, leaving a quotient of powers of $J$. On the right it cancels the message factor, leaving a quotient of signature powers.",
             r"For the same base, division subtracts exponents. Write $f=m-m^\ast$ for the ordinary integer difference. If it is negative we use the inverse of $J$. Let $S=\sigma^\ast/\sigma$ be the signature ratio modulo $N$. Then",
             r"$$J^f\equiv S^e\pmod N.$$",
             r"This equation concerns $J^f$, while the RSA challenge concerns $J$ itself. That difference is why the proof needs a condition on $f$."]),

    dict(section=r"The RSA proof", title=r"Why require a prime?", pages=r"45–46, 62–64",
         setup=r"The gap $f=m-m^\ast$ comes from two distinct messages $m,m^\ast$ between 0 and $2^n-1$, where $n$ counts message bits.",
         q=r"Why does a prime public exponent $e>2^n$ guarantee the greatest common divisor $\gcd(e,f)$ is 1?",
         a=[
             r"The smallest allowed message is 0 and the largest is $2^n-1$. Because the messages are distinct, the absolute value of their difference is at least 1 and at most $2^n-1$. Thus $0<|f|<e$, where $|f|$ means the size of the gap regardless of sign.",
             r"The only positive divisors of $e$ are 1 and $e$. The latter cannot divide a smaller nonzero gap. The greatest common divisor is therefore 1.",
             r"There are two separate requirements. A public exponent coprime to the totient lets Alice compute her secret exponent. A public exponent coprime to the gap lets the proof use Bézout’s identity, which combines two integers to give their greatest common divisor."]),

    dict(section=r"The RSA proof", title=r"Make an exponent of one", pages=r"53–54",
         teach=r"**Bézout’s identity** says that if two integers $e$ and $f$ have greatest common divisor 1, there are integers $\alpha$ and $\beta$ (alpha and beta) satisfying $\alpha e+\beta f=1$.",
         q=r"Which coefficients work when the public exponent is $e=7$ and the difference between messages is $f=2$?",
         choices=[
             (r"$\alpha=1,\ \beta=3$", r"This gives 7 plus 6, which is 13."),
             (r"$\alpha=-1,\ \beta=3$", r"This gives negative 7 plus 6, which is negative 1."),
             (r"$\alpha=1,\ \beta=-3$", None)],
         a=[
             r"Taking $\alpha=1$ and $\beta=-3$ gives $1\cdot7+(-3)\cdot2=7-6=1$. The coefficients may be negative even though the greatest common divisor is positive.",
             r"For this example, dividing 7 by 2 gives quotient 3 and remainder 1. Rearranging gives the coefficients above. The extended Euclidean algorithm repeats this division and substitution process for larger numbers.",
             r"When these coefficients occur as exponents, a negative exponent means that we use an inverse. For example, if $u$ is a unit, then $u^{-3}$ means multiplying three copies of its inverse. This is why the proof has to establish that the relevant quantities are units."]),

    dict(section=r"The RSA proof", title=r"Explain Shamir’s trick", pages=r"53–54, 64",
         oral=True,
         setup=r"In Shamir’s lemma, the public base $J$ and the ratio of signatures $S$ are units modulo $N$. The message difference $f$ and public exponent $e$ satisfy $\gcd(e,f)=1$ and $J^f\equiv S^e\pmod N$.",
         q=r"Why does the proof use Bézout’s identity?",
         hint=r"The RSA problem concerns the base itself. The exponent on that base is 1.",
         a=[
             r"The RSA challenge concerns $J$ itself, which has exponent 1. The equality supplied by verification concerns $J^f$. The proof needs a way to express 1 using the two known exponents $e$ and $f$.",
             r"Bézout’s identity supplies integers $\alpha$ and $\beta$ such that $\alpha e+\beta f=1$. The first term is a multiple of $e$. The second is a multiple of $f$, so the verification equality lets us express the corresponding power using $S^e$.",
             r"This is the role of **Shamir’s lemma**. Together the two terms give an exponent of 1 on $J$, while the corresponding expression is a power with exponent $e$. Negative coefficients are allowed because the base and ratio both have inverses."]),

    dict(section=r"Oral follow-ups", title=r"Draw the RSA reduction", pages=r"51–64",
         oral=True,
         q=r"Draw the non-adaptive one-time RSA reduction. What does each participant receive, and what must the solver return?",
         a=[
             r"The challenger supplies the modulus $N$, prime exponent $e$ and a unit $y$. The reduction uses $y$ as the base $J$. Once the adversary requests message $m$, the reduction chooses a uniform signature $\sigma$ among the units and calculates the public target $c$. Stars indicate the proposed forgery.",
             dict(flow=[(r"RSA test", r"Target $y$"), (r"Solver", r"Needs root"), (r"Forger", r"Chooses $m$")], steps=[(0, 1, r"$N,e,y$"), (2, 1, r"$m$"), (1, 1, r"Set $J=y$, draw $\sigma$"), (1, 1, r"$c=J^m\sigma^e\bmod N$"), (1, 2, r"$(N,e,J,c),\sigma$"), (2, 1, r"Fresh $m^\ast,\sigma^\ast$"), (1, 1, r"Extract root $x$"), (1, 0, r"$x$")]),
             r"Both checks give the same target. Dividing them gives $J^{m-m^\ast}\equiv(\sigma^\ast/\sigma)^e$. The gap is coprime to $e$, so Shamir’s lemma gives the required result, a root $x$ satisfying $x^e\equiv y\pmod N$."]),

    dict(section=r"Oral follow-ups", title=r"Account for success", pages=r"43–46, 51–52, 62–64",
         oral=True,
         setup=r"The RSA challenge draws $y$ uniformly from all remainders modulo $N$. The simulated signing key requires a unit.",
         q=r"Why must the proof distinguish the two cases? How does it combine their success probabilities?",
         a=[
             r"Fix $N$ and the public exponent. Some possible targets, including zero, have no inverse. We cannot use them as a base in a signing rule that divides by powers of the base.",
             r"Among targets that are units, every unit is equally likely. The simulated base therefore has the right probabilities. If the forger succeeds with probability $p$ for these parameters, the solver succeeds with probability at least $p$ in this case.",
             r"For non-units the proof uses a separate result, taken here as given. The solver can always succeed efficiently on these targets.",
             r"Let $w$ be the chance of a unit. The other case has chance $1-w$. Weighting each success rate by how often its case occurs gives a lower bound of",
             r"$$wp+(1-w)\cdot1\ge p.$$",
             r"Both cases do at least as well as $p$, so averaging over the parameters preserves the bound. The prime-exponent RSA assumption makes the solver’s success negligible. This proves EUF-1-naCMA security."]),

    dict(section=r"Oral follow-ups", title=r"Does reuse reveal the key?", pages=r"62–65",
         setup=r"Suppose someone can produce a valid signature on a new message.",
         q=r"What does that establish about their knowledge of Alice’s RSA secret exponent?",
         choices=[
             (r"They must know the secret exponent.", r"Verification checks an equation involving public values. It cannot tell which procedure produced a signature."),
             (r"A valid signature alone does not establish that they know the exponent.", None),
             (r"They must know both prime factors.", r"The verification algorithm never checks whether the person who produced the signature knows the primes.")],
         a=[
             r"The verifier decides whether a signature is valid for a particular message under the public key. It receives no record of the computation that produced that signature.",
             r"The exercise on RSA key reuse asks about producing a signature for an unrequested message. Demonstrating that someone can do this establishes the ability to sign that message. Recovering Alice’s original secret exponent would be a separate, stronger claim.",
             r"The practical rule follows from the scope of the theorem. A key intended for one signing request should be retired after that use, even if a second honest signature would pass verification."]),

    dict(section=r"Oral follow-ups", title=r"Choose a construction", pages=r"4–9, 23–38, 51–65",
         oral=True,
         q=r"Name three one-time schemes. Which proof strategy do the two arithmetic schemes share?",
         a=[
             r"Lamport reveals one secret per bit and relies on a one-way function. The DLog and RSA schemes each produce one number for an allowed message.",
             r"In both arithmetic proofs the forger chooses the message first. The solver can choose a signature and then calculate a matching public target. It must show that every key and signature pair is as likely as in honest signing. A forgery gives a second equation with the same target.",
             dict(table=[[r"Scheme", r"How the target disappears", r"What we obtain"], [r"DLog", r"Subtract exponents.", r"The hidden exponent"], [r"RSA", r"Divide checks and use Shamir’s trick.", r"A root of the public base"]]),
             r"Both proofs establish non-adaptive one-time security under their respective assumptions. Neither proof covers another signing request with the same key."]),
]
