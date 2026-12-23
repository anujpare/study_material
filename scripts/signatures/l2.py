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
         teach=r"The **message** is the data Alice wants to sign. Here it is the sequence of bits in a software update. Alice uses her secret key to create a digital signature for that message. Bob has a trusted copy of her public key.",
         q=r"What does Bob need to check Alice’s signature?",
         choices=[
             (r"Alice’s public key and signature", r"Without the update, Bob cannot tell which message the signature is meant to authenticate."),
             (r"Alice’s public key, the update and the signature", None),
             (r"Alice’s secret key, the update and the signature", r"The secret key is used for signing. Bob only needs the corresponding public key.")],
         a=[
             r"Let $\mathsf{pk}$ denote Alice’s public key, $m$ the message and $\sigma$ (sigma) the signature. The verification algorithm $\mathsf{Vfy}(\mathsf{pk},m,\sigma)$ returns 1 if the signature is valid for this message under this key and 0 otherwise.",
             r"Suppose Alice’s signing algorithm accepts exactly 256 bits. A bit is a single 0 or 1. An update can contain millions of bits. How can Alice use this algorithm to sign the whole update?"]),

    dict(section=r"Signing a whole file", title=r"A fixed input size", pages=r"8–11",
         teach=r"A **hash function** takes a sequence of bits and produces a fixed number of bits called a **digest**. For a given function the same input always gives the same digest. Alice’s signing algorithm accepts exactly 256 bits.",
         q=r"How can Alice include every part of a large file in the calculation?",
         choices=[
             (r"Keep only the first 256 bits.", r"An edit after bit 256 would leave everything Alice signs unchanged."),
             (r"Pad short files to 256 bits.", r"Adding bits leaves the problem of files longer than 256 bits unsolved."),
             (r"Hash the entire file to 256 bits.", None)],
         a=[
             r"Alice hashes the entire file and signs the result. This is called **hash-then-sign**.",
             dict(chain=[r"Hash the entire file", r"Sign the 256-bit digest", r"Return the signature"]),
             r"The message for the new scheme is the whole file. Internally, the original signing algorithm receives only the 256-bit digest as its message.",
             r"The set of allowed messages is the **message space**. For the new scheme this can be $\{0,1\}^{\ast}$, the set of all finite sequences of zeros and ones."]),

    dict(section=r"Signing a whole file", title=r"Whose digest?", pages=r"9–11, 21–24",
         q=r"Alice sends an update, its digest and a signature on that digest. Suppose only the update changes in transit. Why must Bob compute the digest himself?",
         a=[
             r"If Bob checks the signature on the digest Alice sent, the check succeeds. Neither the digest nor the signature changed. Bob has learned nothing about the file that arrived.",
             r"Let $H$ denote the hash function, $m$ Alice’s file and $u$ the file Bob receives. Alice produces a signature $\sigma$ on $H(m)$. Bob must check that signature on $H(u)$. He can do this even if Alice sends no digest.",
             dict(flow=[(r"Alice", r"Secret key"), (r"Bob", r"Public key")], steps=[(0, 0, r"Signs $H(m)$"), (0, 1, r"File $m$ and $\sigma$"), (1, 1, r"Hashes received file $u$"), (1, 1, r"Checks $\sigma$ on $H(u)$")]),
             r"There is still one possibility to consider. Could two different files give Bob the same digest?"]),

    dict(section=r"Signing a whole file", title=r"A borrowed signature", pages=r"11–16, 39–43",
         q=r"Alice signs the digest of file A. Bob receives file B with Alice’s signature. The files are different but have the same digest. What will Bob’s verification algorithm do?",
         choices=[
             (r"Bob accepts because he checks the same digest.", None),
             (r"Bob rejects because the files differ.", r"The underlying verifier sees only the digest. It never compares the two files."),
             (r"Bob accepts only if the signing key leaked.", r"The attacker can copy the signature without knowing how to create it.")],
         a=[
             r"Bob accepts the signature. His verifier receives the same public key, the same digest and the same signature in both cases. Correctness requires it to accept the signature Alice created for that digest.",
             r"Two distinct inputs to the same hash function that produce the same output form a **collision**. The example explains why we care about collisions even when the underlying signature scheme works perfectly."]),

    dict(section=r"Collision resistance", title=r"How many digests?", pages=r"15–20",
         teach=r"Consider a tiny hash with only two output bits. Its entire list of possible digests is $00$, $01$, $10$ and $11$.",
         q=r"What can you guarantee about five distinct files?",
         choices=[
             (r"They may all have different digests.", r"That would require five distinct outputs, but there are only four."),
             (r"All five have the same digest.", r"One repeated digest suffices. Other files can have different digests."),
             (r"At least two have the same digest.", None)],
         a=[
             r"There are only four possible outputs. If the first four files already share a digest, we have a collision. If their digests are all different, the fifth file must share a digest with one of them.",
             r"Each additional output bit doubles the number of possible digests. With 256 bits there are $2^{256}$ possibilities. The same argument still guarantees a collision among more than that many files.",
             r"This counting argument establishes that collisions exist. **Collision resistance** is a requirement on how difficult it is for an efficient algorithm to find one."]),

    dict(section=r"Collision resistance", title=r"A public choice", pages=r"12–20",
         teach=r"A **hash family** is a collection of hash functions. During setup Alice chooses one at random. A public value $t$ identifies her choice. We write $H_t(m)$ for the digest of message $m$ under that function.",
         q=r"Why might two files with the same digest under one choice of $t$ have different digests under another?",
         choices=[
             (r"Alice keeps the value of $t$ secret.", r"Bob needs to know which function to use. The parameter is public."),
             (r"Different values of $t$ can select different functions.", None),
             (r"Each verification uses new randomness.", r"Once the function and file are fixed, the digest is fixed too.")],
         a=[
             r"A collision is a property of two inputs **and a particular function**. For example, one function might assign both files the digest 01. Another might assign them 01 and 11.",
             r"Why introduce a family? For one fixed function that compresses files, at least one colliding pair exists. A program with that pair stored in advance could always return it. For a randomly selected function, the same pair need not work.",
             r"The definition therefore measures success over the random choice of function, even though the adversary learns which function was chosen."]),

    dict(section=r"Collision resistance", title=r"A precise challenge", pages=r"15–16",
         q=r"In the collision-resistance experiment, who chooses the hash function and who chooses the two inputs? State the precise condition for winning.",
         a=[
             r"The challenger chooses the function. For security parameter $k$, the generation algorithm $\mathrm{Gen}_H$ takes $1^k$ (a string of $k$ ones) and randomly selects a public parameter $t$. The adversary receives $1^k$ and $t$.",
             r"The adversary chooses both inputs $u$ and $v$. It wins if they are different and the chosen function $H_t$ gives them equal digests.",
             r"$$u\ne v\quad\text{and}\quad H_t(u)=H_t(v).$$",
             r"The public evaluation algorithm $\mathrm{Eval}_H(1^k,t,u)$ computes $H_t(u)$. It always returns the same digest for a given parameter and input. Both generation and evaluation must be efficient.",
             r"A family is collision-resistant if every efficient adversary has negligible probability of winning. The probability includes the random choices of both the challenger and the adversary."]),

    dict(section=r"Collision resistance", title=r"What counts as small?", pages=r"5, 15–16",
         teach=r"**Probabilistic polynomial time** (PPT) allows randomness and limits work to a polynomial in security level $k$. A **negligible** chance eventually stays below $1/k^c$ for every fixed positive integer $c$.",
         q=r"Is a win probability of $1/k^2$ negligible?",
         choices=[
             (r"No. Take $c=3$.", None),
             (r"Yes. It approaches zero.", r"Approaching zero is necessary, but it does not meet every inverse-power bound."),
             (r"Yes. Take $c=1$.", r"Passing one bound does not imply passing all the others.")],
         a=[
             r"No. A bound on **running time** tells us how much work an algorithm may do. A bound on **success probability** tells us how often it may win. The exponent in the running time can be any one fixed constant. The probability must pass the comparison for every positive integer $c$.",
             r"Choose $c=3$. At $k=10$, the proposed probability is $1/100$, which exceeds $1/1000$. One example does not settle a statement about all sufficiently large values of $k$.",
             r"For every $k>1$ we have $k^2<k^3$. Taking reciprocals reverses the inequality, so $1/k^2>1/k^3$. The proposed probability fails this comparison however large $k$ becomes."]),

    dict(section=r"Collision resistance", title=r"A pair of hashes", pages=r"15–16",
         q=r"In Exercise 2 from Weeks 1–2, two independently chosen hashes process the same file. Its digest is the pair of outputs. If at least one hash is collision-resistant, does the pair inherit that property?",
         choices=[
             (r"Yes, because both components must match.", None),
             (r"Only if the two outputs have equal length.", r"The outputs are stored as a pair, so the verifier knows where each component ends."),
             (r"No, because a collision in either one suffices.", r"Equality of pairs requires equality in each position.")],
         a=[
             r"Yes. Suppose two distinct files both have the combined digest $(01,11)$. The first function must give 01 on both files, and the second must give 11 on both. The files therefore form a collision for each individual function.",
             r"To turn this observation into a proof, suppose the first family is collision-resistant. A challenger selects the first function. We generate the second independently and run a program that looks for a collision in the pair.",
             r"The pair of functions has the same distribution as in the original experiment. Whenever it succeeds, the same two files win the first challenger’s game. This is a **reduction**, an algorithm that uses a solution to one problem to solve another. The argument also works if only the second family is collision-resistant."]),

    dict(section=r"Collision resistance", title=r"Build hash-then-sign", pages=r"21–26",
         oral=True,
         q=r"Describe key generation, signing and verification for hash-then-sign. Where does the public hash parameter go, and why do honest signatures pass?",
         a=[
             r"The **base scheme** is the original scheme for short messages. Its message space must contain every possible digest.",
             r"During key generation, Alice generates a base public key $\mathsf{pk}_0$ and secret key $\mathsf{sk}_0$. Independently she selects a hash function $H_t$ with public parameter $t$. She publishes $(\mathsf{pk}_0,t)$ and keeps $(\mathsf{sk}_0,t)$ for signing. Only the secret key needs to remain private.",
             r"To sign a file $m$, Alice computes the digest $d=H_t(m)$ and signs $d$ with $\mathsf{sk}_0$. She returns the resulting signature.",
             r"Bob hashes the file he receives and verifies the signature on that digest using $\mathsf{pk}_0$. If the file arrives unchanged, Bob computes exactly the digest Alice signed. Correctness of the base scheme then guarantees acceptance."]),

    dict(section=r"Two ways to forge", title=r"The winning condition", pages=r"5, 26, 39–43",
         teach=r"In a **chosen-message attack** (CMA), Eve can use the public key and earlier signatures to choose which files to have signed. **Existential unforgeability** (EUF) means that even one successful forgery counts as a win for Eve.",
         q=r"What would count as a forgery in the EUF-CMA game for hash-then-sign?",
         choices=[
             (r"A new signature on a signed file", r"The game requires a fresh file. Changing only the signature is insufficient."),
             (r"A valid signature on an unrequested file", None),
             (r"A failed check on a new file", r"The attacker needs a valid signature as well as a fresh file.")],
         a=[
             r"To win, Eve (the **forger**) must produce a valid signature on a **fresh file**, meaning a file she never requested. Even a signature she has seen before counts if it verifies on a fresh file.",
             r"The base scheme receives digests as messages. A file can be fresh even though its digest has already been signed. To prove security, we therefore have to consider separately whether the new file’s digest has appeared before."]),

    dict(section=r"Two ways to forge", title=r"Which case applies?", pages=r"38–43",
         q=r"Alice signed two files with digests 01 and 11, respectively. Eve presents a valid signature on a different file whose digest is 01. What can we conclude?",
         choices=[
             (r"A collision with the first file", None),
             (r"A signature on a fresh digest", r"The signer already handled digest $01$ in the first request."),
             (r"The secret signing key", r"A copied signature could pass here without revealing the signing key.")],
         a=[
             r"The first requested file and Eve’s file are different, but the hash function maps both to 01. They form a collision.",
             r"Suppose instead that Eve’s file had digest 10. Alice never signed that digest. An accepted signature on 10 would therefore be a forgery against the base scheme.",
             r"These are the only two possibilities. The digest of the new file either occurred in an earlier request or it did not."]),

    dict(section=r"Two ways to forge", title=r"Answer without a secret", pages=r"27–38, 44–50",
         teach=r"Suppose a program can forge signatures on files. We want to use it to prove a claim about signatures on digests. The challenger gives us a public key and agrees to sign digests, but keeps the secret key.",
         q=r"How can we answer the program’s request for a signature on a large file?",
         choices=[
             (r"Use a new key pair.", r"A signature under another key need not verify under the challenger’s key."),
             (r"Ask the signer to sign the file.", r"The base scheme may accept only short digests."),
             (r"Ask the signer to sign its digest.", None)],
         a=[
             r"We choose a hash function independently and give the program its public parameter along with the challenger’s public key. For each requested file, we compute its digest, ask the challenger to sign that digest and return the signature unchanged.",
             r"This is a **simulation**. The program receives keys and signatures with exactly the same probabilities as in a real hash-then-sign experiment. It does not matter who performed the signing calculation.",
             r"If the program later produces a valid signature on a file whose digest we never submitted, we can give that digest and signature to the challenger. Obtaining the answer to our problem from the program’s output is called **extraction**."]),

    dict(section=r"Two ways to forge", title=r"Draw the fresh case", pages=r"44–50",
         oral=True,
         q=r"In the proof of hash-then-sign security, draw the exchange between the signer of digests, the reduction and the forger of file signatures. Which value must be new for the reduction to win?",
         hint=r"Put the digest signer on the left and the file forger on the right. Who can turn a file into a digest without a secret?",
         a=[
             r"The reduction receives the signer’s public key $\mathsf{pk}_0$ and independently selects a hash function $H_t$ with public parameter $t$. Write $m$ for each requested file and $\sigma$ for the signature returned. Finally the forger offers a new file $u$ and signature $s$.",
             dict(flow=[(r"Signer", r"Base key"), (r"Reduction", r"Chooses $t$"), (r"Forger", r"Asks to sign")], steps=[(0, 1, r"$\mathsf{pk}_0$"), (1, 2, r"$(\mathsf{pk}_0,t)$"), (2, 1, r"File $m$"), (1, 0, r"$H_t(m)$"), (0, 1, r"$\sigma$"), (1, 2, r"$\sigma$"), (2, 1, r"$u,s$"), (1, 0, r"$H_t(u),s$")]),
             r"The signature $s$ must verify on the digest $H_t(u)$. The reduction wins if it never asked the signer to sign that digest. A new file alone does not ensure a new digest."]),

    dict(section=r"Two ways to forge", title=r"Draw the collision case", pages=r"51–59",
         q=r"In the other case of the hash-then-sign proof, the challenger supplies a hash function and asks for a collision. Who signs the requested files, and what does the reduction return?",
         a=[
             r"The reduction generates its own signing keys. It gives the forger the public key $\mathsf{pk}_0$ and the hash parameter $t$ supplied by the challenger. It signs each requested file’s digest using its own secret key.",
             r"Suppose the forger returns a new file $u$ with the same digest as an earlier file $m$.",
             dict(flow=[(r"Hash game", r"Picks $t$"), (r"Reduction", r"Own keys"), (r"Forger", r"Asks to sign")], steps=[(0, 1, r"$t$"), (1, 2, r"$(\mathsf{pk}_0,t)$"), (2, 1, r"File $m$"), (1, 2, r"Signature"), (2, 1, r"New file $u$ and signature"), (1, 0, r"$m,u$")]),
             r"The reduction returns $m$ and $u$. They are different files with the same digest. The challenger needs only the two files to verify a collision. It need not check any signature."]),

    dict(section=r"Two ways to forge", title=r"Adding the chances", pages=r"26–38, 50, 59–60",
         oral=True,
         q=r"Let $p$ be the probability of a successful file forgery. Let $b$ and $h$ be the success probabilities of the reductions for digest forgery and hash collisions, respectively. Why does $p\le b+h$ establish security under the two assumptions?",
         hint=r"Classify a successful forgery according to whether Alice has previously signed its digest. Which reduction succeeds in each case?",
         a=[
             r"Every successful forgery has either a previously unseen digest or one that occurred in a signing request. The cases cannot overlap, so their probabilities add to $p$. Both reductions reproduce the file experiment. The first wins whenever the digest is new. The second wins whenever the digest repeats. Other successes can only increase their combined probability.",
             r"Both reductions run the efficient forger once and add only efficient work. Base EUF-CMA security and collision resistance therefore make $b$ and $h$ negligible.",
             r"Pick any positive integer $c$. As security level $k$ grows, each chance eventually falls below $1/k^{c+1}$. We chose one extra power of $k$ to cover the sum. When $k>2$ and both bounds hold,",
             r"$$p\le b+h<\frac{2}{k^{c+1}}<\frac{1}{k^c}.$$",
             r"The last step works because $2/k$ is below one. This works for every $c$, so $p$ is negligible. Hash-then-sign is EUF-CMA secure."]),

    dict(section=r"One signing request", title=r"A limit on use", pages=r"60, 64–67",
         teach=r"We still need a way to sign a digest. A **one-time signature** (OTS) promises security for one signing request per key.",
         q=r"Which action exceeds that promise?",
         choices=[
             (r"Several people verify one signature.", r"Verification uses only public information. Anyone can repeat it."),
             (r"Alice signs again with the same key.", None),
             (r"Alice signs once with a fresh key.", r"A genuinely fresh key has its own one-use allowance.")],
         a=[
             r"A **one-time** restriction applies to signing. Any number of people can verify Alice’s signature without receiving another signature from her.",
             r"Alice might be able to sign a second message and produce a signature that verifies. The issue is that an observer now has more information than the security proof allowed.",
             r"Even with only one signing request, the time at which the adversary chooses the message matters. Can the adversary see the public key first?"]),

    dict(section=r"One signing request", title=r"Even one choice matters", pages=r"64–65",
         teach=r"The 1 in **EUF-1-CMA** allows one signing request per key. The attacker sees the public key first. In non-adaptive **EUF-1-naCMA**, the request comes first.",
         q=r"Which game lets the attacker read a random string from the key and request its signature?",
         choices=[
             (r"Only EUF-1-naCMA", r"In the non-adaptive game, the request must come before the key."),
             (r"Only EUF-1-CMA", None),
             (r"Both games", r"The non-adaptive attacker has to commit to the message before learning that string.")],
         a=[
             r"In the adaptive game the adversary can read the string before choosing its message. An attacker in the non-adaptive game might guess the same string by chance, but must submit the guess before seeing the key.",
             r"In either game the attacker then needs a valid signature on a **different message**. For several non-adaptive requests, the attacker fixes the whole list before seeing the key."]),

    dict(section=r"One signing request", title=r"State the one-use game", pages=r"5, 64–65",
         oral=True,
         q=r"Describe the non-adaptive one-time forgery game in the order it happens. What makes a scheme secure in this game?",
         a=[
             r"The adversary knows the security parameter $k$. It submits a message $m$ before receiving the public key. The challenger generates a key pair and returns the public key $\mathsf{pk}$ and a signature $\sigma$ on $m$. The attacker offers message $u$ and signature $s$.",
             dict(flow=[(r"Challenger", r"Keeps secret key"), (r"Attacker", r"Chooses first")], steps=[(1, 0, r"Message $m$"), (0, 1, r"$\mathsf{pk},\sigma$"), (1, 0, r"Candidate $u,s$"), (0, 0, r"Checks freshness and validity")]),
             r"To win, the message must be fresh ($u\ne m$) and verification must accept ($\mathsf{Vfy}(\mathsf{pk},u,s)=1$). **EUF-1-naCMA security** requires every efficient randomized attacker’s chance of winning to be negligible in $k$. This probability includes the randomness of key generation, the adversary and the signing and verification algorithms."]),

    dict(section=r"One signing request", title=r"Hashing before the key", pages=r"21–26, 44–59, 65",
         oral=True,
         q=r"Suppose the base scheme is secure when all signing requests come before the public key. Can hash-then-sign keep this non-adaptive guarantee? How can we request digests before we see the key?",
         a=[
             r"Yes, if the hash family is collision-resistant. The timing rule restricts when the adversary sees the key. It does not prevent the reduction from selecting the hash function privately.",
             r"First the file adversary submits its entire list. The reduction independently chooses a hash function $H_t$, where $t$ is its public parameter. It computes the digest of each file and sends the complete list of digests to the base signer.",
             r"The base signer now returns its public key and the signatures. Only at this point does the reduction show the file adversary the public key, the parameter $t$ and the signatures.",
             r"The order is exactly the one required in the non-adaptive game. The same two cases still apply. A valid signature on a new digest is a base forgery. A new file with a previously signed digest gives a collision."]),

    dict(section=r"One signing request", title=r"Publishing a check", pages=r"67–72, 87–88",
         teach=r"Alice chooses two independent random strings. She publishes the result of applying a function to each. To sign the bit 0, she reveals the first string. To sign 1, she would reveal the second.",
         q=r"After seeing a signature on 0, what must still be difficult for an adversary?",
         choices=[
             (r"Recomputing the first result", r"Bob needs to do this efficiently to verify Alice’s signature."),
             (r"Reading the second result", r"Both results appear in the public key."),
             (r"Finding an input for the second result", None)],
         a=[
             r"A signature on 1 is valid if applying the function to it gives the second public value. Bob cannot check whether a proposed string is the exact one Alice chose. He can only check its output.",
             r"We therefore need a function that is easy to compute but makes it difficult to find **any** input with a specified output, when that output comes from a random secret. We call such a function a **one-way function**."]),

    dict(section=r"One-way functions", title=r"Which input counts?", pages=r"69–73",
         q=r"A function $f$ sends both 001 and 101 to 10. The challenger secretly chose 001 and gives you the output 10. Which string can you return as a valid input for that output?",
         choices=[
             (r"Either $001$ or $101$", None),
             (r"Only $001$", r"The challenger checks whether the proposed input produces the right output."),
             (r"Only the pair together", r"Producing a pair of different inputs with equal outputs is a collision challenge. Here a single input suffices.")],
         a=[
             r"Both strings work. An input $z$ is called a **preimage** of an output $y$ if $f(z)=y$. To **invert** a function on a given output means to find one such input. The original input need not be unique.",
             r"In the collision game you choose two different inputs and must show that their outputs agree. In the inversion game the challenger specifies the output, and you need only one input. How the challenger chooses the output affects the probabilities in this game."]),

    dict(section=r"One-way functions", title=r"How to sample a target", pages=r"69–73",
         teach=r"Alice chooses a two-bit string $x$ uniformly, so each of the four possible strings is equally likely. The function $f$ maps three strings to 00 and one to 11. The challenger gives the adversary the result $y=f(x)$.",
         q=r"What is the probability that the adversary receives 00?",
         choices=[
             (r"One quarter of the time", r"That is the chance of the rarer output, $11$."),
             (r"Half the time", r"The two possible outputs are not equally likely. The game samples an input first."),
             (r"Three quarters of the time", None)],
         a=[
             r"Each input has probability $1/4$. Three different inputs produce 00, so the probability of receiving 00 is $3/4$.",
             r"The one-wayness experiment chooses the **input** uniformly and then computes the output, also called its **image**. Choosing between 00 and 11 with equal probability would give 00 only half the time. This difference is why the definition specifies exactly how the experiment samples its input."]),

    dict(section=r"One-way functions", title=r"State one-wayness", pages=r"69–77",
         oral=True,
         q=r"What two requirements make a public function $f$ one-way? Be precise about the attacker’s input, success test and chance of winning.",
         a=[
             r"First, the function must be efficient to compute. For an input string of bits, computing the output must take at most polynomial time in the length of that string.",
             r"Second, finding a preimage must be difficult in the following experiment. Choose an input $x$ uniformly from the strings of length $k$. Give the attacker the length written as $k$ ones ($1^k$) and the target $f(x)$. Call its answer $z$.",
             r"The attacker wins if $f(z)=f(x)$, even when $z$ differs from $x$. For every randomized polynomial-time attacker this chance must be negligible in $k$, counting the choice of $x$ and the attacker’s randomness.",
             r"A family version first generates public parameters describing the function and its allowed inputs. The attacker also sees those parameters."]),

    dict(section=r"One-way functions", title=r"A memorized solution", pages=r"17–20, 74–77",
         q=r"Why can the definition of one-wayness use a single function even though the definition of collision resistance uses a randomly chosen function?",
         a=[
             r"The difference is who specifies the output. A collision finder can choose both inputs. For a fixed hash function any one pair of colliding inputs would answer the same question every time.",
             r"In the one-wayness experiment the challenger supplies the output of a freshly chosen input. An answer remembered from a previous experiment only works when it produces the new target.",
             r"For example, suppose all inputs of length $k$ have different outputs. There are $2^k$ equally likely inputs, so one particular stored answer succeeds with probability $1/2^k$.",
             r"This example explains why storing one answer need not help. To establish one-wayness, we would still have to rule out every efficient method of finding a preimage."]),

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
             r"Three yes-or-no questions were enough to find a three-bit input. For longer strings, one question per bit would still be efficient **if** each question could be answered quickly. That last condition is the important one."]),

    dict(section=r"One-way functions", title=r"Why existence is open", pages=r"78–85",
         q=r"The class $\mathrm P$ contains yes-or-no problems we can solve in polynomial time. In $\mathrm{NP}$, every yes answer has a short certificate that we can check in polynomial time. Why would $\mathrm P=\mathrm{NP}$ rule out one-way functions?",
         a=[
             r"Ask whether any input of length $k$ starts with a given prefix and produces the target output. A proposed input serves as the certificate. We check its length and prefix, then evaluate the function and compare the result with the target.",
             r"Writing the length as $k$ ones makes the question at least as long as this proof. All three checks are efficient, so this question belongs to $\mathrm{NP}$.",
             r"If $\mathrm P=\mathrm{NP}$, we could answer this question in polynomial time for any prefix. The target came from a length-$k$ input, so at least one solution exists. Try appending zero. If no solution begins that way, append one. Repeating for $k$ bits finds a preimage efficiently.",
             r"This would contradict one-wayness. Proving that one-way functions exist would therefore also settle the open question of whether $\mathrm P$ differs from $\mathrm{NP}$. For Lamport signatures we **assume** a one-way function and prove what follows."]),

    dict(section=r"Lamport signatures", title=r"A key for each bit?", pages=r"87–88",
         teach=r"A **Lamport signature** uses two secret strings for each position in a message. One corresponds to the bit 0 and the other to the bit 1. Alice chooses all the strings independently at random.",
         q=r"How many secret strings does Alice generate for a three-bit message?",
         choices=[
             (r"Six, two per position", None),
             (r"Three, one per position", r"She reveals three to sign. Before knowing the message, she needs a choice for each possible bit in each position."),
             (r"Eight, one per possible message", r"There are eight possible messages, but the scheme shares the choices for each position.")],
         a=[
             r"Alice generates six secret strings. In the table, a column represents a position in the message and a row represents a possible bit value.",
             r"We write $x_{i,b}$ for the secret at position $i$ for bit value $b$. For example, $x_{2,0}$ is the secret Alice would use if the second bit were 0.",
             dict(table=[[r"Bit", r"1", r"2", r"3"], [r"0", r"$x_{1,0}$", r"$x_{2,0}$", r"$x_{3,0}$"], [r"1", r"$x_{1,1}$", r"$x_{2,1}$", r"$x_{3,1}$"]]),
             r"The table is Alice’s secret key. To make the public key, Alice applies the one-way function $f$ to each entry. She publishes the results $y_{i,b}=f(x_{i,b})$ in the same positions in a second table."]),

    dict(section=r"Lamport signatures", title=r"Signing 101", pages=r"89–91",
         q=r"Alice signs the three-bit message 101. The notation $x_{i,b}$ means the secret string for position $i$ and bit value $b$. Which three strings form her signature?",
         choices=[
             (r"$x_{1,1},\ x_{2,1},\ x_{3,1}$", r"The middle bit is zero, so the middle choice must come from row zero."),
             (r"$x_{1,0},\ x_{2,1},\ x_{3,0}$", r"These are the three secrets for the opposite message, $010$."),
             (r"$x_{1,1},\ x_{2,0},\ x_{3,1}$", None)],
         a=[
             r"Alice reads the bits from left to right. The first bit is 1, so she takes the entry in column 1, row 1. The middle bit is 0, so she takes the entry in column 2, row 0. The final bit is 1, so she takes the entry in column 3, row 1.",
             r"Her signature consists of these three secret strings in order. Bob already knows the corresponding outputs of the one-way function. He will use those outputs to check the strings Alice sends."]),

    dict(section=r"Lamport signatures", title=r"Check the middle bit", pages=r"92–94",
         q=r"Alice signs 101. Let $z$ be the second string in her signature. Her public key contains the outputs $y_{i,b}$ for position $i$ and bit $b$. Which comparison should Bob make using the one-way function $f$?",
         choices=[
             (r"$f(z)=y_{2,0}$", None),
             (r"$z=y_{2,0}$", r"Alice’s public key contains the output of the function at that position. Bob must first apply it to the supplied string."),
             (r"$f(z)=y_{2,1}$", r"That tests a one in position two. The actual bit there is zero.")],
         a=[
             r"This table is **Alice’s public key**. Bob uses it to check her signature. Each entry is an output of $f$. The second bit of 101 is 0, so Bob compares $f(z)$ with the entry in column 2, row 0.",
             dict(table=[[r"Bit", r"1", r"2", r"3"], [r"0", r"$y_{1,0}$", r"**$y_{2,0}$**", r"$y_{3,0}$"], [r"1", r"$y_{1,1}$", r"$y_{2,1}$", r"$y_{3,1}$"]]),
             r"He repeats this check for each position and accepts only when every result agrees. Changing a bit of the message changes which public entry Bob uses in that column."]),

    dict(section=r"Lamport signatures", title=r"Give the three algorithms", pages=r"87–94",
         oral=True,
         q=r"Describe Lamport key generation, signing and verification for an $n$-bit message. Why does every honest signature pass?",
         a=[
             r"For **key generation**, Alice chooses two independent random strings per position. Each string has length $k$, the security parameter, and all strings of that length are equally likely. Write $x_{i,b}$ for the secret at position $i$ and bit $b$. Keep all $2n$ inputs and publish their images $y_{i,b}=f(x_{i,b})$ under the one-way function $f$.",
             r"To **sign**, Alice reads the message in order. If the bit at position $i$ is $m_i$, reveal the corresponding secret $x_{i,m_i}$. The signature contains $n$ strings of $k$ bits each.",
             r"To **verify**, Bob takes the supplied string $z_i$ at each position $i$ and checks $f(z_i)=y_{i,m_i}$. He accepts only if every check passes. An honest signer sends exactly the input used to make each selected cell."]),

    dict(section=r"Lamport signatures", title=r"A second signature", pages=r"64, 87–94",
         q=r"Alice uses the same Lamport key for 101 and 010. How many of the six secret entries have now been disclosed? Why does the one-time security guarantee no longer apply?",
         a=[
             r"Every position has a 0 in one message and a 1 in the other. The signatures therefore disclose both secret strings for each of the three positions.",
             dict(table=[[r"Position", r"1", r"2", r"3"], [r"First message", r"1", r"0", r"1"], [r"Second message", r"0", r"1", r"0"]]),
             r"After one signature, each column still has one entry that Alice has never disclosed. After these two signatures she has disclosed all six entries of the signing key. The security definition allows only one signing request under this key."]),

    dict(section=r"The Lamport proof", title=r"What a forgery reveals", pages=r"95–102, 106–107",
         q=r"An attacker requests a Lamport signature on $101$ and returns a valid one on $111$. In which position must the second signature pass a check against a previously unused public cell?",
         choices=[
             (r"The first", r"Both messages start with one, so the first reply already works there."),
             (r"The middle", None),
             (r"The last", r"Both messages end in one. The last check uses the same public cell.")],
         a=[
             r"Only the middle bit changes. Alice signed a 0 there, so her signature included a secret for row 0 of column 2. The signature on 111 must pass the check for row 1 of that column.",
             r"The proof uses this observation to relate a forgery to the one-wayness assumption. An **inverter** is a program that receives an output of a function and tries to find a preimage. The unused entry provides a place for the inverter’s target output.",
             r"The difficulty is that the public key must be ready before the adversary produces a forgery. The proof cannot know in advance which position will change."]),

    dict(section=r"The Lamport proof", title=r"Where to put the target", pages=r"98–105",
         teach=r"The non-adaptive adversary requests a signature on 101 before seeing the key. An inverter must supply that signature. It knows a target output $y$ of the one-way function but does not know an input that produces $y$.",
         q=r"The inverter chooses column 2. Which entry can contain the target output $y$ while still letting the inverter sign 101?",
         choices=[
             (r"In both rows of column two", r"Then either bit would require a preimage of the target."),
             (r"In row zero of column two", r"The request has a zero in the middle. Signing it would require the very preimage we are trying to find."),
             (r"In row one of column two", None)],
         a=[
             r"The second bit of 101 is 0. The inverter needs the secret for row 0 in column 2 to answer the request. It can therefore put the target output in row 1 of that column and generate all other entries normally.",
             r"For a general message, the inverter chooses a position $i$ uniformly at random. If $m_i$ is the bit at that position, the other bit is $1-m_i$. That is the row in which the inverter places the target $y$."]),

    dict(section=r"The Lamport proof", title=r"Can the forger tell?", pages=r"69–73, 103–105",
         q=r"The inverter places the target output in a randomly selected column of the public key. Why can the adversary learn nothing about the choice of column from the key and the requested signature?",
         a=[
             r"Let $k$ be the security parameter. Each public entry normally comes from applying the function $f$ to a string chosen uniformly and independently from all $k$-bit strings. The challenger produces the target output in exactly the same way. Even if some outputs are more common than others, their probabilities are the same in both procedures.",
             r"The requested signature reveals one input per column. In every column the revealed input corresponds to the requested bit. The target is always in the other row.",
             r"Consequently the public key and signature have the same joint distribution for every choice of column. For any particular key and signature, the probability of seeing that pair is the same whichever column was chosen."]),

    dict(section=r"The Lamport proof", title=r"Draw the reduction", pages=r"98–107",
         oral=True,
         q=r"Draw the security proof for non-adaptive Lamport signatures. Where does the reduction place the output it receives, and why is a changed bit at that position useful?",
         hint=r"Which of the two secret strings in a column does the requested signature leave undisclosed?",
         a=[
             r"The challenger sends a target $y$ produced by the one-way function $f$. The forger chooses message $m$ before seeing the key. At a random position $i$, the reduction puts $y$ opposite the requested bit. Call the eventual forgery’s string at that position $z_i$.",
             dict(flow=[(r"Challenge", r"Target"), (r"Reduction", r"Simulates"), (r"Forger", r"One request")], steps=[(0, 1, r"$y$"), (2, 1, r"$m$"), (1, 1, r"Places $y$"), (1, 2, r"Public key and signature"), (2, 1, r"Fresh message and signature"), (1, 0, r"String $z_i$")]),
             r"If bit $i$ changes, verification uses the entry containing $y$. For the signature to be accepted, its string $z_i$ must satisfy $f(z_i)=y$. This is precisely the condition for a valid preimage."]),

    dict(section=r"The Lamport proof", title=r"A lucky column", pages=r"106–108",
         q=r"Alice signs 101 and an adversary produces a valid signature on 000. The proof chose one of the three columns uniformly and kept that choice hidden. What is the probability that the bit in that column changed?",
         choices=[
             (r"$2/3$", None),
             (r"$1/2$", r"The row was determined by the requested bit. Only the column was guessed."),
             (r"$1/3$", r"That would be the chance of hitting one particular column. Either changed column works.")],
         a=[
             r"Compare the two messages position by position. The first bit changes from 1 to 0, the middle bit stays 0, and the last bit changes from 1 to 0. Two of the three equally likely columns therefore contain a change. The probability is $2/3$.",
             r"A fresh message of length $n$ must differ from the requested message in at least one position. Since the choice of column is hidden, the chance of selecting a changed position is **at least** $1/n$. It is larger when several bits change."]),

    dict(section=r"The Lamport proof", title=r"State the security result", pages=r"95–97, 105–108",
         oral=True,
         q=r"Suppose an efficient non-adaptive one-time forger wins with probability $p$ on $n$-bit messages. What success probability can you guarantee for the inverter, and what security follows?",
         a=[
             r"The probability of a valid forgery is $p$. Given a valid forgery, the hidden column is still equally likely to be any of the $n$ positions. At least one bit changes, so the conditional probability of choosing a changed position is at least $1/n$. Multiplying gives a success probability of at least $p/n$ for the inverter. For three bits and a one-in-ten forgery chance, that gives at least one in thirty.",
             r"Write $b$ for the inverter’s chance. Multiplying $b\ge p/n$ by $n$ gives $p\le n b$. The inverter runs the forger once with efficient extra work, so one-wayness makes $b$ negligible.",
             r"Message length grows at most polynomially in security level $k$. Hence $n\le k^d$ eventually for some fixed positive integer $d$. Pick any positive integer $c$. Since $b$ is negligible, its bound holds in particular for the power $c+d$. Eventually $b<1/k^{c+d}$, giving",
             r"$$p\le n b < \frac{k^d}{k^{c+d}}=\frac{1}{k^c}.$$",
             r"So $p$ is negligible. This proves **EUF-1-naCMA** security for Lamport when the attacker requests one message before seeing the key."]),
]
