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

def seventh_power():
    assert pow(28,2,55)==14 and pow(28,4,55)==31 and pow(28,7,55)==52
    def step(eq,note):
        return f'<div class="equation">{eq}</div><p>{note}</p>'
    return experiment("Check a seventh power",
        "How can Bob check a seventh power without multiplying seven large numbers? Keep the remainder after each step.",
        ["Square","Fourth","Seventh"], [
        step(r"$28^2=14\cdot55+14$", "The square is 784. Subtract 14 copies of 55. The 14 left over is the number we square next."),
        step(r"$14^2=3\cdot55+31$", r"Squaring a square gives the fourth power. So $28^4$ leaves remainder 31, even though we only had to square 14."),
        step(r"$31\cdot14\cdot28\bmod55=52$",r"Multiplying powers adds their exponents. Since $4+2+1=7$, use the remainders for those three powers. The result matches the public target.")])

def uniform_choices():
    def shifted(m):
        delta=((1-m)*3)%5
        if delta>2:
            delta-=5
        vals=[(i+delta)%5 for i in range(5)]
        assert sorted(vals)==list(range(5)) and all((1+2*i)%5==(m+2*v)%5 for i,v in enumerate(vals))
        rows=''.join(f'<tr><th scope="row">{title}</th>'+''.join(f'<td class="{"seen" if v==0 else ""}">{v}</td>' for v in ns)+'</tr>'
                     for title,ns in [('Old',range(5)),('New',vals)])
        action = 'Subtract 1' if delta==-1 else f'Add {delta}' if delta else 'Keep the old value'
        return (f'<table class="matrix"><tbody>{rows}</tbody></table><p>{action} in every column, working modulo 5. '
                f'The new row still contains one zero, highlighted in blue. Exactly one old choice, {vals.index(0)}, leads to it.</p>')
    msgs=[1,3,4]
    return experiment("Which choices stay equally likely?",
        "The old message is 1 and the secret exponent is 2. Choose the new message and follow the five possible random choices.",
        [str(m) for m in msgs],[shifted(m) for m in msgs],1)

def opening_roles():
    def show(inner,outer,note):
        return f'''<table class="matrix"><thead><tr><th>Inner hash</th><th>Outer hash</th></tr></thead>
<tbody><tr><td class="{'sent' if inner=='Adjust' else ''}">{inner}</td>
<td class="{'sent' if outer=='Adjust' else ''}">{outer}</td></tr></tbody></table><p>{note}</p>'''
    return experiment("Which opening changes?", "Who adjusts an opening for update 7?",
        ["Alice","Simulator","Bob"],[
        show("Adjust","Draw","Alice signs 42. She adjusts the inner opening to make update 7 joined to Blue give 12. The outer step still maps 12 to 42."),
        show("Draw","Adjust","The simulator signs 42 first. When the inner result is 12, it adjusts the outer opening so 12 gives 42 in place of the temporary input 30."),
        show("Read","Read","Bob receives both openings. He computes 12, then 42, then checks Blue on 42. He needs neither secret trapdoor.")])

def split_pairing():
    def grid(a,b):
        cell = r'<td class="seen">$T$</td>'
        rows = ('<tr>'+cell*b+'</tr>')*a
        return (f'<table class="matrix" aria-label="{a} rows of {b} factors"><tbody>{rows}</tbody></table>'
                rf'<p>Multiply {a} rows of {b} factors to get $T^{{{a}\cdot {b}}}=T^{{{a*b}}}$.</p>')
    pairs=[(1,3),(2,2),(2,3)]
    return experiment("Count the pairing factors",
        r"Pick the exponents $a,b$. Each cell is one factor $T=e(g,g)$.",
        [f"{a} × {b}" for a,b in pairs],[grid(a,b) for a,b in pairs],2)

def schnorr_numbers():
    def test(z):
        left = pow(3,z,11)
        right = (3*pow(9,3,11))%11
        assert (left==right)==(z==2)
        return (rf'<div class="equation">$3^{z}\bmod11={left}$</div>'
                rf'<p><strong>{"Accept" if left==right else "Reject"}.</strong> The right side stays $3\cdot 9^3\bmod11={right}$. The left side {"agrees" if left==right else "does not match"} for response {z}.</p>')
    return experiment("Check a Schnorr response",
        "Choose the response Bob receives. His public inputs are generator 3, public power 9, commitment 3 and challenge 3.",
        list('01234'), [test(z) for z in range(5)],2)

