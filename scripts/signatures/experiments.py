"""Small worked examples. Each state includes a result and the reason it changes."""
from html import escape

def experiment(name, question, labels, states, start=0):
    assert len(labels) == len(states) and 0 <= start < len(states)
    buttons = ''.join(f'<button type="button" aria-pressed="{str(i == start).lower()}">{escape(v)}</button>' for i,v in enumerate(labels))
    panels = ''.join(f'<div class="state"{"" if i == start else " hidden"}>{v}</div>' for i,v in enumerate(states))
    return f'''<figure class="lab" data-experiment="{name}"><strong>{question}</strong>
<div class="lab-controls" role="group" aria-label="{escape(name)}">{buttons}</div>
<div class="states" aria-live="polite" aria-atomic="true">{panels}</div></figure>'''

def freshness():
    def attempt(m,valid):
        fresh = m != "7"
        checks = ''.join(f'<span class="{"yes" if flag else "no"}">{"✓" if flag else "×"} {test}</span>'
                         for flag,test in [(valid,"Valid signature"),(fresh,"New message")])
        why = ("The challenger already signed 7. Sending the same pair again is a replay." if not fresh else
               "The message is new, but a rejected signature earns no win." if not valid else
               "The verifier accepts a signature for 8, which the challenger never signed. Both conditions hold.")
        return f'<div class="checks">{checks}</div><p><strong>{"Win" if valid and fresh else "No win"}.</strong> {why}</p>'
    return experiment("Forgery game", "Only update 7 was signed. Which submission wins?",
                      ["7 · valid", "8 · invalid", "8 · valid"],[attempt("7",True),attempt("8",False),attempt("8",True)])

def lamport():
    def grid(bits):
        s = '<table class="matrix"><thead><tr><th>Bit</th><th>1st</th><th>2nd</th><th>3rd</th></tr></thead><tbody>'
        for b in "01":
            s += '<tr><th scope="row">'+b+'</th>'
            for i,bit in enumerate(bits,1):
                attr = ' class="seen"' if bit == b else ''
                s += f'<td{attr}>$x_{{{i},{b}}}$</td>'
            s += '</tr>'
        diff = [str(i) for i,(l,r) in enumerate(zip("101",bits),1) if l != r]
        msg = ("This is the original signature. All three required secrets are already visible." if not diff else
               ("You need a new secret in column "+diff[0]+"." if len(diff)==1 else "You need new secrets in columns "+", ".join(diff)+".")+
               " The signature on 101 never revealed "+("it." if len(diff)==1 else "them."))
        return s+'</tbody></table><p>'+msg+'</p>'
    options = ["101","111","001","010"]
    return experiment("Lamport secrets", "Which secrets would the chosen message reveal? Look at the shaded cells.", options,[grid(b) for b in options])

def dlog():
    def check(s):
        residue = (1+2*s)%5
        v = (3*pow(9,s,11))%11
        assert v == pow(3,residue,11)
        reason = "The verifier gets 4, the required public value." if v == 4 else "The verifier needs 4. This candidate fails."
        return (rf'<div class="equation">$3^1\cdot9^{s}\bmod 11={v}$</div>'
                rf'<p><strong>{"Accept" if v==4 else "Reject"}.</strong> {reason} The exponent of $3$ is $1+2\cdot{s}$, which leaves {residue} modulo $5$.</p>')
    return experiment("DLog verification","The message is 1. Which signature makes the public check pass?",
                      list('01234'),[check(s) for s in range(5)],4)

def certificates():
    return experiment("Key in a forgery",r"Only keys $u_1,u_2$ were certified. Which key appears in the forgery?",
            ["First key","Second key","New key"],[
            r'<p><strong>One-time forgery.</strong> The certificate for $u_1$ could be copied, but the new message needed its own valid signature under $u_1$. </p>',
            r'<p><strong>One-time forgery.</strong> The certificate for $u_2$ is old. A valid signature on the fresh message under $u_2$ is the forgery.</p>',
            r'<p><strong>Certificate forgery.</strong> The long-term signer never certified this third key. A valid certificate on it is the forgery.</p>'])

