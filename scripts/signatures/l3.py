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
         teach=r"Alice wants to sign a message so Bob can check it. Consider a proposed rule. Alice publishes the hash of a secret string and sends the string itself as her signature. Bob hashes the string and compares the result with the published hash.",
         q=r"What does Bob’s check actually establish?",
         choices=[
             (r"Alice approved this particular message.", r"The verification rule never uses the message."),
             (r"The string has the published hash.", None),
             (r"Only Alice can know the secret string.", r"Bob received the string as part of the signature.")],
         a=[
             r"A **hash function** produces a fixed-length output. Giving it the same input again always produces the same output. Bob’s calculation confirms that the string he received produces the expected output. The check would give the same answer whether the message read “Pay 5” or “Pay 50”.",
             r"In a **no-message attack** (NMA), an adversary sees only the public key. A **one-way function** is easy to evaluate, but finding an input for the output of a random secret is difficult. Assume Alice uses such a function. This holds whether the challenger assigns the message (UUF-NMA) or the adversary chooses it (EUF-NMA).",
             r"Once Alice sends a signature, the string is public. This example explains why we need a security definition that allows the adversary to see a genuine signature."]),

    dict(section=r"One signature", title=r"When is the request made?", pages=r"4–5, 23–29",
         teach=r"In the non-adaptive one-time game, Eve chooses one message before she sees Alice’s public key. She then receives that key and a signature on her message. She wins if she produces a valid signature on a different message.",
         q=r"Which change makes this game adaptive?",
         choices=[
             (r"Pick the message after seeing the key.", None),
             (r"Allow two signing requests.", r"Two requests exceed the one-time limit. Adaptivity changes when the request can be chosen."),
             (r"Allow a forgery on the same message.", r"Both tests require a new message.")],
         a=[
             r"Eve can now use the public key to decide which message she wants signed. The number of requests stays the same.",
             r"The lecture calls the original game **EUF-1-naCMA**. EUF means existential unforgeability. A single valid forgery on any new message suffices. The 1 limits Eve to one signing request. The abbreviation naCMA means non-adaptive chosen-message attack.",
             r"In the adaptive game, **EUF-1-CMA**, Eve sees the key first. Both proofs in this lecture rely on knowing the requested message before giving Eve the key, so that change matters."]),

    dict(section=r"One signature", title=r"Why change schemes?", pages=r"2–9, 65",
         q=r"A Lamport signing key has two secret strings for each position in a message. The bit at that position selects one string to reveal. If Alice signs a 256-bit digest of a file, how many strings does her signature contain?",
         choices=[
             (r"One string for the file", r"The digest still has 256 positions. Each one needs a signature component."),
             (r"512 strings", r"Alice stores two strings for each position but reveals only one of them."),
             (r"256 strings", None)],
         a=[
             r"Alice stores $2\cdot256=512$ secret strings and sends 256 of them. Hashing makes the number of strings independent of the file size. To justify signing the digest, we also need collision resistance, meaning that finding different files with the same digest is difficult.",
             r"Can a signature consist of a single number? This lecture gives two constructions, each for a specified range of messages. One relies on the discrete logarithm assumption and the other on the RSA assumption.",
             r"To understand the first construction, we need to see what happens when we repeatedly multiply by the same number and keep only the remainder."]),

    dict(section=r"Powers and remainders", title=r"A repeating sequence", pages=r"13–18",
         teach=r"To work **modulo 11**, keep the remainder after dividing by 11. Start at 1 and repeatedly multiply by 3. We get $1,3,9,5,4$ because, for instance, $27=2\cdot11+5$.",
         q=r"What comes immediately after 4?",
         choices=[
             (r"0", r"Only a multiple of 11 leaves remainder zero. The product here is 12."),
             (r"1", None),
             (r"3", r"The sequence returns to its starting value before it reaches 3 again.")],
         a=[
             r"Multiplying 4 by 3 gives 12, which leaves 1 after division by 11. We are back at the starting point. Each step contributes a factor of 3. The **exponent** counts those factors, so the initial value is $3^0=1$.",
             dict(table=[[r"Exponent", r"0", r"1", r"2", r"3", r"4", r"5"], [r"Value", r"1", r"3", r"9", r"5", r"4", r"1"]]),
             r"These five values form a **group** under multiplication modulo 11. Multiplying two members gives another member. Grouping the factors differently leaves the product unchanged. Multiplying by 1 changes nothing, and each member has an **inverse**, a partner whose product with it gives 1. For example, $3\cdot4\equiv1\pmod{11}$. The symbol $\equiv$ means the remainders agree. We call the group **cyclic** because powers of one value, 3, give every member."]),

    dict(section=r"Powers and remainders", title=r"Which number repeats?", pages=r"13–18",
         q=r"The **generator** $g=3$ produces five distinct powers modulo 11 before repeating. The group’s **order**, or size, is $p=5$. Which earlier power equals $g^7$ in this group?",
         choices=[
             (r"$g^2$", None),
             (r"$g^4$", r"The exponent changes by 5 when the value repeats. Going back from 7 to 4 changes it by only 3."),
             (r"$g^0$", r"The exponent 7 is not a multiple of the cycle length 5.")],
         a=[
             r"After five multiplications we are back at 1. Seven multiplications therefore give the same result as two. In symbols, $g^7=g^5g^2=1\cdot g^2=9$.",
             r"Why do we use both 11 and 5? The number 11 specifies how we multiply **group elements**. The number 5 tells us how many steps complete a cycle. We can subtract 5 from an **exponent** without changing the group element it produces.",
             r"For a cycle of length $p$, the possible exponent remainders are 0 through $p-1$. We write this set as $\mathbb Z_p$. Multiplying two powers combines their factors. For example, four factors and three more give $g^4g^3=g^7=g^2$ in this group."]),

    dict(section=r"Powers and remainders", title=r"How to divide", pages=r"13–16, 21–22",
         teach=r"To divide by 2 modulo 5, multiply by a number that undoes multiplication by 2. This number is the **inverse** of 2, written $2^{-1}$. Here it equals 3 since $2\cdot3\equiv1\pmod5$.",
         q=r"Which number $s$ solves $2s\equiv3\pmod5$?",
         choices=[
             (r"$s=3$", r"With $s=3$, the product is 6, which leaves 1. We need 3."),
             (r"$s=1$", r"Multiplying 1 by 2 gives remainder 2. We need remainder 3."),
             (r"$s=4$", None)],
         a=[
             r"Multiply both sides by 3. On the left, $6s$ leaves the same remainder as $s$ because 6 leaves 1. On the right, $3\cdot3=9$ leaves 4. The answer is $s=4$ because $2\cdot4=8$ leaves 3.",
             r"A number has an inverse if and only if it shares no factor above 1 with the **modulus** (here 5). A **prime** $p$ is greater than 1 and has only 1 and itself as positive divisors. Each remainder from 1 to $p-1$ therefore has an inverse. We write $\mathbb Z_p^{\ast}$ for these invertible remainders."]),

    dict(section=r"Powers and remainders", title=r"The unknown exponent", pages=r"17–20",
         q=r"The powers of the generator $g=3$ modulo 11 run through $1,3,9,5,4$ starting at exponent 0. What is the **discrete logarithm** of 9, meaning the exponent $x$ in this cycle with $g^x=9$?",
         choices=[
             (r"$x=3$", r"The third value is 9, but we start counting exponents at zero."),
             (r"$x=2$", None),
             (r"$x=9$", r"Nine is the result of raising the generator to a power. The question asks for the exponent.")],
         a=[
             r"The exponent is 2 because $3^2=9$. A **discrete logarithm** is the exponent needed to obtain a particular group element from a specified generator.",
             r"Computing a power is efficient even when its exponent is large. For example, squaring $g$ gives $g^2$. Squaring again gives $g^4$. Multiplying $g^4g^2g$ gives $g^7$ because the exponents add to seven. Each squaring doubles the exponent.",
             r"The **discrete logarithm problem** (DLog) asks the reverse question. Given the generator and the resulting group element, what was the exponent within one cycle? Our five-element example fits in a table. For suitably chosen large groups we assume that this reverse calculation is difficult."]),

    dict(section=r"Powers and remainders", title=r"What hard means", pages=r"17–20",
         teach=r"The security parameter $k$ controls group size. A probability is **negligible** if it eventually falls below $1/k^a$ for every fixed positive integer $a$.",
         q=r"Is a success probability of $1/k^3$ negligible?",
         choices=[
             (r"No, it stays above $1/k^4$ for $k>1$.", None),
             (r"Yes, it approaches zero.", r"A probability can approach zero and still exceed an inverse polynomial."),
             (r"Yes, the exponent is greater than 1.", r"The test includes every positive integer exponent, even those greater than 3.")],
         a=[
             r"For $k>1$ the number $k^4$ exceeds $k^3$, so $1/k^4$ is smaller than $1/k^3$. The proposed probability never meets the requirement for $a=4$.",
             r"An adversary running in **probabilistic polynomial time** (PPT) may use randomness. Its running time is bounded by a constant times a fixed power of the input length.",
             r"The **DLog assumption** applies to a chosen family of groups. In a group of prime order $p$, choose an exponent $x$ uniformly from $\mathbb Z_p$, so every remainder is equally likely. Give the attacker $1^k$ (a string of $k$ ones), the public group description, generator $g$ and $g^x$. For every PPT attacker, the chance of returning $x$ must be negligible, counting the draw and the attacker’s randomness."]),

    dict(section=r"DLog signing", title=r"Which values are public?", pages=r"21–22",
         teach=r"Let $g$ generate a group of prime order $p$. Alice chooses secret exponents $x$ and $\omega$ (omega). She computes $h=g^x$ and $c=g^\omega$.",
         q=r"Which public key contains the generator and both powers without listing a secret exponent?",
         choices=[
             (r"$g,x,c$", r"This discloses the exponent that produced the public value $h$."),
             (r"$g,h,\omega$", r"This discloses the exponent that produced the public value $c$."),
             (r"$g,h,c$", None)],
         a=[
             r"During key generation Alice chooses $x$ uniformly from the nonzero remainders modulo $p$. She chooses $\omega$ independently from **all** remainders, including zero. Uniform means every allowed choice is equally likely. The signing rule will explain why $x$ must be nonzero.",
             r"Alice keeps $(x,\omega)$ secret. She publishes $(g,h,c)$ so that Bob can check signatures using the powers alone.",
             r"For example, take $g=3$ modulo 11, $x=2$ and $\omega=4$. Then $h=3^2=9$ and $c=3^4\bmod11=4$. The value $c$ is the result Bob expects when he combines the message and signature."]),

    dict(section=r"DLog signing", title=r"Design the check", pages=r"21–22",
         teach=r"Bob accepts message $m$ and signature $\sigma$ (“sigma”) if $g^m h^\sigma=c$. Here $g$ generates a group of prime order $p$, $h=g^x$ and $c=g^\omega$ for secret exponents $x,\omega$. Both $m$ and $\sigma$ are remainders modulo $p$.",
         q=r"What is the exponent of $g$ on the left?",
         choices=[
             (r"$m+x\sigma$", None),
             (r"$(m+x)\sigma$", r"Only the factor $h$ is raised to the signature power. The message exponent stays unchanged."),
             (r"$m+x+\sigma$", r"Raising a power to another power multiplies the exponents.")],
         a=[
             r"Since $h=g^x$, each copy of $h$ contributes $x$ factors of $g$. There are $\sigma$ copies, so $h^\sigma$ contributes $x\sigma$ factors in total. The term $g^m$ contributes another $m$.",
             r"$$g^m h^\sigma=g^{m+x\sigma}$$",
             r"Powers of the generator agree exactly when their exponents match modulo $p$. So Alice needs to choose a signature satisfying $m+x\sigma\equiv\omega\pmod p$. Bob can check the powers without knowing the secrets."]),

    dict(section=r"DLog signing", title=r"Find the signature", pages=r"21–22",
         q=r"Alice needs $m+x\sigma\equiv\omega\pmod p$ for message $m$ and signature $\sigma$. Her secrets are $x,\omega$, and $p$ is the prime group order. How does she find $\sigma$, and why must $x$ be nonzero?",
         hint=r"Write the check using powers of the same generator. You want the exponents on the two sides to agree modulo the group order.",
         a=[
             r"Alice knows the message and both secrets. The only unknown is the signature. Subtracting $m$ from both sides gives",
             r"$$x\sigma\equiv\omega-m\pmod p.$$",
             r"Because $p$ is prime and $x$ is nonzero, the inverse $x^{-1}$ exists. Multiplying both sides by it leaves just $\sigma$ on the left.",
             r"$$\sigma=(\omega-m)x^{-1}\bmod p$$",
             r"This gives the **Sign** algorithm. If $x$ were zero, the term $x\sigma$ would always be zero. No choice of signature could make the check pass unless $m=\omega$."]),

    dict(section=r"DLog signing", title=r"Sign a number", pages=r"21–22",
         q=r"Use the signing rule $\sigma=(\omega-m)x^{-1}\bmod p$. Alice’s secrets are $x=2$ and $\omega=4$, the message is $m=1$ and the group order is $p=5$. Which signature $\sigma$ does she send?",
         choices=[
             (r"3", r"This is the difference before dividing by the secret $x$."),
             (r"4", None),
             (r"1", r"Multiplying the difference by 2 gives 1 modulo 5. Division requires multiplying by the inverse of 2.")],
         a=[
             r"Alice first computes the difference $\omega-m=4-1=3$. The inverse of 2 modulo 5 is 3 because $2\cdot3=6$ leaves remainder 1. Multiplying the difference by this inverse gives $3\cdot3=9$, which leaves 4 modulo 5. Alice sends 4.",
             r"Bob uses the generator $g=3$ and public values $h=9$ and $c=4$. The group calculation uses **modulo 11**. To check $3^1\cdot9^4$, Bob squares 9 to get 81, which leaves 4. Squaring 4 gives 16, which leaves 5. Finally $3\cdot5=15$ leaves 4, exactly the target $c$."]),

    dict(section=r"DLog signing", title=r"Prove correctness", pages=r"21–22",
         oral=True,
         q=r"How would you show an examiner that every honestly generated DLog signature passes verification?",
         a=[
             r"Take a generator $g$ of prime order $p$. Alice’s secrets $x\ne0$ and $\omega$ give the public powers $h=g^x$ and $c=g^\omega$. For message $m$ she returns the signature $\sigma=(\omega-m)x^{-1}$ modulo $p$.",
             r"Bob computes $g^m h^\sigma=g^{m+x\sigma}$. In the exponent we work modulo $p$. Since $x$ cancels its inverse,",
             r"$$m+x\sigma\equiv m+(\omega-m)=\omega.$$",
             r"Bob therefore obtains $g^\omega=c$ for every allowed message. This proves **correctness**. Security requires a separate argument about what an adversary can do after seeing one of Alice’s signatures."]),

    dict(section=r"The DLog proof", title=r"What would a forgery solve?", pages=r"23–29",
         teach=r"Suppose an adversary can forge a signature. A **reduction** is an algorithm that uses this adversary to solve another problem. In the discrete logarithm problem, the challenger gives it a generator $g$ and a power $h=g^x$ with unknown exponent $x$.",
         q=r"What must the reduction return to the challenger?",
         choices=[
             (r"The requested signature", r"The forger needs this signature to start. It does not answer the challenger’s question."),
             (r"The forged signature", r"The challenger asks for a discrete logarithm. A signature is the adversary’s answer to a different question."),
             (r"The hidden exponent $x$", None)],
         a=[
             r"The reduction must return the exponent $x$. We call the reduction the **solver** and the adversary the **forger**.",
             r"First the solver must give the forger a public key and one signature with the same probabilities as in the actual signing experiment. This is called **simulation**.",
             r"The solver must then obtain the required exponent from a successful forgery. This is called **extraction**. If both steps are efficient, a forger that succeeds often would contradict the discrete logarithm assumption."]),

    dict(section=r"The DLog proof", title=r"Build the key last", pages=r"29–32",
         q=r"The forger requests message $m$ first. The solver knows the generator $g$ and the public power $h$, but neither secret exponent. It can still choose the public target $c$. How can it efficiently guarantee a signature $\sigma$ satisfying $g^m h^\sigma=c$?",
         choices=[
             (r"Pick $\sigma$ first and set $c=g^m h^\sigma$.", None),
             (r"Pick $c$ first and take a discrete logarithm.", r"That would require solving the very sort of hard problem we need the forger for."),
             (r"Choose $c$ and $\sigma$ independently.", r"Only one target matches a given signature. Independent choices need not pass the check.")],
         a=[
             r"Choose $\sigma$ uniformly from the remainders modulo the group order. For example, if $g=3$, $h=9$, $m=1$ and the draw gives $\sigma=4$, publish $c=3\cdot9^4\bmod11=4$ in our small group. The verification equation holds by construction. The reduction chose the signature and then calculated the public value that makes the equation true.",
             r"This order is possible because the adversary chooses $m$ before receiving the public key $(g,h,c)$. In the adaptive game the reduction would already have sent $c$ when it learned the message. We must still show that the simulated key and signature have the right probabilities."]),

    dict(section=r"The DLog proof", title=r"Could the forger tell?", pages=r"29–32",
         q=r"In a real signature, $m$ is the requested message, $x$ is a nonzero secret and $\omega$ is a uniform secret modulo the prime order $p$. Why does choosing a uniform signature $\sigma$ first give the same result as signing normally?",
         a=[
             r"For fixed $m$ and $x$, each signature determines one value $\omega=(m+x\sigma)\bmod p$. Each value of $\omega$ also determines one signature because multiplication by the nonzero $x$ is reversible modulo $p$. Choosing either row uniformly therefore gives every matching pair the same probability.",
             r"For $m=1$, $x=2$ and $p=5$, the correspondence looks like this.",
             dict(table=[[r"$\sigma$", r"0", r"1", r"2", r"3", r"4"], [r"$\omega$", r"1", r"3", r"0", r"2", r"4"]]),
             r"Each row contains every remainder exactly once.",
             r"The two procedures also produce the same public target for each matching pair. For generator $g$ and public power $h=g^x$, the solver’s $c=g^m h^\sigma$ equals $g^\omega$. If the DLog challenge has $h=1$, the solver already knows $x=0$ and can answer directly. Otherwise the challenge exponent has exactly the required nonzero distribution."]),

    dict(section=r"The DLog proof", title=r"Cancel the hidden value", pages=r"33–38",
         q=r"In the proof, two accepted pairs use the same public key. Write $m$ and $m^\ast$ for their different messages, $\sigma$ and $\sigma^\ast$ for their signatures and $p$ for the prime group order. Why must the signatures differ modulo $p$?",
         a=[
             r"The verification rule for this scheme is $g^m h^\sigma=c$. Here $g$ generates the group, and $h$ and $c$ are the other two public key elements.",
             r"Suppose the signatures were equal. The factor involving $h$ would then be the same in both checks. Cancelling that common factor would give $g^m=g^{m^\ast}$.",
             r"The allowed messages are the integers from 0 through $p-1$. Within this single cycle each exponent gives a different power of $g$. Equal powers would therefore imply equal messages, contradicting our assumption.",
             r"This establishes why the difference of the two signatures is nonzero modulo $p$. Since $p$ is prime, that difference has an inverse. The reduction relies on this fact."]),

    dict(section=r"The DLog proof", title=r"One key used twice", pages=r"35–38",
         q=r"Alice’s secret multiplier is $x=2$ and the group order is 5. The pairs (message, signature) are $(1,4)$ and $(3,3)$. What remainder do both $1+4x$ and $3+3x$ give modulo 5?",
         choices=[
             (r"1", r"The first expression includes four copies of 2. Remember to add the message as well."),
             (r"4", None),
             (r"3", r"The second expression is 3 plus three copies of 2. Reduce the full sum modulo 5.")],
         a=[
             r"For the first pair Alice gets $1+4\cdot2=9$. For the second she gets $3+3\cdot2=9$ as well. Both leave remainder 4 after division by 5.",
             r"This is the exponent Alice chose for the public target. Both signatures therefore pass the same verification rule. But the one-time guarantee only covers an adversary who sees one signature. Reusing the key violates that condition even if both signatures verify correctly."]),

    dict(section=r"The DLog proof", title=r"Draw the DLog reduction", pages=r"23–34",
         oral=True,
         q=r"Draw the DLog challenger, solver and one-time forger. Where does the signing request go, and how often does the solver succeed compared with the forger?",
         a=[
             r"The challenger supplies a generator $g$ and $h=g^x$ for hidden exponent $x$. The forger chooses message $m$ before the solver returns a public key and signature $\sigma$. The target is $c$ and stars mark the forged message and signature.",
             dict(flow=[(r"Test", r"Knows $x$"), (r"Solver", r"Needs $x$"), (r"Forger", r"Chooses $m$")], steps=[(0, 1, r"$g,h$"), (2, 1, r"$m$"), (1, 1, r"Draw $\sigma$, set $c=g^m h^\sigma$"), (1, 2, r"$(g,h,c),\sigma$"), (2, 1, r"$m^\ast,\sigma^\ast$"), (1, 1, r"$x=\frac{m-m^\ast}{\sigma^\ast-\sigma}$"), (1, 0, r"$x$")]),
             r"The two checks have the same target. Subtracting their exponent equations cancels the target exponent. Division in the diagram means multiplying by the inverse modulo the prime group order. If $h=1$, return $x=0$ directly. With $\epsilon_B$ and $\epsilon_A$ denoting solver and forger success probabilities, this gives $\epsilon_B\ge\epsilon_A$. One run plus efficient arithmetic suffices. Under the DLog assumption the forger’s success must therefore be negligible. This gives EUF-1-naCMA security."]),

    dict(section=r"RSA arithmetic", title=r"Which divisors work?", pages=r"40–42",
         teach=r"RSA uses a **modulus** $N$, the product of two distinct primes. Our small example uses $N=5\cdot11=55$. A number has an inverse modulo $N$ exactly when the two numbers share no factor greater than 1. Such a number is called a **unit**.",
         q=r"Which number can we divide by modulo 55?",
         choices=[
             (r"10", r"Both 10 and 55 are divisible by 5. Every multiple of 10 stays divisible by 5 after reduction modulo 55."),
             (r"22", r"Both 22 and 55 are divisible by 11, so no multiple of 22 gives remainder 1."),
             (r"2", None)],
         a=[
             r"We can divide by 2 because neither 5 nor 11 divides it. Its inverse is 28 because $2\cdot28=56$, which leaves remainder 1 modulo 55. Multiplying by 28 therefore undoes multiplication by 2.",
             r"We write $\mathbb Z_N$ for all remainders from 0 to $N-1$. The units form a smaller set, written $\mathbb Z_N^{\ast}$. A number $a$ belongs to this set if its **greatest common divisor** with $N$ is 1. We write this condition as $\gcd(a,N)=1$.",
             r"In the discrete logarithm problem, the unknown is an exponent. In the RSA problem, the exponent is public and the unknown is the number raised to that power. Counting the units helps explain how the signer can reverse this operation."]),

    dict(section=r"RSA arithmetic", title=r"Count the units", pages=r"40–42",
         q=r"A **unit** is a remainder with an inverse. Euler’s **totient** $\varphi(N)$ counts the units modulo $N$. For $N=5\cdot11=55$, how many remainders from 0 to 54 are divisible by neither 5 nor 11?",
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
         teach=r"Alice chooses a public exponent $e$ coprime to the totient $\varphi(N)$, so their greatest common divisor is 1. Her secret inverse exponent $d$ satisfies $ed\equiv1\pmod{\varphi(N)}$.",
         q=r"For modulus $N=55$, totient 40 and $e=7$, which $d$ works?",
         choices=[
             (r"8", r"Seven times 8 is 56. This gives remainder 1 modulo 55, but we need remainder 1 modulo 40."),
             (r"23", None),
             (r"7", r"Seven squared leaves remainder 9 modulo 40.")],
         a=[
             r"Alice needs a multiple of 7 that leaves remainder 1 when divided by 40. The choice 23 works because $7\cdot23=161=4\cdot40+1$. For large numbers we use the **extended Euclidean algorithm**, a method based on repeated division with remainders, to find such an inverse efficiently.",
             dict(table=[[r"Task", r"Modulus"], [r"Relate exponents $e,d$", r"$\varphi(N)=40$"], [r"Raise a value to a power", r"$N=55$"]]),
             r"Bob sees $N$ and $e$. Alice keeps $d$, the totient and the two primes private. Why does the totient appear in the first calculation? Euler’s theorem tells us that raising any unit to the power 40 gives 1 modulo 55."]),

    dict(section=r"RSA arithmetic", title=r"Why the powers undo", pages=r"40–42",
         oral=True,
         q=r"For a unit $u$ modulo the RSA modulus $N$, why does raising $u$ to the secret exponent $d$ and then the public exponent $e$ return $u$? Recall that $ed$ leaves remainder 1 modulo the totient $\varphi(N)$.",
         a=[
             r"**Euler’s theorem** says $u^{\varphi(N)}\equiv1\pmod N$ for any unit $u$. For example, modulo 55 we have $u^{40}\equiv1$. Raising $u$ to 23 and then to 7 multiplies the exponents. Of the $23\cdot7=161$ factors of $u$, four groups of 40 each give 1. One factor of $u$ remains.",
             r"In general, $ed=1+t\varphi(N)$ for some whole number $t$. Writing out the group of $\varphi(N)$ factors separately lets us use Euler’s theorem.",
             r"$$(u^d)^e=u^{1+t\varphi(N)}$$",
             r"$$=u\,(u^{\varphi(N)})^t\equiv u\cdot1^t=u.$$",
             r"An **RSA root** of $u$ is a number whose public power gives $u$ modulo $N$. We have shown that Alice can compute such a root by raising $u$ to her secret exponent $d$."]),

    dict(section=r"RSA arithmetic", title=r"State the RSA assumption", pages=r"40–44",
         oral=True,
         q=r"State the RSA problem and the RSA assumption. What does the challenger choose, what is public, and what counts as success?",
         a=[
             r"The challenger draws two distinct random primes $P,Q$ of sizes set by the security parameter $k$. The challenger computes the modulus $N=PQ$ and totient $\varphi(N)=(P-1)(Q-1)$. It chooses the public exponent $e$ uniformly from the positive integers below $\varphi(N)$ coprime to it. It then chooses the target $y$ uniformly from all remainders $\mathbb Z_N$.",
             r"Given $1^k$ (a string of $k$ ones) and $(N,e,y)$, find an input $x$ between 0 and $N-1$ satisfying",
             r"$$x^e\equiv y\pmod N.$$",
             r"The **RSA problem** specifies what a correct answer is. The **RSA assumption** is a claim about how often an efficient algorithm can produce one. For every randomized polynomial-time algorithm this probability must be negligible in $k$, counting the randomness of the challenger and the algorithm."]),

    dict(section=r"RSA arithmetic", title=r"Which RSA assumption?", pages=r"43–46, 51–52",
         teach=r"For $n$-bit messages this signature scheme uses a special RSA exponent $e$. Choose it uniformly among primes coprime to the totient $\varphi(N)$ of modulus $N$ with $2^n<e<\varphi(N)$.",
         q=r"For $n=2$ and $\varphi(N)=40$, which exponent qualifies?",
         choices=[
             (r"3", r"Three is prime and coprime to 40, but the specified lower bound is $2^2=4$."),
             (r"5", r"Five divides 40. It cannot have an inverse modulo 40."),
             (r"7", None)],
         a=[
             r"For two bits the lower bound is $2^2=4$. Seven lies strictly between 4 and 40, is prime and has no common factor with 40 other than 1. The **prime-exponent RSA** assumption says finding a root is still hard with this particular way of sampling the public exponent. The ordinary RSA assumption refers to a different distribution of exponents. A guarantee averaged over that distribution need not hold for this narrower choice.",
             r"Why require a large prime? The two-bit messages $00,01,10,11$ represent $0,1,2,3$. Each extra bit doubles the number of possibilities. With $n$ bits, messages run from 0 to $2^n-1$, so a nonzero difference is too small to be divisible by $e$. Since $e$ is prime, that difference will be coprime to $e$."]),

    dict(section=r"RSA signing", title=r"Complete the public key", pages=r"45–50, 53–54",
         teach=r"Alice publishes modulus $N$, exponent $e$, base $J$ and target $c$. She keeps inverse exponent $d$ secret. Bob checks message $m$ and signature $\sigma$ using $J^m\sigma^e\equiv c\pmod N$.",
         q=r"How should Alice choose $J,c$ to ensure that $J$ and every valid $\sigma$ are invertible?",
         choices=[
             (r"Pick independent units for both.", None),
             (r"Pick any two nonzero remainders.", r"A nonzero number can still share a prime factor with the modulus and lack an inverse."),
             (r"Pick a unit $c$ and set $J=0$.", r"For a positive message the left side would then be zero, so it could never equal a unit.")],
         a=[
             r"Alice chooses $J$ and $c$ independently and uniformly from the units. Since $J$ has an inverse, so does its power $J^m$. This lets Alice divide by that power when she signs. Why is every accepted signature also a unit? If $\sigma$ shared a prime factor with $N$, the product $J^m\sigma^e$ would be divisible by that prime. Taking the remainder modulo $N$ preserves this divisibility. The result could never equal the unit $c$.",
             r"PDF page 46 lists all remainders $\mathbb Z_N$. Here we restrict the choice to the units $\mathbb Z_N^{\ast}$ so that the divisions used in signing and in the security proof are defined."]),

    dict(section=r"RSA signing", title=r"Work back from verification", pages=r"47–50",
         q=r"Bob checks $J^m\sigma^e\equiv c\pmod N$ with public base $J$, message $m$, signature $\sigma$, exponent $e$, target $c$ and modulus $N$. The base and target are units. Which value should Alice raise to her secret inverse exponent $d$?",
         choices=[
             (r"$cJ^m$", r"Bob already multiplies by this message factor. Alice needs to undo the factor before taking a root."),
             (r"$c/J^m$", None),
             (r"$J^m/c$", r"Dividing both sides of Bob’s check by the message factor puts it in the denominator.")],
         a=[
             r"Alice isolates the signature term by dividing both sides of Bob’s equation by $J^m$. This gives $\sigma^e\equiv c/J^m\pmod N$. Raising both sides to $d$ undoes the public power on the left, giving Alice the signing rule",
             r"$$\sigma=(c/J^m)^d\bmod N.$$",
             r"Division means multiplying by the inverse of $J^m$ modulo $N$. For example, take $N=55$, $J=18$, $m=2$, $c=2$ and $d=23$. The square $18^2$ leaves remainder 49. Its inverse is 9 because $49\cdot9=8\cdot55+1$.",
             r"Alice needs the root of $2\cdot9=18$. Raising 18 to 23 modulo 55 gives 2. We can check this directly with the public exponent $e=7$ since $2^7=128$ leaves remainder 18."]),

    dict(section=r"RSA signing", title=r"Verify a tiny example", pages=r"47–50",
         q=r"The public RSA key has modulus $N=55$, exponent $e=7$, base $J=18$ and target $c=2$. Bob receives message $m=2$ and signature $\sigma=2$. Does $J^m\sigma^e\bmod N$ equal the target?",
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
         q=r"Describe how Alice generates keys and signs an $n$-bit message in the RSA one-time scheme. Which information does Bob need to verify the signature?",
         a=[
             r"During **key generation**, Alice chooses two distinct large random primes $P,Q$, forms the modulus $N=PQ$ and computes the totient $T=(P-1)(Q-1)$. She selects a uniformly random prime exponent $2^n<e<T$ coprime to $T$. She calculates the secret exponent $d=e^{-1}\bmod T$. She keeps the primes, totient and $d$ private.",
             r"She independently selects a base $J$ and a target $c$ uniformly from the units modulo $N$. Her public key is $(N,e,J,c)$. To **sign**, Alice reads the message $m$ as an integer from 0 to $2^n-1$. She returns",
             r"$$\sigma=(c/J^m)^d\bmod N.$$",
             r"To **verify**, Bob checks that the message is in range and accepts the signature $\sigma$ exactly when $J^m\sigma^e\equiv c\pmod N$."]),

    dict(section=r"RSA signing", title=r"Justify the final equality", pages=r"47–50",
         oral=True,
         q=r"With public base $J$ and target $c$ both units modulo $N$, Alice signs message $m$ as $\sigma=(c/J^m)^d\bmod N$. The public exponent $e$ and secret exponent $d$ are inverses modulo the totient. Why does Bob recover $c$?",
         a=[
             r"Write $u=c/J^m$ modulo $N$. Both the numerator and denominator are units, so $u$ is also a unit. Its inverse is $J^m/c$. Alice sends $u^d$ reduced modulo $N$. By Euler’s theorem and the inverse relation, raising it to $e$ gives $u$ back.",
             r"Bob then multiplies by the message factor. Modulo $N$ his check becomes",
             r"$$J^m\sigma^e\equiv J^m u$$",
             r"$$\equiv J^m(c/J^m)\equiv c.$$",
             r"The last equality follows because multiplying by $J^m$ undoes Alice’s division by that same value. This proves correctness for every allowed message."]),

    dict(section=r"The RSA proof", title=r"Place the challenge", pages=r"51–52, 55–61",
         q=r"The RSA challenger supplies a unit $y$ modulo $N$ and a prime exponent $e$. The adversary requests message $m$ before seeing the key. How can the reduction use $y$ as the public base $J$ and produce a valid signature $\sigma$ without the secret exponent?",
         choices=[
             (r"Set $J=y$, draw a unit $\sigma$ uniformly and use $c=J^m\sigma^e\bmod N$.", None),
             (r"Set $J=y$, draw $c$ and sign with the secret exponent.", r"The challenge supplies no secret exponent. The solver needs to avoid using it."),
             (r"Pick an unrelated $J$, draw $\sigma$ and use $c=J^m\sigma^e\bmod N$.", r"The check would pass, but the eventual root of $J$ would solve the wrong challenge.")],
         a=[
             r"The reduction uses the challenger’s number $y$ as the public base $J$. The proof needs a root of this particular number. The other value $c$ is the result the verifier expects from the message and signature.",
             r"The reduction already knows the requested message. It can choose the signature first and calculate $c$ using the verification equation. The resulting signature passes by construction.",
             r"To finish the simulation argument, we have to show that choosing the values in this order gives them the same probabilities as honest key generation and signing."]),

    dict(section=r"The RSA proof", title=r"Why simulation is exact", pages=r"55–61",
         q=r"For a fixed message $m$, the solver draws a uniform signature $\sigma$ from the units and sets $c=J^m\sigma^e\bmod N$. Here $J$ is the public base, a unit modulo $N$, and $e$ is the RSA exponent. Why is the simulated target $c$ uniform among units?",
         hint=r"Imagine a table with one row per possible signature. Could two different rows give the same target if each operation can be undone?",
         a=[
             r"Fix a base $J$ and a message $m$. Raising a unit to $e$ is reversible because raising the result to the inverse exponent $d$ restores the original unit. Multiplication by $J^m$ is also reversible because this factor has an inverse.",
             r"Combining two reversible operations gives a one-to-one correspondence. Every possible target $c$ has exactly one starting signature $\sigma$. If every starting signature is equally likely, every target is equally likely too.",
             r"This argument works for each choice of $J$. Thus the target is independent of the base, just as in real key generation. For the resulting key and message, the unique matching signature is the one Alice would have produced."]),

    dict(section=r"The RSA proof", title=r"Cancel the shared target", pages=r"62–64",
         q=r"An honest message and signature $(m,\sigma)$ and a fresh forgery $(m^\ast,\sigma^\ast)$ both pass under base $J$, exponent $e$ and target $c$ modulo $N$. A star marks the second pair. All factors are units. Which relation follows from $J^m\sigma^e\equiv c\equiv J^{m^\ast}(\sigma^\ast)^e$?",
         choices=[
             (r"$J^{m-m^\ast}\equiv(\sigma/\sigma^\ast)^e$", r"The original signature factor is on the left. Moving it to the right puts it in the denominator."),
             (r"$J^{m-m^\ast}\equiv(\sigma^\ast/\sigma)^e$", None),
             (r"$J^{m-m^\ast}\equiv(\sigma^\ast-\sigma)^e$", r"Removing multiplicative factors requires division. Subtraction does not cancel those factors.")],
         a=[
             r"Divide both sides by $J^{m^\ast}\sigma^e$. On the left this cancels the signature power and subtracts the exponents of $J$. On the right it cancels the message factor and leaves a quotient of powers.",
             r"Let $f=m-m^\ast$ be the ordinary integer difference. It can be negative, in which case we use the inverse of $J$ for the power. Write $S=\sigma^\ast/\sigma$ for the signature ratio modulo $N$. We get",
             r"$$J^f\equiv S^e\pmod N.$$",
             r"The distinction that matters for the proof is which number appears on the left. The equation gives a power of the base. The RSA challenge concerns the base itself. The next step uses the fact that the message difference and the public exponent are coprime."]),

    dict(section=r"The RSA proof", title=r"Why require a prime?", pages=r"45–46, 62–64",
         q=r"The gap $f=m-m^\ast$ comes from two distinct messages $m,m^\ast$ between 0 and $2^n-1$, where $n$ counts message bits. Why does a prime public exponent $e>2^n$ guarantee the greatest common divisor $\gcd(e,f)$ is 1?",
         a=[
             r"The smallest allowed message is 0 and the largest is $2^n-1$. Because the messages are distinct, the absolute value of their difference is at least 1 and at most $2^n-1$. Thus $0<|f|<e$, where $|f|$ means the size of the gap regardless of sign.",
             r"The only positive divisors of the prime $e$ are 1 and $e$. The latter cannot divide a smaller nonzero gap. Thus the greatest common divisor is 1 **as an integer**. The two coprimality conditions serve different purposes. Being coprime to the totient lets Alice compute her secret exponent. Being coprime to every possible nonzero message difference is needed in the proof."]),

    dict(section=r"The RSA proof", title=r"Make an exponent of one", pages=r"53–54",
         teach=r"**Bézout’s identity** says that if two integers $e$ and $f$ have greatest common divisor 1, there are integers $\alpha$ and $\beta$ (alpha and beta) satisfying $\alpha e+\beta f=1$.",
         q=r"Which coefficients work when the public exponent is $e=7$ and the difference between messages is $f=2$?",
         choices=[
             (r"$\alpha=1,\ \beta=3$", r"This gives 7 plus 6, which is 13."),
             (r"$\alpha=-1,\ \beta=3$", r"This gives negative 7 plus 6, which is negative 1."),
             (r"$\alpha=1,\ \beta=-3$", None)],
         a=[
             r"Taking $\alpha=1$ and $\beta=-3$ gives $1\cdot7+(-3)\cdot2=7-6=1$. The coefficients may be negative even though the greatest common divisor is positive.",
             r"The extended Euclidean algorithm finds such coefficients efficiently by repeated division with remainders. Bézout’s identity explains why the proof required the greatest common divisor to be exactly 1.",
             r"When these coefficients occur as exponents, a negative exponent means that we use an inverse. For example, if $u$ is a unit, then $u^{-3}$ means multiplying three copies of its inverse. This is why the proof has to establish that the relevant quantities are units."]),

    dict(section=r"The RSA proof", title=r"Explain Shamir’s trick", pages=r"53–54, 64",
         oral=True,
         q=r"In Shamir’s lemma, the public base $J$ and the ratio of signatures $S$ are units modulo $N$. The message difference $f$ and public exponent $e$ satisfy $\gcd(e,f)=1$ and $J^f\equiv S^e\pmod N$. Why does the proof use Bézout’s identity?",
         hint=r"When two exponents have greatest common divisor 1, which number can you make by adding integer multiples of them?",
         a=[
             r"The RSA challenge concerns $J$ itself, which has exponent 1. The equality supplied by verification concerns $J^f$. The proof needs a way to express 1 using the two known exponents $e$ and $f$.",
             r"Bézout’s identity supplies integers $\alpha$ and $\beta$ such that $\alpha e+\beta f=1$. The first term is a multiple of $e$. The second is a multiple of $f$, so the verification equality lets us express the corresponding power using $S^e$.",
             r"This is the reasoning behind **Shamir’s trick**. The resulting expression is a power with exponent $e$ modulo $N$ and equals $J$ because its exponent on $J$ is 1. Negative coefficients are legitimate because both elements have inverses."]),

    dict(section=r"Oral follow-ups", title=r"Draw the RSA reduction", pages=r"51–64",
         oral=True,
         q=r"Draw the reduction from non-adaptive one-time forgery to the prime-exponent RSA problem. Which values does each participant receive, and which result must the reduction return?",
         a=[
             r"The challenger supplies the modulus $N$, prime exponent $e$ and a unit $y$. The reduction uses $y$ as the base $J$. Once the adversary requests message $m$, the reduction chooses a uniform signature $\sigma$ among the units and calculates the public target $c$. Stars indicate the proposed forgery.",
             dict(flow=[(r"Test", r"Target $y$"), (r"Solver", r"Needs root"), (r"Forger", r"Chooses $m$")], steps=[(0, 1, r"$N,e,y$"), (2, 1, r"$m$"), (1, 1, r"Set $J=y$, draw $\sigma$"), (1, 1, r"$c=J^m\sigma^e\bmod N$"), (1, 2, r"$(N,e,J,c),\sigma$"), (2, 1, r"Fresh $m^\ast,\sigma^\ast$"), (1, 1, r"Extract root $x$"), (1, 0, r"$x$")]),
             r"Dividing the two checks yields $J^{m-m^\ast}\equiv(\sigma^\ast/\sigma)^e$. The gap is coprime to $e$, so Shamir’s trick gives $x$ with $x^e\equiv J=y$ modulo $N$."]),

    dict(section=r"Oral follow-ups", title=r"Account for success", pages=r"43–46, 51–52, 62–64",
         oral=True,
         q=r"The RSA assumption in the lecture samples a target $y$ uniformly from all remainders modulo $N$. The simulated signing key requires a unit. Why does the proof have to account for the difference between these two distributions?",
         a=[
             r"A uniform choice from all remainders includes zero and other numbers with no inverse. A uniform choice from the units excludes them. The two distributions are different, so a proof for one does not automatically apply to the other.",
             r"Fix the modulus $N$ and the public exponent. Conditional on $y$ being a unit, every unit has exactly the same probability. This is precisely the distribution required for the public base in the simulation. In that case every successful forgery gives a successful reduction.",
             r"The proof also needs the separate fact that the RSA problem can be solved efficiently on non-unit targets. Taking this fact as given, the success probability in that case is 1. The overall probability is a weighted average of the two cases. Neither case has lower success than the forger for these fixed parameters, so averaging over the parameters preserves the bound.",
             r"Under the prime-exponent RSA assumption, the reduction’s success must be negligible. This proves non-adaptive one-time security (EUF-1-naCMA)."]),

    dict(section=r"Oral follow-ups", title=r"Does reuse reveal the key?", pages=r"62–65",
         q=r"Suppose someone can produce a valid signature on a new message. What does that establish about their knowledge of Alice’s RSA secret exponent?",
         choices=[
             (r"They must know the secret exponent.", r"Verification checks an equation involving public values. It cannot tell which procedure produced a signature."),
             (r"A valid signature alone does not establish that they know the exponent.", None),
             (r"They must know both prime factors.", r"The verification algorithm never checks whether the person who produced the signature knows the primes.")],
         a=[
             r"The verifier decides whether a signature is valid for a particular message under the public key. It receives no record of the computation that produced that signature.",
             r"This distinction matters in the exercise on reusing an RSA one-time key. The security experiment asks whether an adversary can produce a valid signature on an unrequested message. Recovering the original signing key would be a stronger result than the experiment requires.",
             r"The practical rule follows from the scope of the theorem. A key intended for one signing request should be retired after that use, even if a second honest signature would pass verification."]),

    dict(section=r"Oral follow-ups", title=r"Choose a construction", pages=r"4–9, 23–38, 51–65",
         oral=True,
         q=r"Name three one-time signature schemes. If the examiner picks either arithmetic scheme, what common proof strategy can you explain before writing its equations?",
         a=[
             r"**Lamport** reveals one secret per bit and relies on a one-way function, which is easy to evaluate and hard to reverse on random inputs. The **DLog** and **RSA** schemes each produce one number for a message in their allowed range.",
             r"In both arithmetic proofs the adversary chooses the message before it sees the key. The reduction can therefore choose a signature first and calculate a matching public target. It must show that this order of calculation reproduces the joint distribution of the real key and signature. A successful forgery then gives a second equation involving the same target.",
             dict(table=[[r"Scheme", r"How the target disappears", r"What we obtain"], [r"DLog", r"Subtract exponents.", r"The hidden exponent"], [r"RSA", r"Divide checks and use Shamir’s trick.", r"A root of the public base"]]),
             r"Both proofs establish one-time non-adaptive security under their respective assumptions. The next challenge is to support many requests without ever reusing a one-time key."]),
]