def protocol_order():
    def route(steps,note):
        body=''.join(f'<tr><th scope="row">{i}</th><td>{s}</td></tr>' for i,s in enumerate(steps,1))
        return f'<table class="matrix"><colgroup><col style="width:16%"><col></colgroup><tbody>{body}</tbody></table><p>{note}</p>'
    return experiment("When does the challenge become known?",
        "What comes first when you make a convincing record of the conversation?",
        ["Live exchange","Simulation"],[
        route(["Alice sends a commitment.","Bob chooses a challenge.","Alice sends a response."],
              "Alice commits before Bob reveals his choice. She must be ready for any challenge."),
        route(["Start with a given challenge.","Choose a response.","Compute a matching commitment."],
              "The simulator knows the challenge before preparing the commitment. It can put the three values back in the usual order for the record.")])

def signature_hash():
    def lookup(commitment,msg,e,reason):
        return f'''<table class="matrix"><thead><tr><th>First<br>value</th><th>Message</th><th>Hash</th></tr></thead>
<tbody><tr><td>3</td><td>Blue</td><td>3</td></tr>
<tr class="seen"><td>{commitment}</td><td>{msg}</td><td>{e}</td></tr></tbody></table><p>{reason}</p>'''
    return experiment("Recompute a challenge",
        "The first value is the commitment. In this tiny hash table, which inputs does Bob look up?",
        ["Repeat","New file","New first value"],[
        lookup(3,'Blue',3,"Bob looks up the same two inputs, so he must get the same challenge."),
        lookup(3,'Red',1,"The message changed. This pair has its own entry. In this example the challenge changes too."),
        lookup(9,'Blue',3,"The commitment changed, so this is a different entry. A small hash can happen to give the same answer on two different inputs.")])


def replay():
    def display(j):
        head=''.join(f'<th>{i}</th>' for i in [1,2,3])
        replay=''.join('<td class="seen">Keep</td>' if i<j else '<td class="sent">Draw</td>' for i in [1,2,3])
        note=['No earlier answer is fixed.', 'Only the first answer must stay the same.', 'The first two answers stay the same.'][j-1]
        return f'''<table class="matrix"><thead><tr>{head}</tr></thead><tbody><tr>{replay}</tr></tbody></table>
<p>{note} The input at position {j} is unchanged. From this point on, a fresh draw can change the next question. A repeated input always gets its stored reply.</p>'''
    return experiment("Replay in a security proof",
        "Three different hash inputs appeared in order. With the same program and private randomness, where should the second run first draw again?",
        ["First","Second","Third"], [display(i) for i in (1,2,3)],1)

def curve_sum():
    # Real curve for the chord rule only. A squared step near the leftmost
    # root keeps the curve smooth by the vertical tangent.
    from math import sqrt
    root=-1.324717957244746
    xs=[root+(1.68-root)*(i/150)**2 for i in range(151)]
    pts=[(x,sqrt(max(0,x**3-x+1))) for x in xs]
    curve=' '.join(f'{150+64*x:.2f},{122-64*y:.2f}' for x,y in pts[::-1]+[(x,-y) for x,y in pts])
    def draw(step,caption):
        chord='<path d="M24 58H269" stroke="#ae4a22" stroke-width="2"/>' if step else ''
        third='<circle cx="86" cy="58" r="5" fill="#ae4a22"/><text x="15" y="46">Third</text>' if step else ''
        reflect='''<path d="M86 66V178m-6 -7 6 8 6 -8" fill="none" stroke="#07654d" stroke-width="2" stroke-dasharray="5 3"/>
<circle cx="86" cy="186" r="5" fill="#07654d"/><text x="10" y="211">P + Q</text>''' if step==2 else ''
        return f'''<svg viewBox="0 0 300 244" role="img" aria-label="{caption}" style="display:block;width:100%;max-width:330px;margin:auto;background:white;border-radius:10px;overflow:hidden">
<path d="M10 122H290M150 0V244" stroke="#afbed3" stroke-width="1.5"/>
<polyline points="{curve}" fill="none" stroke="#275092" stroke-width="2.5"/>{chord}
<g fill="#183259" font-size="18" font-weight="650" stroke="white" stroke-width="3" paint-order="stroke">
<text x="279" y="143">x</text><text x="158" y="17">y</text><text x="129" y="28">P</text><text x="193" y="45">Q</text>
<circle cx="150" cy="58" r="5" fill="#184995"/><circle cx="214" cy="58" r="5" fill="#184995"/>{third}{reflect}</g></svg><p>{caption}</p>'''
    return experiment("Adding two points",
        r"On $y^2=x^3-x+1$ over the real numbers, where does the third point go?",
        ["Points","Line","Reflect"],[
        draw(0,'The points P = (0, 1) and Q = (1, 1) have the same height.'),
        draw(1,'The line at height 1 meets the curve again at (−1, 1). That is the third point.'),
        draw(2,'Reflect the third point across the horizontal axis. The sum is (−1, −1).')])