def merkle():
    def tree(i):
        other = (i-1)^1
        left = i<=2
        def node(name,style):
            return f'<span class="{style}">{name}</span>'
        leaves = ''.join(node(rf'$h_{j+1}$','seen' if j==i-1 else 'sent' if j==other else '') for j in range(4))
        parents = node('$L$','seen' if left else 'sent') + node('$R$','sent' if left else 'seen')
        sib = other+1
        pair = 'L' if left else 'R'
        far = 'R' if left else 'L'
        x,y = sorted([i,sib])
        return rf'''<div class="tree">
<div>{node('Root','seen')}</div>
<svg viewBox="0 0 240 17" aria-hidden="true"><path d="M60 17L120 0 180 17"/></svg>
<div>{parents}</div>
<svg viewBox="0 0 240 17" aria-hidden="true"><path d="M30 17L60 0 90 17M150 17L180 0 210 17"/></svg>
<div>{leaves}</div></div>
<p>Send the <b class="sent">siblings</b> $h_{sib}$ and ${far}$. Compute ${pair}=H(h_{x}\parallel h_{y})$, then $H(L\parallel R)$. Compare the result with the trusted root.</p>'''
    return experiment("Merkle path", r"Choose leaf $i$ with hash $h_i$. Here $L,R$ are the left and right parents, $H$ hashes and $\parallel$ joins values in order.",
                      ['1','2','3','4'], [tree(i) for i in range(1,5)], 2)

def fdh():
    base = r'''<table class="matrix"><thead><tr><th>Message</th><th>Hash</th><th>Root</th></tr></thead>
<tbody><tr class="{}"><td>blue</td><td>9</td><td>4</td></tr>
<tr class="{}"><td>red</td><td>13</td><td>{}</td></tr></tbody></table>'''
    return experiment("Simulated RSA requests",r"Try each request from the same starting table.",
        ['Sign blue','Sign red','Forge red'], [
          base.format('seen','','?')+r'<p><strong>Return 4.</strong> The reduction chose 4 first, so it knows a signature. Indeed $4^3=64$ leaves $9$ modulo $55$.</p>',
          base.format('','sent','?')+r'<p><strong>Abort this run.</strong> Red holds the challenge 13. The reduction has no stored root for it. It guessed the wrong message to leave unsigned.</p>',
          base.format('','seen','7')+r'<p><strong>Extract 7.</strong> Suppose the forger supplies 7 for unsigned red. Its cube is 343, which leaves 13 modulo 55. The forgery solves the challenge.</p>'])

def signing_access():
    rows = [
        ('No', 'No', 'Eve sees the public key. She can check guesses, but she gets no signatures from Alice.'),
        ('Yes', 'No', 'Eve can ask for both planned files. She must send the whole list before seeing the public key or any signature.'),
        ('Yes', 'Yes', 'Eve can still request both files. She can also wait for the public key and use it to pick a file, or wait for the first reply before choosing the second.'),
    ]
    def compare(first,second,why):
        return f'''<table class="matrix"><thead><tr><th>Fixed list</th><th>Choose after key</th></tr></thead>
<tbody><tr><td class="{'sent' if first=='No' else 'seen'}">{first}</td>
<td class="{'sent' if second=='No' else 'seen'}">{second}</td></tr></tbody></table><p>{why}</p>'''
    return experiment("Signing access", "Keep the goal fixed. When can Eve request signatures?",
                      ['NMA','naCMA','CMA'], [compare(*v) for v in rows])

def digest_cases():
    def case(d):
        note = ("No request used this digest. The signature on it wins the base game." if d=='10' else
                "The "+("first" if d=='01' else "second")+" file and the new file give the same digest. This pair wins the collision game.")
        return f'''<table class="matrix"><thead><tr><th>First</th><th>Second</th><th>New file</th></tr></thead>
<tbody><tr><td class="{'seen' if d=='01' else ''}">01</td><td class="{'seen' if d=='11' else ''}">11</td>
<td class="{'sent' if d=='10' else 'seen'}">{d}</td></tr></tbody></table><p>{note}</p>'''
    options = ['01','11','10']
    return experiment("Digest comparison","A new file passes verification. Pick its digest and find any match.",
                      options, [case(d) for d in options])

