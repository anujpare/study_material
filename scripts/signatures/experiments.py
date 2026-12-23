"""Small worked examples. Each state includes a result and the reason it changes."""
from html import escape

def experiment(name, question, labels, states, start=0):
    assert len(labels) == len(states) and 0 <= start < len(states)
    buttons = ''.join(f'<button type="button" aria-pressed="{str(i == start).lower()}">{escape(v)}</button>' for i,v in enumerate(labels))
    panels = ''.join(f'<div class="state"{"" if i == start else " hidden"}>{v}</div>' for i,v in enumerate(states))
    return f'''<figure class="lab" data-experiment="{name}"><strong>{question}</strong>
<div class="lab-controls" role="group" aria-label="{escape(name)}">{buttons}</div>
<div class="states" aria-live="polite" aria-atomic="true">{panels}</div></figure>'''

def signed_data():
    def state(name, bits, explanation):
        return (f'<table class="matrix"><thead><tr><th>Copy</th><th>Name</th><th>Bits</th></tr></thead>'
                f'<tbody><tr><th>Alice</th><td>update.bin</td><td>1010</td></tr>'
                f'<tr><th>Bob</th><td>{name}</td><td class="{"seen" if bits=="1010" else "sent"}">{bits}</td></tr>'
                f'</tbody></table><p>{explanation}</p>')
    return experiment("What the signature covers",
        "Suppose the file holds just four bits. Bob keeps Alice’s signature. Which change affects the message?",
        ["Rename file","Edit one bit"],[
        state("new.bin","1010","Bob checks the same four bits Alice signed, so the signature still verifies."),
        state("update.bin","1011","Alice signed 1010. Bob now checks 1011. The last bit changed even though the name stayed the same.")])


def freshness():
    def attempt(m,valid):
        fresh = m != "7"
        checks = ''.join(f'<span class="{"yes" if flag else "no"}">{"✓" if flag else "×"} {test}</span>'
                         for flag,test in [(valid,"Valid signature"),(fresh,"New message")])
        why = ("Eve requested update 7, so the message is not fresh." if not fresh else
               "Update 8 is fresh, but the signature fails verification." if not valid else
               "The signature verifies and Eve never requested update 8.")
        return f'<div class="checks">{checks}</div><p><strong>{"Win" if valid and fresh else "No win"}.</strong> {why}</p>'
    return experiment("Forgery game", "Eve requested a signature on update 7 only. Which submission wins?",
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
               ("The new message selects a different entry in column "+diff[0]+"." if len(diff)==1 else "The new message selects different entries in columns "+", ".join(diff)+".")+
               " The signature on 101 did not disclose "+("it." if len(diff)==1 else "them."))
        return s+'</tbody></table><p>'+msg+'</p>'
    options = ["101","111","001","010"]
    return experiment("Lamport secrets", "Alice signed 101. Choose a message to highlight the secrets it would require.", options,[grid(b) for b in options])

def dlog():
    def check(s):
        residue = (1+2*s)%5
        v = (3*pow(9,s,11))%11
        assert v == pow(3,residue,11)
        reason = "The verifier gets 4, the required public value." if v == 4 else "The result differs from the public target 4."
        return (rf'<div class="equation">$3^1\cdot9^{s}\bmod 11={v}$</div>'
                rf'<p><strong>{"Accept" if v==4 else "Reject"}.</strong> {reason} The exponent of $3$ is $1+2\cdot{s}$, which leaves {residue} modulo $5$.</p>')
    return experiment("DLog verification","The message is 1. Which signature gives the public target 4?",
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
        ('No', 'No', 'Eve sees the public key and can verify signatures herself. Alice does not sign any messages for her.'),
        ('Yes', 'No', 'Eve submits the entire list of files before seeing the public key or any signatures.'),
        ('Yes', 'Yes', 'Eve sees the public key before choosing the first file. She may use the first signature to decide which file to submit next.'),
    ]
    def compare(first,second,why):
        return f'''<table class="matrix"><thead><tr><th>List in advance</th><th>After seeing the key</th></tr></thead>
<tbody><tr><td class="{'sent' if first=='No' else 'seen'}">{first}</td>
<td class="{'sent' if second=='No' else 'seen'}">{second}</td></tr></tbody></table><p>{why}</p>'''
    return experiment("Signing access", "When may Eve choose the messages she wants signed?",
                      ['NMA','naCMA','CMA'], [compare(*v) for v in rows])

