"""Lecture 2. PDF pages count overlays. Practice problems are original or adapted.
The paired-hash check adapts Weeks 1–2, exercise 2. The 3-bit example uses
the same position-first notation as the 5-bit example on PDF p. 91.
The proof on pp. 107–108 uses a lower bound: more than one bit can change.
"""
REASONING_AUDIT = {
    "1–10": "Hashing passes a digest to the base signer. Recomputing it links verification to the received file. Matching paired outputs implies both individual outputs match.",
    "11–20": "New and repeated digests exhaust fresh-file wins. The two reductions reproduce the key distribution. In the non-adaptive proof a privately sampled hash need only be revealed after the list is fixed.",
    "21–27": "A random input need not produce a uniform image. Inversion accepts any preimage. A prefix certificate can be checked in polynomial time.",
    "28–32": "The message bit selects a row, while its position selects a column. Alice sends a secret input. Bob compares its image with the public output in that cell.",
    "33–38": "Every possible hidden column gives the same distribution of key and signature. A fresh message differs somewhere, so the conditional probability of choosing a changed position is at least one divided by message length.",
}

cards = [
    dict(section=r"Signing a whole file", title=r"What Bob needs", pages=r"3, 8–11",
         teach=r"Bob’s phone has Alice’s public key. Her signing program accepts only messages of exactly 256 bits. Her software update contains a million bits. Bob wants to verify the whole update.",
         q=r"Which items must the check use?",
         choices=[
             (r"Alice’s public key and signature", r"Without the update, Bob cannot tell which message the signature is meant to authenticate."),
             (r"Alice’s public key, the update and the signature", None),
             (r"Alice’s secret key, the update and the signature", r"The secret key is used for signing. Bob only needs the corresponding public key.")],
         a=[
             r"Bob needs the update, Alice’s signature and her public key. Without the update, the check could tell him nothing about the particular file he received.",
             r"The difficulty is the input length. There are a million bits in the file, but the signing program has room for only 256. Signing the first 256 bits would leave the rest unchecked.",
             r"Alice can use a hash function to calculate a 256-bit value from the entire file. Bob can repeat that calculation on his copy. Both can now use the same short input format."]),

    dict(section=r"Signing a whole file", title=r"A fixed input size", pages=r"8–11",
         teach=r"A **hash function** takes a bitstring and produces a fixed number of bits called a **digest**. The same input always gives the same digest. Alice’s signing program accepts exactly 256 bits.",
         q=r"How can Alice include every part of a large file in the calculation?",
         choices=[
             (r"Keep only the first 256 bits.", r"An edit after bit 256 would leave everything Alice signs unchanged."),
             (r"Pad short files to 256 bits.", r"Adding bits leaves the problem of files longer than 256 bits unsolved."),
             (r"Hash the entire file to 256 bits.", None)],
         a=[
             r"Alice hashes the whole file and signs the result. This is called **hash-then-sign**.",
             dict(chain=[r"Hash the entire file", r"Sign the 256-bit digest", r"Return the signature"]),
             r"The original signing procedure, or **base scheme**, takes a 256-bit message. The new scheme takes the file as its message and passes the digest to the base scheme.",
             r"This extends the message space from strings of exactly 256 bits to $\{0,1\}^{\ast}$, all finite bitstrings, without changing the base scheme."]),

    dict(section=r"Signing a whole file", title=r"Whose digest?", pages=r"9–11, 21–24",
         setup=r"Alice sends an update, its digest and a signature on that digest. Suppose only the update changes in transit.",
         q=r"Why must Bob compute the digest himself?",
         a=[
             r"Bob has to check the file he actually received. If he uses the supplied digest, the signature still passes because both the digest and the signature arrived unchanged.",
             r"Write $H$ for the hash function, $m$ for Alice’s file and $u$ for the file that arrives. Alice signs $H(m)$ to obtain the signature $\sigma$. Bob computes $H(u)$ himself and checks $\sigma$ against it.",
             dict(flow=[(r"Alice", r"Secret key"), (r"Bob", r"Alice’s public key")], steps=[(0, 0, r"Signs $H(m)$"), (0, 1, r"$m$, $H(m)$ and $\sigma$"), (1, 1, r"Hashes received file $u$"), (1, 1, r"Checks $\sigma$ on $H(u)$")]),
             r"Bob can ignore the transmitted digest. Even after recomputing it, his check has a limit. Two different files can have the same digest. In that case the signature still verifies."]),

    dict(section=r"Signing a whole file", title=r"A borrowed signature", pages=r"11–16, 39–43",
         setup=r"Alice signs the digest of file A. Bob receives file B with Alice’s signature. The files are different but have the same digest.",
         q=r"What will Bob’s verification algorithm do?",
         choices=[
             (r"Bob accepts because he checks the same digest.", None),
             (r"Bob rejects because the files differ.", r"The underlying verifier sees only the digest. It never compares the two files."),
             (r"Bob accepts only if the signing key leaked.", r"The attacker can copy the signature without knowing how to create it.")],
         a=[
             r"Bob accepts the signature. His verifier receives the same public key, the same digest and the same signature in both cases. Correctness requires it to accept the signature Alice created for that digest.",
             r"Two different inputs to the same hash function that give the same digest form a **collision**. The base signature can be perfectly valid even though the file Bob received differs from the one Alice signed."]),

    dict(section=r"Collision resistance", title=r"How many digests?", pages=r"15–20",
         teach=r"Consider a tiny hash with only two output bits. Its entire list of possible digests is $00$, $01$, $10$ and $11$.",
         q=r"What can you guarantee about five distinct files?",
         choices=[
             (r"They may all have different digests.", r"That would require five distinct outputs, but there are only four."),
             (r"All five have the same digest.", r"One repeated digest suffices. Other files can have different digests."),
             (r"At least two have the same digest.", None)],
         a=[
             r"There are four possible digests. If any two of the first four files already share a digest, we have a collision. Otherwise the first four use every possible digest, so the fifth must repeat one.",
             r"Each additional output bit doubles the number of possible digests. With 256 bits there are $2^{256}$ possibilities. The same argument still guarantees a collision among more than that many files.",
             r"This argument proves that a collision exists without identifying the two files. **Collision resistance** requires that efficient programs have only a negligible chance of finding such a pair in the experiment below."]),

    dict(section=r"Collision resistance", title=r"A public choice", pages=r"12–20",
         teach=r"A **hash family** is a collection of hash functions. During setup Alice chooses one at random. A public value $t$ identifies her choice. We write $H_t(m)$ for the digest of message $m$ under that function.",
         q=r"Why might two files with the same digest under one choice of $t$ have different digests under another?",
         choices=[
             (r"Alice keeps the value of $t$ secret.", r"Bob needs to know which function to use. The parameter is public."),
             (r"Different values of $t$ can select different functions.", None),
             (r"Each verification uses new randomness.", r"Once the function and file are fixed, the digest is fixed too.")],
         a=[
             r"The parameter $t$ selects the rule for computing the digest. One rule might assign both files 01. Another might assign them 01 and 11. The same pair can therefore collide under one rule and differ under another.",
             r"With one fixed function that compresses files, a program could contain a colliding pair in its code and always return it. Drawing the function after the program has been fixed means that one stored pair need no longer work.",
             r"The parameter is public. The challenge is to find a pair for the particular function that was drawn."]),

    dict(section=r"Collision resistance", title=r"A precise challenge", pages=r"15–16",
         q=r"Who chooses the function and the files in the collision experiment? State the win condition and the security requirement.",
         a=[
             r"For security parameter $k$, the challenger runs the generation algorithm $\mathrm{Gen}_H$ on $1^k$ and obtains a random public parameter $t$. It sends $1^k$ and $t$ to the adversary.",
             r"The adversary chooses both files $u$ and $v$. It wins exactly when the files differ but their digests agree under the selected function $H_t$.",
             r"$$u\ne v\;\text{ and }\;H_t(u)=H_t(v).$$",
             r"The public evaluation algorithm $\mathrm{Eval}_H(1^k,t,u)$ computes $H_t(u)$. It always returns the same digest for a given parameter and input. Both generation and evaluation must be efficient.",
             r"A family is collision-resistant if every efficient adversary has negligible probability of winning. The probability includes the choice of function and the adversary’s random choices."]),

    dict(section=r"Collision resistance", title=r"What counts as small?", pages=r"5, 15–16",
         teach=r"An efficient program finds a collision with probability $1/k^2$ for every security parameter $k$. We know this formula holds for all sizes.",
         q=r"What does this one program tell us about the family?",
         choices=[
             (r"The family fails the test for the bound $1/k^3$.", None),
             (r"It is secure because the probability approaches zero.", r"Approaching zero is necessary. A negligible probability must also fall below every fixed inverse power."),
             (r"We must first test every other program.", r"One efficient program with non-negligible success contradicts a guarantee about every efficient program.")],
         a=[
             r"The family fails collision resistance. The claim covers every efficient program, so one counterexample settles it.",
             r"At $k=10$, this program succeeds with probability $1/100$, above the bound $1/1000$. One measurement alone would leave open what happens at larger values of $k$.",
             r"Here we know the formula for every $k$. Whenever $k>1$, we have $k^2<k^3$, so $1/k^2>1/k^3$. The program’s chance stays above that bound however large $k$ becomes."]),

    dict(section=r"Collision resistance", title=r"A pair of hashes", pages=r"15–16",
         setup=r"In Exercise 2, the digest is a pair of hash outputs. The functions are chosen independently. Knowing the first choice tells us nothing about the second.",
         q=r"If at least one hash is collision-resistant, does the pair inherit that property?",
         choices=[
             (r"Yes, because both components must match.", None),
             (r"Only if the two outputs have equal length.", r"The outputs are stored as a pair, so the verifier knows where each component ends."),
             (r"No, because a collision in either one suffices.", r"Equality of pairs requires equality in each position.")],
         a=[
             r"Yes. If two distinct files both give $(01,11)$, the first function gives 01 on both files and the second gives 11 on both. The files collide under each function.",
             r"Suppose the first family is collision-resistant. A reduction receives the first function from its challenger. It chooses the second independently and gives both to a program that looks for a collision in the pair.",
             r"The program sees the same choices as in the paired experiment. Every success also wins the first game, so success must be negligible. If only the second family is secure, exchange the roles."]),

    dict(section=r"Collision resistance", title=r"Build hash-then-sign", pages=r"21–26",
         oral=True,
         q=r"Describe key generation, signing and verification for hash-then-sign. Where does the public hash parameter go, and why do honest signatures pass?",
         a=[
             r"The construction requires every possible digest to be an allowed message for the base scheme.",
             r"Alice generates a base public key $\mathsf{pk}_0$ and secret key $\mathsf{sk}_0$. Independently she selects a hash function $H_t$ with public parameter $t$. She publishes $(\mathsf{pk}_0,t)$ and keeps $(\mathsf{sk}_0,t)$ for signing. Both sides need $t$ to use the same function.",
             r"To sign a file $m$, Alice computes the digest $d=H_t(m)$ and signs $d$ with $\mathsf{sk}_0$. She returns the resulting signature.",
             r"Bob hashes the file he receives and verifies the signature on that digest using $\mathsf{pk}_0$. If the file arrives unchanged, Bob computes exactly the digest Alice signed. Correctness of the base scheme then guarantees acceptance."]),

    dict(section=r"Two ways to forge", title=r"The winning condition", pages=r"5, 26, 39–43",
         teach=r"Eve can request signatures on files of her choice. The base scheme signs each file’s digest. A file can be new even if its digest has already appeared.",
         q=r"In EUF-CMA for hash-then-sign, which submission wins?",
         choices=[
             (r"A new signature on a signed file", r"The game requires a fresh file. Changing only the signature is insufficient."),
             (r"A valid signature on an unrequested file", None),
             (r"A failed check on a new file", r"The attacker needs a valid signature as well as a fresh file.")],
         a=[
             r"The challenger records which files Eve requested. To win, she must supply an unrequested file with a signature that verifies. Even a signature she has seen before counts if it verifies on this new file.",
             r"The base game records digests. A file can be fresh in the file game even though its digest is on the list in the base game. This is why the proof needs two cases."]),

    dict(section=r"Two ways to forge", title=r"Which case applies?", pages=r"38–43",
         setup=r"Alice signed two files with digests 01 and 11. Eve presents a valid signature on a third, different file whose digest is 01.",
         q=r"What can we conclude?",
         choices=[
             (r"A collision with the first file", None),
             (r"A signature on a fresh digest", r"The signer already handled digest $01$ in the first request."),
             (r"Eve must know the signing key.", r"A copied signature could pass here without revealing the signing key.")],
         a=[
             r"The first and third files form a collision because they differ and both give 01. Alice already signed that digest, so the base scheme’s freshness test fails.",
             r"Suppose instead that Eve’s file had digest 10. Alice never signed that digest. An accepted signature on 10 would therefore be a forgery against the base scheme."]),

    dict(section=r"Two ways to forge", title=r"Answer without a secret", pages=r"27–38, 44–50",
         teach=r"We want to show that a successful file forger could give us a forgery on a new digest. Our challenger gives us a base public key and will sign digests. It keeps the secret key.",
         q=r"How can we answer the forger’s request for a signature on a large file?",
         choices=[
             (r"Use a new key pair.", r"A signature under another key need not verify under the challenger’s key."),
             (r"Ask the signer to sign the file.", r"The base scheme may accept only short digests."),
             (r"Ask the signer to sign its digest.", None)],
         a=[
             r"We choose the hash function independently and give the forger its parameter and the challenger’s public key. For each file, we compute its digest, ask the challenger to sign it and pass the signature back unchanged.",
             r"The setup makes the same random choices as the real scheme, and the same base algorithm signs each digest. This simulation therefore gives the forger the right probabilities for each reply.",
             r"A successful forgery on a file with a new digest gives us a result for our challenger. We return that digest and signature. This step is called **extraction**."]),

    dict(section=r"Two ways to forge", title=r"Draw the fresh case", pages=r"44–50",
         oral=True,
         setup=r"The base signer holds the secret key. The reduction must answer a file forger’s signing requests.",
         q=r"Draw the exchange. Which value must be new for the reduction to win?",
         hint=r"The hash function is public. Only the base signer needs the signing key.",
         a=[
             r"The reduction receives the signer’s public key $\mathsf{pk}_0$ and independently selects a hash function $H_t$ with public parameter $t$. Write $m$ for each requested file and $\sigma$ for the signature returned. Finally the forger offers a new file $u$ and signature $s$.",
             dict(flow=[(r"Signer", r"Base key"), (r"Reduction", r"Chooses $t$"), (r"Forger", r"Asks to sign")], steps=[(0, 1, r"$\mathsf{pk}_0$"), (1, 2, r"$(\mathsf{pk}_0,t)$"), (2, 1, r"File $m$"), (1, 0, r"$H_t(m)$"), (0, 1, r"$\sigma$"), (1, 2, r"$\sigma$"), (2, 1, r"$u,s$"), (1, 0, r"$H_t(u),s$")]),
             r"The reduction wins if $s$ verifies on $H_t(u)$ and that digest is new. For example, after requests with digests 01 and 11, a valid signature on 10 qualifies. A different file with digest 01 does not."]),

    dict(section=r"Two ways to forge", title=r"Draw the collision case", pages=r"51–59",
         setup=r"Suppose a file forgery repeats an earlier digest. In this part of the proof the challenger supplies a hash function and asks for a collision.",
         q=r"Who signs the requested files, and what does the reduction return?",
         a=[
             r"The reduction generates its own signing keys independently of the hash function. It gives the forger its public key $\mathsf{pk}_0$ and the challenger’s hash parameter $t$. It signs each requested file’s digest using its own secret key.",
             r"The reduction saves each requested file $m$ and its digest. Suppose the forger returns a new file $u$ with a digest already on the list, such as 01.",
             dict(flow=[(r"Hash game", r"Picks $t$"), (r"Reduction", r"Own keys"), (r"Forger", r"Asks to sign")], steps=[(0, 1, r"$t$"), (1, 2, r"$(\mathsf{pk}_0,t)$"), (2, 1, r"File $m$"), (1, 2, r"Signature"), (2, 1, r"New file $u$ and signature"), (1, 0, r"$m,u$")]),
             r"The reduction returns the earlier file $m$ and the new file $u$. They differ and have equal digests. The hash challenger checks those two facts and needs no signature."]),

    dict(section=r"Two ways to forge", title=r"Adding the chances", pages=r"26–38, 50, 59–60",
         oral=True,
         setup=r"Let $p$ be the chance of a successful file forgery. Let $b$ be the chance that the first reduction wins the base signature game and $h$ the chance that the second finds a collision.",
         q=r"Why is $p\le b+h$, and why does this prove security?",
         hint=r"A successful file forgery has either a new digest or a digest that appeared in an earlier request.",
         a=[
             r"Suppose 10 of 100 successful file forgeries have a new digest. The other 90 repeat a digest. These two groups account for every win exactly once, so the probabilities of winning in the two ways add to $p$.",
             r"Both reductions give the forger the same experiment. The first wins on every new-digest forgery, and the second wins on every repeated-digest forgery. Their chances therefore add up to at least $p$. Both are efficient, so base EUF-CMA security makes $b$ negligible and collision resistance makes $h$ negligible.",
             r"For any positive integer $c$, both chances eventually fall below $1/k^{c+1}$ as the security parameter $k$ grows. Using one extra power allows room for the sum. Once both bounds hold and $k>2$,",
             r"$$p\le b+h<\frac{2}{k^{c+1}}<\frac{1}{k^c}.$$",
             r"The last inequality holds because $2/k<1$. This works for every $c$, so $p$ is negligible. Hash-then-sign is EUF-CMA secure."]),

    dict(section=r"One signing request", title=r"A limit on use", pages=r"60, 64–67",
         teach=r"Hashing solves the length problem. We still need a scheme that signs the digest. A **one-time signature** (OTS) promises security for at most one signing request under each key.",
         q=r"Which action exceeds that promise?",
         choices=[
             (r"Several people verify one signature.", r"Verification uses only public information. Anyone can repeat it."),
             (r"Alice signs again with the same key.", None),
             (r"Alice signs once with a fresh key.", r"A genuinely fresh key has its own one-use allowance.")],
         a=[
             r"The limit applies to how often Alice uses the secret key to sign. Bob can check the same signature many times, as can anyone else with the public key.",
             r"A second signature may still verify. Correctness tells us that honest signatures pass. The one-time security proof only bounds what an observer can do after seeing one signing reply."]),

    dict(section=r"One signing request", title=r"Even one choice matters", pages=r"64–65",
         teach=r"In EUF-1-CMA, the attacker sees the public key before choosing its one request. In EUF-1-naCMA it submits the request first. Here the 1 means one signing request per key.",
         q=r"Which game lets Eve read a string from the public key and then request its signature?",
         choices=[
             (r"Only EUF-1-naCMA", r"In the non-adaptive game, the request must come before the key."),
             (r"Only EUF-1-CMA", None),
             (r"Both games", r"The non-adaptive attacker has to commit to the message before learning that string.")],
         a=[
             r"In the adaptive game the adversary can read the string before choosing its message. An attacker in the non-adaptive game might guess the same string by chance, but must submit the guess before seeing the key.",
             r"In both games Eve must then produce a valid signature on a different message. The request limit and the win condition are identical. Only the information available at the time of the request changes."]),

    dict(section=r"One signing request", title=r"State the one-use game", pages=r"5, 64–65",
         oral=True,
         q=r"Describe the non-adaptive one-time forgery game in the order it happens. What makes a scheme secure in this game?",
         a=[
             r"The adversary knows the security parameter $k$. It submits a message $m$ before receiving the public key. The challenger generates a key pair and returns the public key $\mathsf{pk}$ and a signature $\sigma$ on $m$. The attacker offers message $u$ and signature $s$.",
             dict(flow=[(r"Challenger", r"Keeps secret key"), (r"Attacker", r"Chooses first")], steps=[(1, 0, r"Message $m$"), (0, 1, r"$\mathsf{pk},\sigma$"), (1, 0, r"Candidate $u,s$"), (0, 0, r"Checks freshness and validity")]),
             r"To win, the message must be fresh ($u\ne m$) and verification must accept ($\mathsf{Vfy}(\mathsf{pk},u,s)=1$). EUF-1-naCMA security requires every efficient randomized attacker’s chance of winning to be negligible in $k$. This probability includes the randomness of key generation, the adversary and the signing and verification algorithms."]),

    dict(section=r"One signing request", title=r"Hashing before the key", pages=r"21–26, 44–59, 65",
         oral=True,
         setup=r"Suppose the base scheme is secure when all signing requests come before the public key.",
         q=r"Can hash-then-sign keep this non-adaptive guarantee? How can we request digests before we see the key?",
         a=[
             r"Yes, assuming collision resistance. The file forger must choose the files before learning the public key. The reduction can choose the hash function privately before it reveals that key.",
             r"First the file adversary submits its entire list. The reduction independently chooses a hash function $H_t$, where $t$ is its public parameter. It computes the digest of each file and sends the complete list of digests to the base signer.",
             r"The base signer now returns its public key and the signatures. Only at this point does the reduction show the file adversary the public key, the parameter $t$ and the signatures.",
             r"A fresh digest still gives a base forgery. For a repeated digest the other reduction already has a hash parameter from its challenger. It too can wait for the full list before showing the parameter and returning the signatures. The two-case argument therefore still applies."]),

    dict(section=r"One signing request", title=r"Publishing a check", pages=r"67–72, 87–88",
         teach=r"To sign one bit, Alice chooses two independent random strings. She applies the same public function to each and publishes the two results. For 0 she reveals the first string. For 1 she would reveal the second.",
         q=r"After seeing a signature on 0, what must still be difficult for an adversary?",
         choices=[
             (r"Recomputing the first result", r"Bob needs to do this efficiently to verify Alice’s signature."),
             (r"Reading the second result", r"Both results appear in the public key."),
             (r"Finding an input for the second result", None)],
         a=[
             r"Bob checks a signature on 1 by applying the public function to the supplied string and comparing the result with Alice’s second public value. Any string that passes this test would count, even if it differs from Alice’s original choice.",
             r"A **one-way function** is easy to compute. Given the output for a random secret input, an efficient program should have only a negligible chance of finding any input with that output. This is what protects the choice Alice kept secret."]),

    dict(section=r"One-way functions", title=r"Which input counts?", pages=r"69–73",
         setup=r"A function $f$ sends both 001 and 101 to 10. The challenger secretly chose 001 and gives you the output 10.",
         q=r"Which string can you return as a valid input for that output?",
         choices=[
             (r"Either $001$ or $101$", None),
             (r"Only $001$", r"The challenger checks whether the proposed input produces the right output."),
             (r"Only the pair together", r"Producing a pair of different inputs with equal outputs is a collision challenge. Here a single input suffices.")],
         a=[
             r"Both strings work. An input $z$ is called a **preimage** of an output $y$ if $f(z)=y$. To **invert** a function on a given output means to find one such input. The original input need not be unique.",
             r"In the collision game you choose both inputs and try to make their outputs agree. In the inversion game the challenger specifies the output. You only have to supply one input, but it must give that particular output."]),

    dict(section=r"One-way functions", title=r"How to sample a target", pages=r"69–73",
         teach=r"The challenger chooses a two-bit string $x$ uniformly. A function $f$ sends three of the four possible strings to 00 and one to 11. The challenger shows the adversary the result $y=f(x)$.",
         q=r"What is the probability that the adversary receives 00?",
         choices=[
             (r"One quarter of the time", r"That is the chance of the rarer output, $11$."),
             (r"Half the time", r"The two possible outputs are not equally likely. The game samples an input first."),
             (r"Three quarters of the time", None)],
         a=[
             r"Each input has probability $1/4$. Three different inputs produce 00, so the probability of receiving 00 is $3/4$.",
             r"The output is also called the **image** of the input. If the challenger chose between the two images directly with equal chances, 00 would occur only half the time. The one-wayness game instead chooses the input uniformly, so it tests common outputs more often."]),

    dict(section=r"One-way functions", title=r"State one-wayness", pages=r"69–77",
         oral=True,
         q=r"What two requirements make a public function $f$ one-way? Be precise about the attacker’s input, success test and chance of winning.",
         a=[
             r"First, the function must be efficient to compute. For an input string of bits, computing the output must take at most polynomial time in the length of that string.",
             r"Second, finding a preimage must be difficult in the following experiment. Choose an input $x$ uniformly from the strings of length $k$. Give the attacker the length written as $k$ ones ($1^k$) and the target $f(x)$. Call its answer $z$.",
             r"The attacker wins if $f(z)=f(x)$, even when $z$ differs from $x$. For every randomized polynomial-time attacker this chance must be negligible in $k$, counting the choice of $x$ and the attacker’s randomness.",
             r"In the family version, the challenger also draws public parameters specifying the function and its input set. It shows the parameters to the attacker along with the target."]),

    dict(section=r"One-way functions", title=r"A memorized solution", pages=r"17–20, 74–77",
         q=r"Why can the definition of one-wayness use a single function even though the definition of collision resistance uses a randomly chosen function?",
         a=[
             r"The difference is who specifies the output. A collision finder can choose both inputs. For a fixed hash function any one pair of colliding inputs would answer the same question every time.",
             r"In the one-wayness experiment the challenger supplies the output of a freshly chosen input. An answer remembered from a previous experiment only works when it produces the new target.",
             r"For example, suppose all inputs of length $k$ have different outputs. There are $2^k$ equally likely inputs, so one particular stored answer succeeds with probability $1/2^k$.",
             r"Thus a single fixed function can present a different inversion problem on each run. This example only evaluates one stored answer. A proof would need to cover every efficient method."]),

    dict(section=r"One-way functions", title=r"From checking to finding", pages=r"78–83",
         teach=r"A **prefix** consists of the first few bits of a string. Suppose we could ask whether any three-bit input with a given prefix produces a specified output. At least one input giving that output starts with 0, but none starts with 00.",
         q=r"Which two-bit prefix must occur in a solution that starts with 0?",
         choices=[
             (r"$10$", r"That could start another solution, but it does not extend the known beginning $0$."),
             (r"$01$", None),
             (r"$00$", r"The second reply rules out both three-bit strings beginning with $00$.")],
         a=[
             r"The four possible strings starting with 0 are 000, 001, 010 and 011. The answer about 00 rules out the first two. Both remaining strings begin with 01.",
             r"One more question determines whether 010 works. If it does not, 011 must work because we already know that at least one of the two does.",
             r"We used three yes-or-no questions, one per bit. A longer input of known length would also need just one question per bit. The missing ingredient is an efficient way to decide whether any completion of a prefix works."]),

    dict(section=r"One-way functions", title=r"Why existence is open", pages=r"78–85",
         setup=r"$\mathrm P$ contains yes-or-no problems we can solve in polynomial time. In $\mathrm{NP}$, a yes answer has a short piece of evidence called a certificate that we can check in polynomial time.",
         q=r"Why would $\mathrm P=\mathrm{NP}$ rule out one-way functions?",
         a=[
             r"We need to decide whether some input of length $k$ begins with a given prefix and produces the target. Here a certificate is just a proposed input. We check its length and prefix, then evaluate the function and compare its output with the target.",
             r"Writing the length as $k$ ones makes the question at least $k$ bits long. The proposed input therefore fits within the length of the question. Checking it takes polynomial time, so the problem is in $\mathrm{NP}$.",
             r"If $\mathrm P=\mathrm{NP}$, we could answer this question in polynomial time for any prefix. The target came from a length-$k$ input, so at least one solution exists. Try appending zero. If no solution begins that way, append one. Repeating for $k$ bits finds a preimage efficiently.",
             r"This contradicts one-wayness. Proving that one-way functions exist would thus also prove $\mathrm P\ne\mathrm{NP}$, an open question. The Lamport theorem assumes a one-way function exists."]),

    dict(section=r"Lamport signatures", title=r"A key for each bit?", pages=r"87–88",
         teach=r"A **Lamport signature** uses two secret strings for each position in a message. One corresponds to the bit 0 and the other to the bit 1. Alice chooses all the strings independently at random.",
         q=r"How many secret strings does Alice generate for a three-bit message?",
         choices=[
             (r"Six, two per position", None),
             (r"Three, one per position", r"She reveals three to sign. Before knowing the message, she needs a choice for each possible bit in each position."),
             (r"Eight, one per possible message", r"There are eight possible messages, but the scheme shares the choices for each position.")],
         a=[
             r"There are six strings. Each column represents one position. The rows give Alice a choice for 0 or 1.",
             r"The secret $x_{i,b}$ is for position $i$ and bit $b$. For example, Alice would use $x_{2,0}$ if the second bit were 0.",
             dict(table=[[r"Bit", r"1", r"2", r"3"], [r"0", r"$x_{1,0}$", r"$x_{2,0}$", r"$x_{3,0}$"], [r"1", r"$x_{1,1}$", r"$x_{2,1}$", r"$x_{3,1}$"]]),
             r"The table is Alice’s secret key. To make the public key, Alice applies the one-way function $f$ to each entry. She publishes the results $y_{i,b}=f(x_{i,b})$ in the same positions in a second table."]),

    dict(section=r"Lamport signatures", title=r"Signing 101", pages=r"89–91",
         setup=r"Alice signs the three-bit message 101. The notation $x_{i,b}$ means the secret string for position $i$ and bit value $b$.",
         q=r"Which three strings form her signature?",
         choices=[
             (r"$x_{1,1},\ x_{2,1},\ x_{3,1}$", r"The middle bit is zero, so the middle choice must come from row zero."),
             (r"$x_{1,0},\ x_{2,1},\ x_{3,0}$", r"These are the three secrets for the opposite message, $010$."),
             (r"$x_{1,1},\ x_{2,0},\ x_{3,1}$", None)],
         a=[
             r"The first bit is 1, so Alice selects row 1 in column 1. The middle bit is 0, so she selects row 0 in column 2. The last bit is 1, so she selects row 1 in column 3.",
             r"She sends the three selected strings in column order. The bits 101 tell Bob which entries to check in her public table."]),

    dict(section=r"Lamport signatures", title=r"Check the middle bit", pages=r"92–94",
         setup=r"Alice signs 101. Let $z$ be the second string in her signature. Her public key contains the outputs $y_{i,b}$ for position $i$ and bit $b$.",
         q=r"Which check should Bob make with the one-way function $f$?",
         choices=[
             (r"$f(z)=y_{2,0}$", None),
             (r"$z=y_{2,0}$", r"Alice’s public key contains the output of the function at that position. Bob must first apply it to the supplied string."),
             (r"$f(z)=y_{2,1}$", r"That tests a one in position two. The actual bit there is zero.")],
         a=[
             r"The middle bit of 101 is 0. Bob uses column 2 for the position and row 0 for the bit. The highlighted entry in Alice’s public key is the expected output $y_{2,0}$.",
             dict(table=[[r"Bit", r"1", r"2", r"3"], [r"0", r"$y_{1,0}$", r"**$y_{2,0}$**", r"$y_{3,0}$"], [r"1", r"$y_{1,1}$", r"$y_{2,1}$", r"$y_{3,1}$"]]),
             r"Bob computes $f(z)$ and compares it with that entry. He accepts only if this check passes in all three columns. Changing a message bit changes the row Bob uses in that column."]),

    dict(section=r"Lamport signatures", title=r"Give the three algorithms", pages=r"87–94",
         oral=True,
         q=r"Describe Lamport key generation, signing and verification for an $n$-bit message. Why does every honest signature pass?",
         a=[
             r"Alice chooses two independent uniform $k$-bit strings per position, where $k$ is the security parameter. Her secret key contains all $2n$ strings $x_{i,b}$, indexed by position $i$ and bit $b$. She publishes their images $y_{i,b}=f(x_{i,b})$ under the one-way function $f$.",
             r"If the bit in position $i$ is $m_i$, Alice sends $x_{i,m_i}$. There is one string per position, so her signature contains $n$ strings of $k$ bits each, or $nk$ bits altogether.",
             r"Bob checks the supplied string $z_i$ at every position. He accepts only if $f(z_i)=y_{i,m_i}$ each time. This always holds for an honest signature because Alice sends the exact input she used to compute that public entry."]),

    dict(section=r"Lamport signatures", title=r"A second signature", pages=r"64, 87–94",
         setup=r"Alice uses the same Lamport key for 101 and 010.",
         q=r"How many of the six secret entries have now been disclosed? Why does the one-time security guarantee no longer apply?",
         a=[
             r"All six entries have been disclosed. In each column the first message selects one row and the second selects the other.",
             dict(table=[[r"Position", r"1", r"2", r"3"], [r"First message", r"1", r"0", r"1"], [r"Second message", r"0", r"1", r"0"]]),
             r"After a single signature there is still an unused row in every column. These two signatures leave no unused row. The theorem covers one signing request per key, so its guarantee no longer applies."]),

    dict(section=r"The Lamport proof", title=r"What a forgery reveals", pages=r"95–102, 106–107",
         setup=r"An attacker requests a Lamport signature on $101$ and returns a valid one on $111$.",
         q=r"In which position must the second signature pass a check against a previously unused public cell?",
         choices=[
             (r"The first", r"Both messages start with one, so the first reply already works there."),
             (r"The middle", None),
             (r"The last", r"Both messages end in one. The last check uses the same public cell.")],
         a=[
             r"Only the middle bit changes. Alice signed a 0 there, so her signature included a secret for row 0 of column 2. The signature on 111 must pass the check for row 1 of that column.",
             r"An **inverter** tries to find a preimage of a given output. A signature accepted for the changed bit supplies a preimage for a public value that the first signature left unused.",
             r"The proof would like that public value to be the inverter’s target. The public key has to be ready before the forgery, so the inverter must pick a column without knowing which bit will change."]),

    dict(section=r"The Lamport proof", title=r"Where to put the target", pages=r"98–105",
         teach=r"The forger requests 101 before seeing the key. An inverter must supply the signature. It receives a target output $y$ with no known preimage and chooses column 2.",
         q=r"In which row can it place $y$ and still sign 101?",
         choices=[
             (r"In both rows of column two", r"Then either bit would require a preimage of the target."),
             (r"In row zero of column two", r"The request has a zero in the middle. Signing it would require the very preimage we are trying to find."),
             (r"In row one of column two", None)],
         a=[
             r"The second bit of 101 is 0. The inverter needs the secret for row 0 in column 2 to answer the request. It can therefore put the target output in row 1 of that column and generate all other entries normally.",
             r"For a general message, the inverter chooses a position $i$ uniformly at random. If $m_i$ is the bit at that position, the other bit is $1-m_i$. That is the row in which the inverter places the target $y$."]),

    dict(section=r"The Lamport proof", title=r"Can the forger tell?", pages=r"69–73, 103–105",
         setup=r"The inverter places the target output in a randomly selected column of the public key.",
         q=r"Why can the adversary learn nothing about the choice of column from the key and the requested signature?",
         a=[
             r"Let $k$ be the security parameter. Each public entry normally comes from applying the function $f$ to a string chosen uniformly and independently from all $k$-bit strings. The challenger produces the target output in exactly the same way. Even if some outputs are more common than others, their probabilities are the same in both procedures.",
             r"The requested signature reveals one input per column. In every column the revealed input corresponds to the requested bit. The target is always in the other row.",
             r"For any particular public key and signature, the probability of seeing that pair is the same whichever column was chosen. This is what it means here for their joint distribution to be the same. Seeing both values leaves every column equally likely."]),

    dict(section=r"The Lamport proof", title=r"Draw the reduction", pages=r"98–107",
         oral=True,
         q=r"Draw the Lamport reduction for one non-adaptive request. Why does a changed bit in the chosen column help?",
         hint=r"The requested signature reveals only one of the two rows in each column.",
         a=[
             r"The challenger sends a target $y$ produced by the one-way function $f$. The forger chooses message $m$ before seeing the key. At a random position $i$, the reduction puts $y$ opposite the requested bit. Call the eventual forgery’s string at that position $z_i$.",
             dict(flow=[(r"Challenge", r"Target"), (r"Reduction", r"Simulates"), (r"Forger", r"One request")], steps=[(0, 1, r"$y$"), (2, 1, r"$m$"), (1, 1, r"Places $y$"), (1, 2, r"Public key and signature"), (2, 1, r"Fresh message and signature"), (1, 0, r"String $z_i$")]),
             r"If bit $i$ changes, verification uses the entry containing $y$. For the signature to be accepted, its string $z_i$ must satisfy $f(z_i)=y$. This is precisely the condition for a valid preimage."]),

    dict(section=r"The Lamport proof", title=r"A lucky column", pages=r"106–108",
         setup=r"Alice signs 101 and an adversary produces a valid signature on 000. The proof chose one of the three columns uniformly and kept that choice hidden.",
         q=r"What is the probability that the bit in that column changed?",
         choices=[
             (r"$2/3$", None),
             (r"$1/2$", r"The row was determined by the requested bit. Only the column was guessed."),
             (r"$1/3$", r"That would be the chance of hitting one particular column. Either changed column works.")],
         a=[
             r"Compare the two messages position by position. The first bit changes from 1 to 0, the middle bit stays 0, and the last bit changes from 1 to 0. Two of the three equally likely columns therefore contain a change. The probability is $2/3$.",
             r"A fresh message of length $n$ must differ from the requested message in at least one position. Since the choice of column is hidden, the chance of selecting a changed position is at least $1/n$. It is larger when several bits change."]),

    dict(section=r"The Lamport proof", title=r"State the security result", pages=r"95–97, 105–108",
         oral=True,
         setup=r"Suppose an efficient non-adaptive one-time forger wins with probability $p$ on $n$-bit messages.",
         q=r"What success probability can you guarantee for the inverter, and what security follows?",
         a=[
             r"Imagine 300 runs with three-bit messages and 30 successful forgeries. Each success changes at least one bit. Even among these 30 successes each column is equally likely. We expect the chosen column to change in at least a third of them, or 10 runs out of 300.",
             r"In general, a fraction $p$ of runs succeed on average. Among those successes the chance of hitting a changed bit is at least $1/n$. This is a conditional probability. Multiplying gives the inverter a chance $b\ge p/n$, so $p\le nb$. The inverter adds only efficient work, hence one-wayness makes $b$ negligible.",
             r"Assume message length grows at most polynomially in the security parameter $k$. Hence $n\le k^d$ eventually for some fixed positive integer $d$. Pick any positive integer $c$. Since $b$ is negligible, its bound holds in particular for the power $c+d$. Eventually $b<1/k^{c+d}$, giving",
             r"$$p\le n b < \frac{k^d}{k^{c+d}}=\frac{1}{k^c}.$$",
             r"So $p$ is negligible. This proves EUF-1-naCMA security for Lamport when the attacker requests one message before seeing the key."]),
]