def ecdsa_point():
    def check(e,coords):
        u=(e*10)%19
        v=(10*10)%19
        multiple=(u+2*v)%19
        assert (multiple,coords) in [(12,(0,11)),(3,(10,6)),(13,(16,4))]
        x,y=coords
        assert (y*y-(x**3+2*x+2))%17==0
        conclusion = ("Accept" if x==10 else "Reject")
        return (rf'<p>Multiply the hash by 10, the inverse of 2 modulo 19. The remainder is ${u}$. The second multiplier stays 5.</p>'
                rf'<div class="equation">${u}G+{v}Y={multiple}G$</div>'
                rf'<p>Since $Y=2G$, the combined multiplier is ${u}+2\cdot {v}$ reduced modulo 19. The point is $({x},{y})$. <strong>{conclusion}.</strong> Its first coordinate {x} {"matches" if x==10 else "differs from"} the required 10.</p>')
    return experiment("ECDSA verification",
        r"Bob keeps signature $(10,2)$ and public point $Y=2G$. Change the message hash. Does the same signature still verify?",
        ["4","5","6"],[check(4,(0,11)),check(5,(10,6)),check(6,(16,4))],1)


def matrix_rows():
    rows = [(1,2,0),(0,1,1)]
    secret = (1,-1,1)
    def row(i):
        terms = [v*w for v,w in zip(rows[i],secret)]
        total=sum(terms)
        assert total%7 == (6,0)[i]
        grid=''.join('<tr><th scope="row">'+label+'</th>'+''.join(f'<td>{str(x).replace("-","−")}</td>' for x in vals)+'</tr>'
                     for label,vals in [('Row',rows[i]),('Secret',secret),('Product',terms)])
        return (f'<table class="matrix"><colgroup><col style="width:31%"><col><col><col></colgroup><tbody>{grid}</tbody></table>'
                f'<p>The products in row {i+1} add up to {str(total).replace("-","−")}. '
                +("Adding 7 gives 6, the first public coordinate." if i==0 else "The second public coordinate is already in range, so it stays 0.")+'</p>')
    return experiment("Matrix multiplication", "Multiply matching entries down each column, then add the products. Which matrix row should we use?",
                      ["First row","Second row"], [row(0),row(1)])

def vector_check():
    def panel(c):
        def mat(v):
            a,b,d=v
            return ((a+2*b)%7,(b+d)%7)
        y,secret=(1,1,0),(1,-1,1)
        z=tuple(v+c*s for v,s in zip(y,secret))
        product=mat(z)
        adjust=tuple(c*t for t in mat(secret))
        recovered=tuple((a-b)%7 for a,b in zip(product,adjust))
        assert recovered==mat(y)==(3,1)
        note = ("No secret term was added. The product already equals the commitment." if not c else
                "Subtract the public target. In the first position, 2 minus 6 gives −4, which becomes 3 modulo 7. The commitment is unchanged.")
        return (rf'<table class="matrix"><tbody><tr><th>Response $\mathbf{{z}}$</th><td>{z}</td></tr>'
                rf'<tr><th>$\mathbf{{A}}\mathbf{{z}}$</th><td>{product}</td></tr>'
                f'<tr><th>Subtract</th><td>{adjust}</td></tr><tr class="seen"><th>Result</th><td>{recovered}</td></tr></tbody></table><p>{note}</p>')
    return experiment("An honest response", "Change only the challenge bit. Can Bob recover the same commitment in both cases?",
                      ["Bit 0","Bit 1"],[panel(0),panel(1)],1)

def sampling_window():
    def trial(s):
        vals=range(s-2,s+3)
        assert [x for x in vals if abs(x)<=1]==[-1,0,1]
        cells = ''.join(f'<td class="{"seen" if abs(x)<=1 else "sent"}">{str(x).replace("-","−")}</td>' for x in vals)
        return f'''<table class="matrix" aria-label="Possible responses"><tbody><tr>{cells}</tr></tbody></table>
<p>With secret {str(s).replace("-","−")}, keep the blue values −1, 0 and 1. Each had one chance in five. Among the three kept outcomes, each now has one chance in three.</p>'''
    return experiment("A uniform toy distribution",
        "Choose a secret. The challenge is 1, so add the secret to each equally likely draw from −2 to 2.",
        ["−1","0","1"],[trial(s) for s in (-1,0,1)],2)