def digest_cases():
    def case(d):
        note = ("The signer never signed this digest. A valid signature on it is a forgery against the base scheme." if d=='10' else
                "The "+("first" if d=='01' else "second")+" file and the new file give the same digest. This pair wins the collision game.")
        return f'''<table class="matrix"><thead><tr><th>First</th><th>Second</th><th>New file</th></tr></thead>
<tbody><tr><td class="{'seen' if d=='01' else ''}">01</td><td class="{'seen' if d=='11' else ''}">11</td>
<td class="{'sent' if d=='10' else 'seen'}">{d}</td></tr></tbody></table><p>{note}</p>'''
    options = ['01','11','10']
    return experiment("Digest comparison","Suppose a signature verifies on a new file. Compare its digest with those of the two files Alice signed.",
                      options, [case(d) for d in options])

def division():
    def trial(s):
        residue = (2*s)%5
        note = {1:'This is the inverse of 2 because the product leaves 1.',
                3:'The product leaves 3, so this is the solution.'}.get(residue,
                'The remainder is neither 1 nor 3.')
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
        why = (f'Both remainders are {right}.' if left==right else
               f'The response gives {left}. Bob needs {right}.')
        return (rf'<table class="matrix"><thead><tr><th>From reply</th><th>From key and commitment</th></tr></thead>'
                rf'<tbody><tr><td>$3^{z}$</td><td>$3\cdot9^3$</td></tr>'
                rf'<tr><td class="seen">{left}</td><td>{right}</td></tr></tbody></table>'
                f'<p><strong>{"Accept" if left==right else "Reject"}.</strong> {why} Only the left side depends on the reply.</p>')
    return experiment("Check a Schnorr response",
        "Choose a reply. Do the two sides give the same remainder modulo 11?",
        list('01234'), [test(z) for z in range(5)],2)


def response_distribution():
    def trial(e):
        z=[(k+2*e)%5 for k in range(5)]
        assert sorted(z)==list(range(5))
        hit=z.index(2)
        def row(label,nums):
            cells=''.join(f'<td class="{"seen" if j==hit else ""}">{v}</td>' for j,v in enumerate(nums))
            return f'<tr><th scope="row">{label}</th>{cells}</tr>'
        return (f'<table class="matrix"><tbody>{row("$k$",range(5))}{row("$z$",z)}</tbody></table>'
                rf'<p>Add $2\cdot {e}={2*e}$ to each starting value and reduce modulo 5. Only $k={hit}$ gives $z=2$. '
                'Every reply still appears once.</p>')
    return experiment("Which draw gives reply 2?",
        r"Change the challenge $e$. The fresh exponent $k$ is above its reply $z$. Which column gives 2?",
        list('01234'),[trial(e) for e in range(5)],3)


def protocol_order():
    def route(steps,note):
        body=''.join(f'<tr><th scope="row">{i}</th><td>{s}</td></tr>' for i,s in enumerate(steps,1))
        return f'<table class="matrix"><colgroup><col style="width:16%"><col></colgroup><tbody>{body}</tbody></table><p>{note}</p>'
    return experiment("When does the challenge become known?",
        r"Here the record is $(3,3,2)$ in commitment, challenge, response order. Who knows the challenge before making the commitment?",
        ["Live exchange","Simulation"],[
        route(["Alice sends commitment 3.","Bob draws challenge 3.","Alice sends response 2."],
              "Alice uses her secret and fresh randomness to answer. When she commits, any of Bob’s five questions is still possible."),
        route(["Receive challenge 3.","Draw response 2.","Work out commitment 3."],
              "The simulator starts with the challenge. It can calculate the matching commitment last, then list it first in the recording.")])