def division():
    def trial(s):
        residue = (2*s)%5
        note = {1:'This makes 1, so you found the inverse of 2. Multiply that inverse by the desired result, 3, to solve the question.',
                3:'This makes 3, the value we wanted. You found the solution to the equation.'}.get(residue,
                'This makes neither 1 nor 3. Try another multiplier.')
        return (rf'<div class="equation">$2\cdot{s}\bmod 5={residue}$</div>'
                rf'<p>{note}</p>')
    return experiment("Division modulo five",r"Choose a multiplier $s$. Which one gives 1 and which one gives 3?",
                      list('01234'),[trial(s) for s in range(5)],3)

def guessing_cost():
    def trial(q):
        return (rf'<div class="equation">$\frac{{1}}{{5}}\cdot\frac{{1}}{{{q}}}=\frac{{1}}{{{5*q}}}$</div>'
                f'<p>In {5*q} runs, expect {q} forgeries and one correct guess among those wins.</p>')
    options = [2,5,10,100]
    return experiment("Guessing a hash request","How many positions could hold the target?",
                      [str(q) for q in options],[trial(q) for q in options],2)

def recover_salt():
    def decode(bits):
        salt = format(int(bits,2) ^ 0b011,'03b')
        def row(label,value):
            return '<tr><th scope="row">'+label+'</th>'+''.join(f'<td class="{"seen" if i>0 else ""}">{b}</td>' for i,b in enumerate(value))+'</tr>'
        grid = row('Stored',bits)+row('Mask','011')+row('Salt',salt)
        return (f'<table class="matrix"><tbody>{grid}</tbody></table>'
                f'<p>The blue columns flip because the mask has a 1 there. Bob gets {salt}. He still needs to check the hash of the message joined to that salt.</p>')
    values = ['110','111','010']
    return experiment("Unmask a salt", "Choose three stored bits. The mask stays 011. What salt does Bob recover?",
                      values, [decode(bits) for bits in values])

def ghr_product():
    primes = [3,7,13]
    total = 3*7*13
    target = pow(2,total,55)
    def sign(e):
        exponent = total//e
        answer = pow(2,exponent,55)
        a,b = [j for j in primes if j!=e]
        assert pow(answer,e,55)==target
        return (rf'<div class="equation">${a}\cdot {b}={exponent}$</div>'
                rf'<p>Leave out {e}. The signature is $2^{{{exponent}}}\bmod 55={answer}$. Bob checks ${answer}^{{{e}}}\bmod 55={target}$. Raising to {e} restores the missing factor in the exponent.</p>')
    return experiment("GHR exponent product",
        rf"The three hashes are 3, 7 and 13. Their product is {total}. The target is $2^{{{total}}}\bmod 55={target}$. Which hash belongs to the message being signed?",
        [str(p) for p in primes], [sign(p) for p in primes],1)

def chameleon():
    def adapt(m):
        r = (4+(1-m)*3)%5
        assert (pow(3,m,11)*pow(9,r,11))%11 == 4
        return (rf'<div class="equation">$3^{m}\cdot 9^{r}\bmod 11=4$</div>'
                rf'<p>For message {m} the key holder uses extra input {r}. The exponent ${m}+2\cdot {r}={m+2*r}$ leaves 4 modulo 5, so the hash stays at 4.</p>')
    return experiment("Keep a chameleon digest",r"Choose the message $m$. Watch the extra input $r$ change while the hash stays fixed.",
                      list('01234'), [adapt(m) for m in range(5)],1)

def offer():
    def view(known,why):
        return f'<div class="equation">{known}</div><p>{why}</p>'
    return experiment("A private offer", "Alice offered 100. Bob shows a valid offer for 90 to a rival. Whose view do you want to see?",
        ["Alice","Bob","Rival"],[
        view("Sent 100","Alice knows the price she chose. The signature covers a hash that Bob can keep fixed even when he changes the price."),
        view("Received 100 · Showed 90","Bob remembers receiving 100. He used his secret trapdoor to adjust the extra input so that 90 gives the same hash."),
        view("Sees 90 · Check passes","The rival can verify what Bob presents. The signature alone cannot establish whether Alice chose 90 or Bob adapted another offer.")],2)