def fixed_share():
    def graph(s):
        slope=(4-s)%7
        values=[(s+slope*i)%7 for i in range(4)]
        assert values[1]==4
        lines=''.join(f'<path stroke="#c6d6e5" d="M37 {160-23*i}H267"/><text x="15" y="{165-23*i}">{i}</text>' for i in range(7))
        marks=''.join(f'<text x="{55+i*64}" y="182">{i}</text><circle cx="{55+i*64}" cy="{160-23*v}" r="6" fill="{color}"/>'
                      for i,(v,color) in enumerate(zip(values,["#165fa9","#b44521","#557479","#557479"])))
        label=f"Secret {s} at zero. Shares at labels 1, 2 and 3 are {values[1]}, {values[2]} and {values[3]}."
        return f'''<svg viewBox="0 0 280 191" role="img" aria-label="{label}" style="display:block;width:100%;max-width:320px;margin:auto;background:white;border-radius:10px">
<g fill="#183259" font-size="16" text-anchor="middle" font-weight="600">
<g>{lines}</g>{marks}</g></svg>
<p>With secret {s} at label 0, the only slope that keeps share 1 at 4 is {slope}. Adding them gives {s+slope}{", which leaves 4 modulo 7" if s+slope>6 else ""}. Each slope has one chance in seven.</p>'''
    return experiment("Privacy of a single share",
        "Keep the orange point at (1, 4). Change the blue secret. Labels run across and values run up.",
        [str(s) for s in range(7)], [graph(s) for s in range(7)],3)

def weighted_shares():
    def show(i,j):
        a,b=((-j*pow(i-j,-1,7))%7,(-i*pow(j-i,-1,7))%7)
        assert (a+b)%7==1 and (a*i+b*j)%7==0
        total=(i+3)*a+(j+3)*b
        assert total%7==3
        return (f'<table class="matrix"><thead><tr><th>Label</th><th>Share</th><th>Weight</th></tr></thead>'
                f'<tbody><tr><td>{i}</td><td>{i+3}</td><td>{a}</td></tr><tr><td>{j}</td><td>{j+3}</td><td>{b}</td></tr></tbody></table>'
                rf'<div class="equation">${a}\cdot{i+3}+{b}\cdot{j+3}={total}$</div>'
                rf'<p>The sum leaves 3 modulo 7. The weights add to 8, which leaves 1. The weighted labels add to ${a}\cdot{i}+{b}\cdot{j}={a*i+b*j}$. That leaves 0, so the slope drops out.</p>')
    pairs=[(1,2),(1,3),(2,3)]
    return experiment("Reconstruct at zero",
        "Pick two labels. The shares stay fixed. Which weights bring you back to the same secret?",
        [f"{i} and {j}" for i,j in pairs],[show(*pair) for pair in pairs])

def weighted_signatures():
    def show(a,b):
        total=4*a+5*b
        power=total%7
        why={(1,1):"Multiplication alone adds the shares. It leaves the slope in the exponent.",
             (6,2):"The weights belong to particular labels. Swapping them changes the exponent.",
             (2,6):"The first share gets weight 2 and the second gets 6. The result is the ordinary signature for secret 3."}
        assert (power==3)==((a,b)==(2,6))
        return (rf'<div class="equation">$(B^4)^{a}(B^5)^{b}=B^{{{total}}}$</div>'
                rf'<p>Exponents repeat every 7, so this gives $B^{power}$. {why[a,b]}</p>')
    return experiment("Combine partial signatures",
        r"The message hashes to a group element $B$ of order 7. For partial signatures $B^4$ and $B^5$, which weights produce $B^3$?",
        ["Both 1","6 then 2","2 then 6"],[show(1,1),show(6,2),show(2,6)])


LABS = {
    1: {"Reading both halves": signing_access, "Fresh or replayed?": freshness},
    2: {"Which case applies?": digest_cases, "Signing 101": lamport},
    3: {"How to divide": division, "Sign a number": dlog},
    4: {"Two ways to forge": certificates, "The four-leaf path": merkle},
    5: {"Signing without the key": fdh, "The cost of guessing": guessing_cost},
    6: {"Sign with a changing exponent": seventh_power, "Recover the salt": recover_salt, "Leave one prime out": ghr_product},
    7: {"Does every choice occur?": uniform_choices, "Keep the same hash": chameleon, "Can Bob prove the price?": offer},
    8: {"Finish the alternative reply": opening_roles, "Which game counts it?": pair_game, "Three possible cases": proof_cases},
    9: {"Move a power": split_pairing, "A seven-element check": pairing_check, "Count the pairings": pairing_count},
    10: {"Bob checks the numbers": schnorr_numbers, "Who chooses first?": protocol_order, "Hash the right inputs": signature_hash},
    11: {"Which replies stay fixed?": replay, "Where is the sum?": curve_sum, "Check the point": ecdsa_point},
    12: {"Read the public target": matrix_rows, "Check both challenges": vector_check, "Which responses survive?": sampling_window},
    13: {"What can one share tell us?": fixed_share, "Which weights fit this pair?": weighted_shares, "Combine two partial signatures": weighted_signatures},
}