def signature_hash():
    def lookup(commitment,msg,e,reason):
        return f'''<table class="matrix"><thead><tr><th>First<br>value</th><th>Report</th><th>Hash</th></tr></thead>
<tbody><tr><td>3</td><td>Blue</td><td>3</td></tr>
<tr class="seen"><td>{commitment}</td><td>{msg}</td><td>{e}</td></tr></tbody></table><p>{reason}</p>'''
    return experiment("Recompute a challenge",
        "The first value is the commitment. Change one input in the second row. Does the challenge change too?",
        ["Same pair","Red","Start at 9"],[
        lookup(3,'Blue',3,"Both inputs match. Bob must get the same answer when he repeats the lookup."),
        lookup(3,'Red',1,"Only the report changed. In this example the new pair gives challenge 1 instead of 3."),
        lookup(9,'Blue',3,"Only the commitment changed. The new pair happens to give 3 too. This is a collision. A new input can have the same output.")])


def replay():
    def display(j):
        # One possible replay. Numbers refer to the order of new requests,
        # since the request after a changed reply may itself be different.
        replies=[3,1,4]
        second=replies[:j-1]+[2,0,4][j-1:]
        first=''.join(f'<td>{x}</td>' for x in replies)
        again=''.join(f'<td class="{"seen" if i<j else "sent"}">{x}</td>' for i,x in enumerate(second,1))
        note = ["The first input is the same. A different first reply can change the very next input.",
                "The first reply fixes the same second input in both runs. The third input may change.",
                "Both earlier replies are fixed. Here the third draw happens to give 4 again. A new draw can repeat."][j-1]
        return f'''<table class="matrix"><colgroup><col style="width:36%"><col><col><col></colgroup>
<thead><tr><th>Request</th><th>1</th><th>2</th><th>3</th></tr></thead>
<tbody><tr><th scope="row">First run</th>{first}</tr>
<tr><th scope="row">Replay</th>{again}</tr></tbody></table><p>{note}</p>'''
    return experiment("Replay in a security proof",
        "Pick the first hash reply to draw again. Blue replies are kept, orange ones drawn afresh. Count only new inputs.",
        ["First","Second","Third"], [display(i) for i in (1,2,3)],1)


def prefix_grid():
    wins=[0,1,3,7,9]
    assert sum(wins)==20 and len(wins)*16==80
    def grid(selected):
        count=wins[selected]
        shape=[]
        for i,k in enumerate(wins):
            y=15+i*27
            if i==selected:
                shape.append(f'<rect y="{y-13}" x="1" width="298" height="26" rx="6" fill="#d9eaff" stroke="#2867a3"/>')
            shape.append(f'<text x="15" y="{y+6}">{i+1}</text><text x="278" y="{y+6}">{k}/16</text>')
            for j in range(16):
                x=37+14*j
                shape.append(f'<circle cx="{x}" cy="{y}" r="5" fill="#1655a6"/>' if j<k else
                             f'<circle cx="{x}" cy="{y}" r="4" fill="white" stroke="#98acc4" stroke-width="1.5"/>')
        note=["No ending wins at this request.", "One win is possible even with a bad beginning.",
              "Three of the 16 endings win, as in the previous question.",
              "Seven wins are enough even though most endings fail.", "Nine endings win, which is more than half."][selected]
        return (f'<svg viewBox="0 0 300 138" role="img" aria-label="Winning endings out of 16 by row are 0, 1, 3, 7 and 9. Row {selected+1} selected." '
                'style="display:block;width:100%;max-width:410px;margin:auto;background:white;border-radius:8px">'
                f'<g text-anchor="middle" fill="#17355d" font-size="17" font-weight="600">{"".join(shape)}</g></svg>'
                f'<p><strong>{"Good" if count>=2 else "Bad"} beginning.</strong> {note} The cutoff is 2 wins in 16. Three of the five rows qualify.</p>')
    return experiment("Condition on a beginning",
        "Choose one of five equally likely beginnings. Each row has 16 equally likely endings. Solid dots mark wins at this request.",
        list('12345'),[grid(i) for i in range(5)],2)


