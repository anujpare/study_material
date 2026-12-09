"""Actual HS2025 endterm applications for the Approximate DP reader.

These seven cards are appended after the 23 lecture cards.  Privacy uses delta;
accuracy failure uses beta.  In the learning application n remains the number
of raw records, while t is the number of derived hypothesis labels.
"""


def append_cards(card, statement, check, stable_histogram_lab):
    """Append cards 24–30 using the reader's shared authoring helpers."""

    card('sparse-histogram-problem',
         'How do we count categories we cannot list?',
         'Exam · Count a huge domain', r'''
<p>The survey now records a whole answer profile per student. Let \(D\in\mathcal X^n\), where \(\mathcal X=\{1,\ldots,d\}\) indexes the possible profiles, and let \(c_i\) count profile \(i\). There may be \(d=2^n\) possible profiles, but the students occupy <strong>at most \(n\) bins</strong>.</p>
<p>The usual Laplace histogram perturbs every bin, including empty ones, so listing its output can be enormous. Could a mechanism \(M\) perturb only occupied bins and publish their labels?</p>
<p>Suppose profile \(i\) occurs once in \(D\) and never in a neighbor \(D'\). Let \(S\) be the event that the release contains profile \(i\). Publishing every occupied label gives</p>
\[\begin{gathered}
\Pr[M(D)\in S]=1,\\
\Pr[M(D')\in S]=0.
\end{gathered}\]
<p>Pure DP cannot permit any positive probability against zero. Approximate DP permits at most \(\delta\). The repair is to <strong>release rare bins only with very small probability</strong>, using a threshold. Frequent profiles can still survive.</p>
''', ('E Q2(b.1), pp. 3–4',),
         ('sparse histogram', 'data-dependent support', 'rare-bin disclosure'),
         ('why-selection-needs-log-k',))

    card('stable-histogram-rule',
         'Noise occupied bins, then suppress small results.',
         'Exam · Count a huge domain', r'''
<p><strong>StableHistogram</strong> makes that repair explicit. For privacy parameters \(\varepsilon>0\) and \(0<\delta<1\), set the noise scale \(b\) and release threshold \(\tau\) to</p>
\[b=\frac{2}{\varepsilon},\qquad
\tau=1+b\ln\frac{2}{\delta}.\]
<p>For each occupied bin \(c_i>0\), independently draw \(Z_i\sim\operatorname{Lap}(0,b)\) and compute \(u_i=c_i+Z_i\). The released count is</p>
\[\widehat c_i=
\begin{cases}
u_i & c_i>0,\ u_i\ge\tau,\\
0 & \text{otherwise.}
\end{cases}\]
<p>An empty bin receives <strong>no noise</strong> and remains zero. Store only surviving label–count pairs, so the output has at most \(n\) entries even when \(d\) is enormous.</p>
''' + stable_histogram_lab() + r'''
<p>The threshold is measured above a singleton count of \(1\). Its survival probability will determine the additive privacy allowance; larger counts are more likely to survive.</p>
''', ('E Q2(b.1–b.3), pp. 3–4',),
         ('stable histogram algorithm', 'threshold calibration', 'sparse output'),
         ('sparse-histogram-problem',))

    card('stable-histogram-privacy',
         'Prove privacy by separating two kinds of changed bin.',
         'Exam · Count a huge domain', r'''
<p>Fix neighbors \(D\sim D'\). Replacing one student changes at most two counts, each by one. Consider one affected bin.</p>
<p><strong>Both counts positive.</strong> Their difference is \(1\), so Laplace scale \(b=2/\varepsilon\) gives \(\varepsilon/2\)-DP. Applying the same threshold is post-processing.</p>
<p><strong>Zero versus one.</strong> Call the corresponding outputs \(V_0,V_1\). The first is always zero. The second is nonzero only when its noise \(Z\sim\operatorname{Lap}(0,b)\) exceeds \(\tau-1\). The one-sided Laplace tail gives</p>
\[\begin{aligned}
p&=\Pr[Z\ge\tau-1]\\
 &=\tfrac12 e^{-(\tau-1)/b}\\
 &=\delta/4\le\delta/2.
\end{aligned}\]
<p>Place both outputs in the same experiment. They agree at zero except on this rare event. Membership in <em>any</em> set \(S\subseteq\mathbb R\) can differ only there, so</p>
\[\begin{gathered}
\big|\Pr[V_1\in S]-\Pr[V_0\in S]\big|\\
\le p\le\delta/2.
\end{gathered}\]
<p>The absolute value covers both directions. Each changed bin therefore obeys \((\varepsilon/2,\delta/2)\)-DP. Compose the two affected bins; the remaining independent bins have identical distributions. The full release is <strong>\((\varepsilon,\delta)\)-DP</strong>.</p>
''', ('E Q2(b.2–b.4), pp. 4–5',),
         ('positive-bin privacy', 'singleton coupling', 'all output events', 'two-bin composition'),
         ('stable-histogram-rule',))

    card('noise-and-deletion',
         'Error comes from either noise or deletion.',
         'Exam · Count a huge domain', r'''
<p>Privacy is established. Now compare the released count vector \(\widehat{\boldsymbol c}\) with the true vector \(\boldsymbol c\). Suppose every drawn noise satisfies \(|Z_i|\le r\), where \(r>0\) is a noise bound we will choose next.</p>
<p><strong>A retained bin</strong> contains its noisy count. Subtracting the true count leaves exactly the noise:</p>
\[|\widehat c_i-c_i|=|Z_i|\le r.\]
<p><strong>A deleted positive bin</strong> outputs zero because \(c_i+Z_i<\tau\). Subtract \(Z_i\), then use \(-Z_i\le|Z_i|\le r\):</p>
\[c_i<\tau-Z_i\le\tau+r.\]
<p>Its error is precisely \(c_i\), so this also bounds the loss from deletion. Originally empty bins remain exactly correct. Combining all three cases gives</p>
\[\max_i|\widehat c_i-c_i|\le\tau+r.\]
<p>This is an error bound, not an unbiasedness claim. Centered noise gives \(\mathbb E[c_i+Z_i]=c_i\). Thresholding changes which values survive, so generally \(\mathbb E[\widehat c_i]\ne c_i\). The exam’s unbiasedness question concerns the <em>unthresholded</em> Laplace histogram.</p>
''', ('E Q2(b.5), p. 5', 'E Q2(c.2), p. 5'),
         ('retained-bin error', 'deleted-bin error', 'threshold bias'),
         ('stable-histogram-privacy',))

    card('histogram-error-bound',
         'Choose a noise bound that covers every occupied bin.',
         'Exam · Count a huge domain', r'''
<p>There are at most \(n\) noises. Their Laplace tails and a union bound give the chance that <em>any</em> exceeds \(r\). To make this at most an accuracy failure probability \(0<\beta<1\), divide by \(n\), then take logarithms:</p>
\[\begin{gathered}
\Pr[\exists i:|Z_i|>r]\le ne^{-r/b},\\
e^{-r/b}=\beta/n,\\
-r/b=\ln(\beta/n),\\
r=b\ln(n/\beta).
\end{gathered}\]
<p>For the exam choose \(n\ge2\) and \(\beta=1/n\). Substituting \(b=2/\varepsilon\) gives</p>
\[\begin{aligned}
r&=\frac{2}{\varepsilon}\ln(n^2)\\
 &=\frac{4\ln n}{\varepsilon}.
\end{aligned}\]
<p>Write \(B=\ln(2/\delta)/\varepsilon\). The assumptions \(\delta\le1/n\) and \(\varepsilon\le\ln(2/\delta)\) imply \(\ln n\le\ln(2/\delta)\) and \(1\le B\), respectively. Therefore</p>
\[\begin{aligned}
r&\le4B,\\
\tau&=1+2B\le3B,\\
\tau+r&\le7B.
\end{aligned}\]
<p>Thus every released count has error at most \(7\ln(2/\delta)/\varepsilon\), with probability at least \(1-1/n\). The privacy parameter \(\delta\) and accuracy failure \(\beta\) play different roles.</p>
''', ('E Q2(b.5), p. 5',),
         ('Laplace union bound', 'accuracy failure parameter', 'seven-constant histogram error'),
         ('noise-and-deletion',))

    card('private-learning-from-blocks',
         'Let independently trained models vote.',
         'Exam · Privately recover a stable model', r'''
<p>The histogram’s categories can also be prediction rules. Let a deterministic learner \(A\) turn \(m\) training examples into a hypothesis \(h\in\mathcal H\), meaning a prediction rule.</p>
''' + statement('Exam definition · Super-stable learning', r'''
<p>For a distribution \(P\) of labeled examples, some fixed hypothesis \(h^\ast\) must satisfy</p>
\[\Pr_{S\sim P^m}[A(S)=h^\ast]\ge\tfrac34.\]
<p>The probability comes from independently sampling the training block \(S\), not from randomness in \(A\).</p>
''') + r'''
<p>Partition the \(n=tm\) records into \(t\) fixed, disjoint blocks of size \(m\), and train once per block:</p>
\[\begin{gathered}
D=S_1\Vert\cdots\Vert S_t,\\
h_j=A(S_j).
\end{gathered}\]
<p>Here \(j\) indexes the blocks and \(\Vert\) joins them. Run StableHistogram on the \(t\) hypothesis labels, then return the label with the largest released count. Use data-independent tie-breaking and a fixed default if none survives.</p>
<p>Replacing one raw record affects one block, so at most one \(h_j\) changes. The label lists are neighboring, making their histogram \((\varepsilon,\delta)\)-DP. Selecting its largest count is post-processing, so the <strong>whole learner has the same privacy guarantee</strong>.</p>
''', ('E Q2(d.1), p. 7',),
         ('super-stable learner definition', 'fixed partition', 'neighbor-preserving preprocessing', 'private model selection'),
         ('histogram-error-bound',))

    card('winning-gap',
         'A vote gap survives if the histogram error is smaller.',
         'Exam · Privately recover a stable model', r'''
<p>When \(D\sim P^n\), the disjoint blocks are independent. Each votes for \(h^\ast\) with probability at least \(3/4\). A Chernoff concentration bound says its count \(c_{h^\ast}\) rarely falls below \(0.7t\): for some constant \(a>0\),</p>
\[\begin{gathered}
\Pr[c_{h^\ast}<0.7t]\le e^{-at},\\
e^{-at}\le\beta
\quad\text{if }t\ge\frac{\ln(1/\beta)}{a}.
\end{gathered}\]
<p>On the complementary event, all other labels <em>together</em> receive at most \(0.3t\) votes. Hence every competitor does; no union bound over \(\mathcal H\) is needed.</p>
<p>There are only \(t\le n\) noises. Using the original dataset size \(n\), the previous calibration still gives simultaneous error</p>
\[\eta=\frac{7\ln(2/\delta)}{\varepsilon}\]
<p>with failure at most \(1/n\), under \(\delta\le1/n\) and \(\varepsilon\le\ln(2/\delta)\). The preferred label’s lower bound must beat every competitor’s upper bound:</p>
\[\begin{gathered}
0.7t-\eta>0.3t+\eta\\
\Longleftrightarrow\ 0.4t>2\eta\\
\Longleftrightarrow\ t>5\eta.
\end{gathered}\]
<p>With enough \(m\)-sized blocks to satisfy both requirements, the learner returns \(h^\ast\) with probability at least \(1-\beta-1/n\). Choosing \(\beta=1/n\) makes this tend to one.</p>
''', ('E Q2(d.2), pp. 7–8', 'E Q2(b.5), p. 5'),
         ('Chernoff vote concentration', 'collective competitor bound', 'winning gap', 'combined failure probabilities'),
         ('private-learning-from-blocks',))