def pair_game():
    def result(ordinary,strong,why):
        def check(name,win):
            return f'<span class="{"yes" if win else "no"}">{name}<br>{"Win" if win else "No win"}</span>'
        return '<div class="checks">'+check("EUF",ordinary)+check("sEUF",strong)+'</div><p>'+why+'</p>'
    return experiment("A second signature",
        "Alice issued only update 7 with signature Blue. Suppose all three pairs verify. Which game counts each pair?",
        ['7 · Blue','7 · Gold','8 · Blue'],[
        result(False,False,"This is a replay. The challenger already returned this exact pair."),
        result(False,True,"The update is still 7. A different valid signature gives a new pair, so only the strong game counts it."),
        result(True,True,"Alice never signed update 8. A valid signature on it gives both a new message and a new pair.")])

def proof_cases():
    return experiment("Compare with previous signatures",
        r"Choose what the verifier sees in a winning forgery. Which part of the proof applies?",
        ["New digest","New input, old digest","Old input"],[
        r'<p><strong>Base signature.</strong> The digest $d$ was never submitted to the base signer. An accepted signature on it is an ordinary forgery.</p>',
        r'<p><strong>Outer collision.</strong> The outer hash $F$ receives a new pair $(w,r_F)$ but returns a digest it returned before. The two inputs witness the collision.</p>',
        r'<p><strong>Inner collision.</strong> The entire outer input repeats, so both $w$ and $r_F$ match a previous reply. The forgery is a new pair, so something entering the inner hash $H$ changed. Two different inputs gave $w$.</p>'])

def pairing_check():
    def verify(s):
        ok = s==6
        relation = '=' if ok else r'\ne'
        return (rf'<div class="equation">$e(g,g)^{s} {relation} e(g,g)^{{2\cdot 3}}$</div>'
                rf'<p><strong>{"Accept" if ok else "Reject"}.</strong> The signature gives exponent {s}. The hash and public key give 6. The powers match only when the exponents agree modulo 7.</p>')
    return experiment("BLS pairing check",
        r"Choose the signature exponent $s$ in $g^s$. The hash is $g^2$, the public key contains $g^3$ and the group has order 7.",
        list('0123456'), [verify(s) for s in range(7)],6)

def pairing_count():
    def counts(n):
        return f'''<table class="matrix"><thead><tr><th>Check</th><th>Signatures sent</th><th>Pairings</th></tr></thead><tbody>
<tr><th scope="row">Separate</th><td>{n}</td><td>{2*n}</td></tr>
<tr><th scope="row">Aggregate</th><td>1</td><td>{n+1}</td></tr>
<tr><th scope="row">Batch</th><td>{n}</td><td>2</td></tr></tbody></table>
<p>Aggregation here combines different signers on distinct messages. The batch row uses one key for all messages and checks a single product. Only separate checks give an individual verdict for each signature.</p>'''
    values=[2,4,10,100]
    return experiment("Pairing counts",r"How many messages need checking? Compare just the pairing operations.",
                      [str(v) for v in values], [counts(v) for v in values],1)

LABS = {
    1: {"Reading both halves": signing_access, "Fresh or replayed?": freshness},
    2: {"Which case applies?": digest_cases, "Signing 101": lamport},
    3: {"How to divide": division, "Sign a number": dlog},
    4: {"Two ways to forge": certificates, "The four-leaf path": merkle},
    5: {"Signing without the key": fdh, "The cost of guessing": guessing_cost},
    6: {"Recover the salt": recover_salt, "Leave one prime out": ghr_product},
    7: {"Keep the same hash": chameleon, "Can Bob prove the price?": offer},
    8: {"Which game counts it?": pair_game, "Three possible cases": proof_cases},
    9: {"A seven-element check": pairing_check, "Count the pairings": pairing_count},
}