def curve_sum():
    # Real curve for the chord rule only. A squared step near the leftmost
    # root keeps the curve smooth by the vertical tangent.
    from math import sqrt
    root=-1.324717957244746
    xs=[root+(1.68-root)*(i/150)**2 for i in range(151)]
    pts=[(x,sqrt(max(0,x**3-x+1))) for x in xs]
    curve=' '.join(f'{150+64*x:.2f},{122-64*y:.2f}' for x,y in pts[::-1]+[(x,-y) for x,y in pts])
    def draw(step,caption):
        description=escape(caption.replace('$', ''))
        chord='<path d="M24 58H269" stroke="#ae4a22" stroke-width="2"/>' if step else ''
        third='<circle cx="86" cy="58" r="5" fill="#ae4a22"/><text x="15" y="46">Third</text>' if step else ''
        reflect='''<path d="M86 66V178m-6 -7 6 8 6 -8" fill="none" stroke="#07654d" stroke-width="2" stroke-dasharray="5 3"/>
<circle cx="86" cy="186" r="5" fill="#07654d"/><text x="10" y="211">P + Q</text>''' if step==2 else ''
        return f'''<svg viewBox="0 0 300 244" role="img" aria-label="{description}" style="display:block;width:100%;max-width:330px;margin:auto;background:white;border-radius:10px;overflow:hidden">
<path d="M10 122H290M150 0V244" stroke="#afbed3" stroke-width="1.5"/>
<polyline points="{curve}" fill="none" stroke="#275092" stroke-width="2.5"/>{chord}
<g fill="#183259" font-size="18" font-weight="650" stroke="white" stroke-width="3" paint-order="stroke">
<text x="279" y="143">x</text><text x="158" y="17">y</text><text x="129" y="28">P</text><text x="193" y="45">Q</text>
<circle cx="150" cy="58" r="5" fill="#184995"/><circle cx="214" cy="58" r="5" fill="#184995"/>{third}{reflect}</g></svg><p>{caption}</p>'''
    return experiment("Adding two points",
        r"On $y^2=x^3-x+1$ over the real numbers, where does the third point go?",
        ["Points","Line","Reflect"],[
        draw(0,'The points $P=(0,1)$ and $Q=(1,1)$ have the same height.'),
        draw(1,'The line at height 1 meets the curve again at $(-1,1)$. That is the third point.'),
        draw(2,'Reflect the third point across the horizontal axis. The sum is $(-1,-1)$.')])

def curve_points():
    """Successive additions of G on the example curve over the field of size 17."""
    def add_g(point):
        if point is None:
            return (5,1)
        x,y=point
        if x==5 and (1+y)%17==0:
            return None
        if x==5:
            slope=(3*x*x+2)*pow(2*y,-1,17)%17
        else:
            slope=(y-1)*pow(x-5,-1,17)%17
        a=(slope**2-x-5)%17
        b=(slope*(x-a)-y)%17
        assert (b*b-a**3-2*a-2)%17==0
        return (a,b)
    cycle=[None]
    for _ in range(19):
        cycle.append(add_g(cycle[-1]))
    assert len(set(cycle))==19 and cycle[19] is None
    assert cycle[1:4]==[(5,1),(6,3),(10,6)]
    assert cycle[12:14]==[(0,11),(16,4)]
    return cycle[:19]


def scalar_cycle():
    from math import tau, cos, sin
    points=curve_points()
    def wheel(n):
        pos=n%19
        coords=points[pos]
        dots=[]
        for i in range(19):
            x=67+54*sin(tau*i/19)
            y=67-54*cos(tau*i/19)
            fill="#1655a6" if i==pos else "#de6924" if i==0 else "#acc7e7" if i<pos else "#dee4e9"
            dots.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{8 if i==pos else 5}" fill="{fill}"/>')
        caption= (f'{n} copies of the base point give '+
                  (f'point {coords}.' if pos else 'the point at infinity.'))
        if n==19:
            why="One full turn returns to the point at infinity. It has no ordinary coordinates."
        elif n>19:
            why="One full turn plus three steps lands on the same point as three steps alone."
        else:
            why=f"The blue dot marks step {n}. Its coordinates use remainders modulo 17."
        return (f'<svg viewBox="0 0 302 134" role="img" aria-label="{caption}" style="display:block;width:100%;max-width:380px;margin:auto;background:white;border-radius:8px">'
                '<circle cx="67" cy="67" r="54" fill="none" stroke="#cfdef0" stroke-width="2"/>'
                +''.join(dots)+
                f'<g text-anchor="middle" fill="#183259"><text x="67" y="61" font-size="17">Position</text><text x="67" y="89" font-size="24" font-weight="700">{pos}</text>'
                f'<text x="216" y="56" font-size="18">Point</text><text x="216" y="88" font-weight="700" font-size="23" fill="#1655a6">{coords or "Infinity"}</text></g></svg>'
                f'<p>{why}</p>')
    choices=[1,2,3,12,13,19,22]
    return experiment("Adding the base point",
        r"Choose how many copies of $G$ to add. Count clockwise from zero at the top.",
        [str(n) for n in choices],[wheel(n) for n in choices],6)


def ecdsa_point():
    points=curve_points()
    def check(e):
        w=pow(2,-1,19)
        u=e*w%19
        v=10*w%19
        multiple=(u+2*v)%19
        x,y=points[multiple]
        assert (x%19==10)==(e==5)
        return (rf'<p>Multiply hash {e} by 10, the inverse of 2 modulo 19. This gives ${e*10}$, leaving ${u}$. The other multiplier stays 5.</p>'
                rf'<div class="equation">${u}G+{v}Y={multiple}G$</div>'
                rf'<p>Since $Y=2G$, count ${u}+2\cdot {v}$ copies modulo 19. The point is $({x},{y})$. <strong>{"Accept" if x==10 else "Reject"}.</strong> The first coordinate {x} {"matches" if x==10 else "differs from"} the required 10.</p>')
    return experiment("ECDSA verification",
        r"Keep signature $(10,2)$ and public point $Y=2G$. Change the message hash. Does the signature still verify?",
        ["4","5","6"],[check(e) for e in (4,5,6)],1)


def matrix_rows():
    rows = [(1,2,0),(0,1,1)]
    secret = (1,-1,1)
    def row(i):
        terms = [v*w for v,w in zip(rows[i],secret)]
        total=sum(terms)
        assert total%7 == (6,0)[i]
        grid=''.join('<tr><th scope="row">'+label+'</th>'+''.join(f'<td>{str(x).replace("-","−")}</td>' for x in vals)+'</tr>'
                     for label,vals in [('Row',rows[i]),('Secret',secret),('Product',terms)])
        why=(r"Add $1-2+0=-1$. Adding 7 gives 6, the first public coordinate." if i==0 else
             r"Add $0-1+1=0$. The second public coordinate is 0. Together the rows give $(6,0)$.")
        return (f'<table class="matrix"><colgroup><col style="width:31%"><col><col><col></colgroup><tbody>{grid}</tbody></table>'
                f'<p>{why}</p>')
    return experiment("Matrix multiplication", "Choose a row. Multiply down each column, then add across the bottom.",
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
        size=max(map(abs,z))
        assert recovered==mat(y)==(3,1) and size<=2
        note = ("The product already equals the commitment." if not c else
                "The first entry is 2 − 6, or −4. This gives 3 modulo 7.")
        return (rf'<table class="matrix"><tbody><tr><th>Response $\mathbf{{z}}$</th><td>${z}$</td></tr>'
                rf'<tr><th>$\mathbf{{A}}\mathbf{{z}}$</th><td>${product}$</td></tr>'
                rf'<tr><th>Subtract</th><td>${adjust}$</td></tr><tr class="seen"><th>Result</th><td>${recovered}$</td></tr></tbody></table>'
                rf'<p>{note} The largest absolute entry is {size}, at most 2. <strong>Both checks pass.</strong></p>')
    return experiment("An honest response", "With this mask, do both checks pass for either bit?",
                      ["Bit 0","Bit 1"],[panel(0),panel(1)],1)


def shifted_mask():
    # Finite counts make the shift countable. No Gaussian approximation is used.
    def plot(s):
        counts=[1,2,4,2,1]
        assert sum(counts)==10
        bins={i+s:n for i,n in zip(range(-2,3),counts)}
        assert sum(x*n for x,n in bins.items())==10*s
        data=[]
        for i in range(-3,4):
            x=27+(i+3)*41
            n=bins.get(i,0)
            color="#15519c" if i==s else "#a5c9f5"
            data.append(f'<text x="{x}" y="132">{str(i).replace("-","−")}</text>'
                        f'<rect x="{x-13}" y="{106-20*n}" width="26" height="{20*n}" rx="3" fill="{color}"/>'
                        f'<text x="{x}" y="{99-20*n}" font-weight="700">{n}</text>')
        label='Counts for response values from minus three to three are '+', '.join(str(bins.get(i,0)) for i in range(-3,4))
        return (f'<svg viewBox="0 0 300 140" role="img" aria-label="{label}" style="display:block;width:100%;max-width:390px;margin:auto;background:white;border-radius:8px">'
                '<path d="M5 107H295" stroke="#97abc1"/><g text-anchor="middle" fill="#15355c" font-size="17">'
                +''.join(data)+rf'</g></svg><p>Four draws give mask 0. With secret ${s}$ they give response ${s}$.</p>')
    return experiment("A shift with the bit fixed at 1",
        "Choose a secret. The bars count responses from ten equally likely draws.",
        ["−1","0","1"],[plot(s) for s in (-1,0,1)],1)


def sampling_window():
    def trial(s):
        vals=range(s-2,s+3)
        assert [x for x in vals if abs(x)<=1]==[-1,0,1]
        def row(label,nums):
            cells=''.join(f'<td class="{"seen" if abs(z)<=1 else "sent"}">{str(x).replace("-","−")}</td>' for z,x in zip(vals,nums))
            return f'<tr><th scope="row">{label}</th>{cells}</tr>'
        return (f'<table class="matrix"><colgroup><col style="width:26%"><col><col><col><col><col></colgroup><tbody>'
                +row("Mask",range(-2,3))+row("Reply",vals)+'</tbody></table>'
                rf'<p>After adding ${s}$, we keep only $-1,0,1$. Each comes from one mask, so each has a one-in-three chance among the replies we keep.</p>')
    return experiment("A uniform toy distribution",
        "Change the secret. Which masks give a reply from −1 to 1? Keep the blue columns and discard the orange ones.",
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
<p>With secret {s} at label 0, the only slope that keeps share 1 at 4 is {slope}. Adding secret and slope gives ${s}+{slope}={s+slope}${", which leaves 4 modulo 7" if s+slope>6 else ""}. Each slope has one chance in seven.</p>'''
    return experiment("Privacy of a single share",
        "Keep the orange point at (1, 4). Change the blue secret. Labels run across and values run up.",
        [str(s) for s in range(7)], [graph(s) for s in range(7)],3)

def interpolation():
    def evaluate(x):
        a,b=(2-x)%7,(x-1)%7
        total=(4*a+5*b)%7
        assert total==(3+x)%7
        note=["At zero, the second helper gives −1, represented by 6. The sum leaves 3, the secret.",
              "The multiplier on Ben’s share is zero. Only Alice’s 4 remains.",
              "The multiplier on Alice’s share is zero. Only Ben’s 5 remains.",
              "The first multiplier is −1, represented by 6. This gives Cara’s share 6 without needing it as an input."][x]
        return (rf'<table class="matrix"><thead><tr><th>Label</th><th>Helper</th><th>Product</th></tr></thead><tbody>'
                rf'<tr><td>1</td><td>$2-{x}$</td><td>$4\cdot {a}$</td></tr>'
                rf'<tr><td>2</td><td>${x}-1$</td><td>$5\cdot {b}$</td></tr></tbody></table>'
                rf'<div class="equation">$(4\cdot {a}+5\cdot {b})\bmod 7={total}$</div><p>{note}</p>')
    return experiment("What the two helpers do",
        r"Choose input $X$. Each helper multiplies its own share. What survives when we add the two products modulo 7?",
        ["0","1","2","3"],[evaluate(i) for i in range(4)],1)


def weighted_shares():
    def show(i,j):
        a,b=((-j*pow(i-j,-1,7))%7,(-i*pow(j-i,-1,7))%7)
        assert (a+b)%7==1 and (a*i+b*j)%7==0
        total=(i+3)*a+(j+3)*b
        assert total%7==3
        return (f'<table class="matrix"><thead><tr><th>Label</th><th>Share</th><th>Weight</th></tr></thead>'
                f'<tbody><tr><td>{i}</td><td>{i+3}</td><td>{a}</td></tr><tr><td>{j}</td><td>{j+3}</td><td>{b}</td></tr></tbody></table>'
                rf'<div class="equation">${a}\cdot{i+3}+{b}\cdot{j+3}={total}$</div>'
                rf'<p>The sum leaves 3 modulo 7. The weights add to 8, leaving one copy of the secret. The weighted labels add to ${a}\cdot{i}+{b}\cdot{j}={a*i+b*j}$. That leaves 0 copies of the slope.</p>')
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
                rf'<p>Powers repeat every 7 steps, so this gives $B^{power}$. {why[a,b]}</p>')
    return experiment("Combine partial signatures",
        r"The message hashes to a group element $B$ of order 7. For partial signatures $B^4$ and $B^5$, which weights produce $B^3$?",
        ["Both 1","6 then 2","2 then 6"],[show(1,1),show(6,2),show(2,6)])


LABS = {
    1: {"One changed instruction": signed_data, "Reading both halves": signing_access, "Fresh or replayed?": freshness},
    2: {"Which case applies?": digest_cases, "Signing 101": lamport},
    3: {"How to divide": division, "Sign a number": dlog},
    4: {"Two ways to forge": certificates, "The four-leaf path": merkle},
    5: {"Signing without the key": fdh, "The cost of guessing": guessing_cost},
    6: {"Sign with a changing exponent": seventh_power, "Recover the salt": recover_salt, "Leave one prime out": ghr_product},
    7: {"Does every choice occur?": uniform_choices, "Keep the same hash": chameleon, "Can Bob prove the price?": offer},
    8: {"Finish the alternative reply": opening_roles, "Which game counts it?": pair_game, "Three possible cases": proof_cases},
    9: {"Move a power": split_pairing, "A seven-element check": pairing_check, "Count the pairings": pairing_count},
    10: {"Bob checks the numbers": schnorr_numbers, "How often does each appear?": response_distribution, "Who chooses first?": protocol_order, "Hash the right inputs": signature_hash},
    11: {"Which replies stay fixed?": replay, "Can good beginnings be rare?": prefix_grid, "Where is the sum?": curve_sum, "Two different cycles": scalar_cycle, "Check the point": ecdsa_point},
    12: {"Read the public target": matrix_rows, "Check both challenges": vector_check, "Where does the center move?": shifted_mask, "Which responses survive?": sampling_window},
    13: {"What can one share tell us?": fixed_share, "Fit both values": interpolation, "Which weights fit this pair?": weighted_shares, "Combine two partial signatures": weighted_signatures},
}
