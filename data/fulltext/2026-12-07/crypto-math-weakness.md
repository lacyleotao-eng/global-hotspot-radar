# Joint statement from Anthropic and OpenAI on recent advances in cryptography | Hacker News

Hacker Newsnew | past | comments | ask | show | jobs | submit	login

	
	Joint statement from Anthropic and OpenAI on recent advances in cryptography (anthropic.com)
	1212 points by aghuang 1 day ago | past | favorite | 810 comments
	
https://openai.com/index/joint-statement-recent-advances-cry...

	
 help

	
	
ollin 1 day ago | next [–]

Related, the most promising hypothesis for what was discovered https://www.johndcook.com/blog/2026/12/05/dlp-attack/

> At first there were vague posts saying “encryption is broken”, then “RSA and ECC are broken”, and now something more particular and more believable.

> What I’m hearing now is speculation that a new algorithm reduces the security of an N-bit elliptic curve key from N/2 bits to N/3 bits, and that nothing has changed regarding RSA.

Per Menezes https://www.linkedin.com/feed/update/urn:li:activity:7534562...

> This guidance is consistent with the theory that AI has discovered a non-galactic n^{1/3} algorithm for computing discrete logarithms in elliptic curves over the integers modulo p. Here, n is the number of points on the curve and is roughly equal to the prime p. Computing logarithms in P-256 would require roughly 2^{85} operations, which is feasible, but barely so (and so is not an immediate and widespread threat).

reply

	
	
dang 22 hours ago | parent | next [–]

Related ongoing thread:

Cryptography rumors are getting more specific - https://news.ycombinator.com/item?id=50777765 - Dec 2026 (27 comments)

reply

	
	
aeternum 20 hours ago | root | parent | next [–]

Oh yeah, well I heard rumors it's because NSA has figured out how to backdoor post-quantum crypto whereas ECDSA has proven too difficult to crack.

People underestimate how much of the world will migrate based on a vague press release.

reply

	
	
asdf88990 15 hours ago | root | parent | next [–]

Can it be both?

reply

	
	
Pokepokalypse 15 hours ago | root | parent | prev | next [–]

lol - they won't migrate. They'll panic, and complain on social media.

reply

	
	
ozim 10 hours ago | root | parent | next [–]

They will slap Cloudflare in front of their services, set post quantum as green in their excel and call it a day.

Cloudflare will be swimming in cash next year.

reply

	
	
layer8 1 day ago | parent | prev | next [–]

> What I’m hearing now is speculation that a new algorithm reduces the security of an N-bit elliptic curve key from N/2 bits to N/3 bits, and that nothing has changed regarding RSA.

If that’s (all) what is the case, then I believe it would be better for OpenAI and Anthropic to come out and say so. Even more so if the new algorithm was already known to the NSA for over a decade. Nothing is gained by uncertainty in such a critical technology, and the information coming out through the rumor mill instead of officially won’t prevent other actors from doing research in that direction.

The assessment of whether (and which) PQC algorithms are safer than, say, RSA needs to be made in the open and not behind closed doors. If indeed only ECC is affected, that rather strengthens the relative position of RSA. Hybrid PQC with RSA might be a good strategy then. But for that we need to know what has actually been discovered.

reply

	
	
teravor 1 day ago | root | parent | next [–]

RSA security actually depends on finding e-th roots modulo N. factoring helps solve that problem but there is no proof that it's necessary.

if you are designing a hybrid from scratch and consider including RSA you should probably choose Rabin[1] instead (which provably depends on factoring alone).

[1] https://en.wikipedia.org/wiki/Rabin_cryptosystem

reply

	
	
jmqb 23 hours ago | root | parent | next [–]

At that point you may as well bite the bullet and skip the algebraic shortcuts:

HPKE(DHKEM(ffdhe4096, KMAC256) + FrodoKEM-640-AES, KMAC256, ChaCha20Poly1305)

On a modern server CPU, this handshake takes roughly 1 ms. To make a 0-RTT deployment resilient against denial-of-service and replay attacks, you can gate the key exchange behind time-bound, endpoint-keyed proof of work, backed by a compact Bloom filter that falls back to a 1-RTT interactive challenge on false positives. Transport: QUIC with 24 KiB initial congestion window and 64 KiB initial max_data limit easily accommodates the key sizes without adding extra round-trips.

reply

	
	
teravor 19 hours ago | root | parent | next [–]

DHKEM is an option, but the performance profile is symmetric. there could be advantages to having an asymmetric profile where one side must do much more work than the other (such as the 'supplicant' client and a busy server).

interestingly, with the Rabin cryptosystem you can even take it to the extreme using a multi-prime configuration where one side would need to do orders of magnitude more work. though I cannot think of a useful application of this on the spot (it would effectively be a secure 0-RTT proof-of-work type sytem).

reply

	
	
rushdeceit 17 hours ago | root | parent | next [–]

> interestingly, with the Rabin cryptosystem you can even take it to the extreme using a multi-prime configuration where one side would need to do orders of magnitude more work. though I cannot think of a useful application of this on the spot (it would effectively be a secure 0-RTT proof-of-work type sytem).

This will not work. You will not be able to verify if the client handed you a multi-prime key. They could just give you a standard 2 prime key with a cheap prime^power added.

If anything, it makes the strategy of using a multi-prime Rabin cryptosystem against a weak quantum adversary non-viable. You would have to use RSA for it.

reply

	
	
iagiagiag 1 day ago | root | parent | prev | next [–]

I get the frustration but I also get the good reasons why they're not giving more details. We're talking about things which can be highly sensitive, and giving more details could help attackers. We all know how vulnerable and critical our computer systems can be, for electricity, water, supermarkets, hospitals, etc., our frustration doesn't matter compared to protecting them. And they already explained what needed to be done to protect our systems more. I would like to have more details but I don't need them if it could endanger us.

I'm sure when the systems are more protected, they'll communicate.

reply

	
	
layer8 1 day ago | root | parent | next [–]

My point is specific to the hypothesis mentioned in the root comment. If it is indeed true, then it would be better to know that it is true, because its impact is significantly more limited than the published guidance would suggest. The specific algorithm or approach doesn’t necessarily need to be disclosed for that.

> And they already explained what needed to be done to protect our systems more.

It’s bad when such critical assessments are being made behind closed doors, without insight into the reasoning. Subject matter experts need to make informed choices, and what amounts to an edict from above doesn’t provide substantive information that one can form an independent judgement on.

reply

	
	
KoolKat23 6 hours ago | root | parent | next [–]

You don't want to create panic, slowly release the information to the most critical folks first, patch and disclose further and so forth.

reply

	
	
SubiculumCode 1 day ago | root | parent | prev | next [–]

Are you sure they were not under strict disclosure guidance from the U.S. government?

reply

	
	
tptacek 1 day ago | root | parent | next [–]

What does that mean? People keep saying this. There's kind of no such thing.

Think of it this way: however bad this attack is going to be, it's still not going to be as bad as Log4Shell was (this is the cross us cryptography vulnerability people must bear: our attacks, as amazing as they can be, are rarely ever in the operational top tier). They won't be as plausibly immediate as BEAST or CRIME were, either, and TLS is most real-world encryption, by a wide margin.

The United States Government had absolutely nothing to do with any of those disclosures and couldn't have if they wanted to.

I'm not saying the USG isn't slowing disclosure here. The labs are clearly looping NatSec in on cryptography discoveries they're making, and there are powerful norms pushing everybody into coordinated disclosure.

I'm just saying, there's no legally binding way for the government to control this. The labs could just publish on eprint, if they wanted.

reply

	
	
ethbr1 23 hours ago | root | parent | next [–]

The government could make life difficult for them on a number of fronts, starting with framing new stricter AI regulations as a consequence.

Additionally, there's:

Invention Secrecy Act of 1951 [35 U.S.C. §§ 181–188] -- forcing any patent applications secret and not foreign filed (~120 uses/yr)

Espionage Act of 1917 [18 U.S.C. § 793 and 798] -- criminal liability post-publication for national defense information and prohibits publishing classified information about US or foreign crypto or SIGINT (e.g. NSA says "Yes, Anthropic/OpenAI, that is a vulnerability we previously discovered, currently use operationally, and is classified")

Publication is generally protected, but consequences can get murky around who knew what when and what they did after they were told something by the government.

And given that both OpenAI and Anthropic are currently trying to be posterboys for 'America First' with this administration, I don't think it would take much of a threat to make them self-censor.

As long as the government doesn't prohibit them from gesturing vaguely in public and insinuating their findings are a really big deal...

reply

	
lxgr 1 day ago | root | parent | prev | next [20 more]

	
	
sneak 21 hours ago | root | parent | prev | next [–]

Yeah, and Apple could just rollout e2ee crypto on by default for iMessage histories in backups, too.

I think you massively underestimate the amount of "serves at the pleasure of the court" that these large corporations enjoy. The EPA could shut down most datacenter builds overnight, for example.

You don't need a weatherman to know which way the wind blows.

reply

	
xvector 1 day ago [flagged] | root | parent | prev | next [10 more]

	
	
Tanjreeve 1 day ago | root | parent | prev | next [–]

Did the disclosure guidance say “don’t disclose anything in the interests of national security but vagueposting about it on twitter is fine”

reply

	
	
dboreham 1 day ago | root | parent | prev | next [–]

I think we can be certain they were. I think we can be reasonably sure that the people working at Anthropic and OpenAI on this also work for USG in one way or another.

reply

	
	
kulahan 1 day ago | root | parent | prev | next [–]

It’s worse when state secrets are leaked to enemies who would exploit them.

It’s WAY worse if you can use strict confirmations to start building profiles of behavior to try and detect truth in statements of a foreign adversary.

reply

	
	
tsimionescu 1 day ago | root | parent | next [–]

How would knowing of the existence and magnitude of the weakness help attackers get state secrets?

reply

	
	
iagiagiag 1 day ago | root | parent | next [–]

People who have the answer to that know why they shouldn't disclose the details. Explaining it could give clues for attackers. So it can be a good thing that most people can't answer your question.

reply

	
	
xvector 1 day ago | root | parent | prev | next [–]

This is so obvious. You could then figure out where exactly you need to search, exclude classes of vulnerabilities or issues, et cetera.

reply

	
	
tsimionescu 6 hours ago | root | parent | next [–]

There are two encryption algorithms used in TLS. Do you really think China is not already looking at both?

reply

	
	
kulahan 1 day ago | root | parent | prev | next [–]

Because you can compare that to how people around the concept act in real life to get signals you can look for in the future, enhancing your decision-making capability.

reply

	
	
thaumasiotes 1 day ago | root | parent | prev | next [–]

> because its impact is significantly more limited than the published guidance would suggest

I don't think that's true. The published guidance is pretty standard language for "we developed a new attack on an existing system that has no practical impact but that we hope will be viewed as a Harbinger Of Things To Come".

reply

	
	
tptacek 1 day ago | root | parent | next [–]

A subtlety: the lattice attack, with costs too large to be denominated in Dyson Spheres, was impractical. A cbrt(n) attack on curves would be impractical in the sense that nobody would be able to exploit it within single-digit months, but it would be of extreme practical importance in that any secret protected with vulnerable curves would be just months-to-single-digit-years away from compromise by a plausibly resourced adversary.

reply

	
	
layer8 1 day ago | root | parent | prev | next [–]

The guidance is the previously existing guidance (CNSA), just with PQC migration accelerated. It doesn’t make any new distinctions between algorithms that it didn’t already make before. Thereby it implies, in the context of mathematical breakthroughs, that all classical algorithms are similarly affected. But according to the hypothesis in the root comment, the latter isn’t the case and the actual impact is more limited.

reply

	
	
leafingensemble 23 hours ago | root | parent | prev | next [–]

The attacker already has the details of the vulnerability. The attacker has been sitting on this attack for 10 years!

reply

	
	
AtNightWeCode 1 day ago | root | parent | prev | next [–]

It never worked like that before. And making a statement like we found a way that reduces the time by x to crack this is the NORMAL way to report it. And how that would help any hacker is beyond me.

reply

	
	
hrncn 1 day ago | root | parent | prev | next [–]

None of that secrecy helps fridges with daily default passwords that totally got "AI-hacked" for months now. I'm fed up with vagueposts and rumor mills and daily AI-advertisements to stir the pot, because the pot is beginning to have funding issues.

reply

	
	
dopa42365 15 hours ago | root | parent | next [–]

The only thing frontier labs are afraid of is Chinas ability to produce HBM themselves and being able to buy some fabless designers chips from TSMC eventually (similar to what hyperscalers did with their server CPUs, going with some very much standard "custom" ARM cores to skip the Intel/AMD middleman/woman tax) because Taiwan has more business sense and less "national security" paranoia than the US lol.

Even Jensen kinda openly talked about that (turns out he also wants to sell hardware instead of, well, nothing).

reply

	
	
AtNightWeCode 1 day ago | root | parent | prev | next [–]

Exactly. Media talks about if it was China, Russia or Iran that hacked freezers and it turned out that PLC:s are listed on public web sites and the admin pw is 12345.

reply

	
	
wwweston 1 day ago | root | parent | prev | next [–]

It could also be that the driving factor behind the statement and recent related rumors is marketing, not security guidance, in keeping with the history of "warning this model is so powerful there's a 5-35% chance this technology we're racing forward with destroys humanity or at least unemploys everyone and creates a permanent underclass it's that powerful here's a death star meme you should definitely join team death star."

Whether there's a there there or not, consider the comparative effort and resources applied to: (a) fracking the problem domain for potential trouble and aura farming vs (b) clear guidance in keeping with responsible disclosure conventions.

> when the systems are more protected

Which systems? What legible efforts are being made to help both the widely distributed set of organizations determine this particular "when" for their org and communicate it to whoever might be managing disclosure?

reply

	
	
rockskon 13 hours ago | root | parent | prev | next [–]

They have a reputation of being serial-fabulists.

They don't get to constantly hype people up over nothing and then expect others to believe them when they refuse to provide specifics.

Their wellspring of trust with much of the cybersecurity community is deep in the red. Just like their financial disclosures.

reply

	
	
Forgeties79 1 day ago | root | parent | prev | next [–]

The ambiguity and vague sci-fi sounding nature of what they do drives hype. That’s all there is to it. Giving clarity removes the mystique the public seems to respond to

reply

	
	
SubiculumCode 1 day ago | root | parent | next [–]

You think that the U.S. government didn't tell them exactly how it should release the information? Your cynicism might need a reality check

reply

	
	
eikenberry 1 day ago | root | parent | next [–]

I'm not sure how involving the U.S. fed-gov makes a difference considering the executive branch's exploitive view of the world.

reply

	
	
traceroute66 1 day ago | root | parent | prev | next [–]

No CIO is going to rush in on the basis of some "trust me bro" hand-wavy press releases.

Rushing into changing crypto on systems is not without risk.

CIOs and other IT professionals do not do their jobs on the basis of rumor and conjecture.

Without the detail, CIOs cannot balance the risk of the vulnerability vs the risk of fleet-wide changes.

Without the detail, CIOs cannot formulate a sensible technical plan, e.g. is it sufficient to bump key-size as an interim measure or do I need to rip-and-replace ?

Without the detail, CIOs cannot formulate a sensible implementation plan, i.e. we don't know if it needs to be done 'yesterday', within 6 months or within 3 years.

The whole thing is deeply unprofessional on the part of OAI and Anthropic.

reply

	
	
Echo4309 1 day ago | root | parent | next [–]

I respectfully disagree. Given our customers, board, and other executives questions around this, we are already making plans to shift our cryptographic protocols in early 2027. Our board is allocating spend, we are preparing to add hires, and our teams are already inventorying different schemes used by various vendors.

Given the pace of recent change, even if the details of recent discoveries are at a lesser magnitude than expected, we are putting money on the board that there will be more impactful disclosures in the weeks, months, and years ahead.

All that said, hell yeah details would be great.

reply

	
	
otabdeveloper4 12 hours ago | root | parent | next [–]

> Given the pace of recent change

What is, exactly, the "pace" and how is it measured? In Twitter posts per hour?

reply

	
	
tmnvdb 6 hours ago | root | parent | next [–]

Millenium prizes per month

reply

	
	
otabdeveloper4 4 hours ago | root | parent | next [–]

How many Millenium prizes, exactly, were awarded to Claude?

(Not a trick question. Despite the aggressive Anthropic marketing, none of the AI so-called "proofs" pass even the minimal criteria we hold human-written proofs to.)

reply

	
	
georgemcbay 1 day ago | root | parent | prev | next [–]

> we don't know if it needs to be done 'yesterday', within 6 months or within 3 years.

There are some signals one could use for guidance beyond the AI lab press release, eg. Google feels like it needs to be done by March 15th for Chrome, which signals they believe it isn't exactly a Stop-The-World critical risk of immediate exploit, but needs to be done uncomfortably aggressively.

reply

	
	
isomorphic 1 day ago | root | parent | next [–]

Yes; right from the press release:

> Anthropic and OpenAI are aggressively bringing forward the migration of our own systems from several years out to the first half of 2027, with critical systems finishing migration earlier.

To answer GP, I read that as "6 months" for regular systems and "yesterday" for critical systems. (1H2027 starts four weeks from now!)

reply

	
	
jryle70 1 day ago | root | parent | prev | next [–]

We promptly reported these weaknesses to the US government and have been working closely with them since then, including close consultation on what to disclose and when, while emphasizing the need to move responsibly and quickly. The government referred to these discoveries in its December 2 announcement.

Notice "what to disclose and when"?

As for what to do, CIOs can start with:

https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA...

Are you saying that isn't enough to get started?

reply

	
	
eikenberry 1 day ago | root | parent | next [–]

This just means the government is the incompetent one here (not surprising) but the poor messaging is the same.

reply

	
	
jryle70 1 day ago | root | parent | next [–]

> The whole thing is deeply unprofessional on the part of OAI and Anthropic.

I was responding to that. Whether the government is incompetent or not is another story.

reply

	
	
NitpickLawyer 1 day ago | root | parent | prev | next [–]

CIOs will listen to the NSA tho.

reply

	
	
otabdeveloper4 12 hours ago | root | parent | prev | next [–]

> The whole thing is deeply unprofessional on the part of OAI and Anthropic.

Their actual job is to pump AI tech valuations, and they're amazingly good at it. (Even if they're doing it in a wholly unethical manner.)

reply

	
	
medellin 1 day ago | root | parent | prev | next [–]

We would all have a lot more understanding if both companies hadn’t gone around claiming AGI for the last two years. The general security community has also been abusing the fud as well. We have very real issues but when you report them like a 13 year old angsty teen people lose all respect for you.

reply

	
	
dboreham 1 day ago | root | parent | next [–]

I'm pretty deep in this space but perhaps I need to get out more? I've never heard a lab claim AGI.

reply

	
	
delusional 1 day ago | root | parent | prev | next [–]

Isn't it more likely that the current administration is just holding the news while they figure out how to personally profit from it? I would say it is.

reply

	
	
diamondgeezer 1 day ago | root | parent | prev | next [–]

Agreed, it would definitely put me at ease if it's "only" n^1/3, 2^85 is still way too high a barrier for me to start worrying.

It does make me wonder if having all this vague posting will have negative economic impacts, people not trusting banks etc and causing a bank rush, its certainly made the news a few times in my country.

reply

	
	
michaelt 1 day ago | root | parent | next [–]

> 2^85 is still way too high a barrier for me to start worrying.

I agree that nobody's going to be spending millions and taking months to brute force my homelab SSH key.

But spending millions and taking months to brute force an SSL CA's key, or the code signing key for iPhone software updates? You don't even have to break the law - there's plenty of oil-rich nations who'll pay handsomely for tools to better spy on journalists and suchlike.

reply

	
	
anfilt 22 hours ago | root | parent | next [–]

I thought the iPhone boot ROM used RSA. if not I would consider this good news at least for iDevices that currently exist. Gets people back full control of their devices.

reply

	
	
jason_oster 1 day ago | root | parent | prev | next [–]

> I agree that nobody's going to be spending millions and taking months to brute force my homelab SSH key.

Me, too. I'm not bothered by the rumors for my personal use of ECC.

> But spending millions and taking months to brute force an SSL CA's key, or the code signing key for iPhone software updates?

That's why every service provider is rushing to PQC, no? So, if that's already the reality, what is your point? What have you added by stating the obvious?

reply

	
	
jiggawatts 22 hours ago | root | parent | prev | next [–]

That’s about the same as a gigawatt data center filled with the latest and greatest GPUs running for two months.

It’s not cheap, but within reach of state actors and major AI labs.

reply

	
	
amluto 20 hours ago | root | parent | next [–]

There’s always a constant factor, and this is solidly in the range where it matters.

Also, keep in mind that some cryptanalytic attacks are embarrassingly parallel and some are either more serial or need a lot of communication. And some need enormous amounts of memory.

Finally, there are single target attacks and multi target attacks, and the latter come in various types. Note that several ECC-related problems, including DLP, are randomly self-reducible, which rules out some types interesting of multitarget attacks.

reply

	
	
leafingensemble 23 hours ago | root | parent | prev | next [–]

Don't worry, the NSA has had around 10 years to build a 65MW box full of asics in Bluffdale Utah.

reply

	
	
gWPVhyxPHqvk 1 day ago | root | parent | prev | next [–]

It clearly has had an economic impact in the world of crypto; although debatable how much value is actually being lost there.

reply

	
	
bigbadfeline 1 day ago | root | parent | next [–]

> It clearly has had an economic impact in the world of crypto.

BTC has been falling for quite a while, the "impact" was just an excuse to accelerate the selloff. BTC is still way overvalued, people need excuses to run for the exits - it's a peculiarity of the formation of crypto valuations which has nothing to do with proper market discovery. "Value" isn't part of free-floating coins.

reply

	
	
travoc 23 hours ago | root | parent | next [–]

Is this copypasta from 2011?

reply

	
	
rkangel 1 day ago | root | parent | prev | next [–]

I think their strategy is sound for two reasons:

- I'd rather the state sponsored groups that were capable of running that much infrastructure didn't also know where to direct their research effort to gain the same knowledge. Any uncertainty is good here

- Speculating - but the researchers may have intuition that further discoveries in this are will be made and we're better getting onto PQC anyway. HNDL is a thing and that means that the earlier the better.

reply

	
	
gbcfghhjj 20 hours ago | root | parent | next [–]

That assumes that openAI and Anthropic have perfect security/ counter intelligence. I think a safer assumption is that this has likely already leaked out of them to other nation state level actors, and that this is yet more positioning to set up a regulatory moat.

reply

	
	
dizzant 1 day ago | root | parent | prev | next [–]

For anyone else wondering, that’s “Harvest Now, Decrypt Later”

reply

	
	
big-and-small 13 hours ago | root | parent | next [–]

Big percent of internet that is not hosted on AWS / Azure / Google Cloud / Oracle Cloud is behind Cloudflare. No decryption needed.

reply

	
	
dogma1138 1 day ago | root | parent | prev | next [–]

Are there any states capable of HNDL on a global scale other than the US? And even the US is only really able to do so because so many of the services people use are US based.

reply

	
	
shwaj 1 day ago | root | parent | next [–]

The US can do it anywhere they can splice a fiber optic cable. They don’t need a back door into a data center, they can record and later decrypt any vulnerable TLS connection.

That would’ve been a huge effort to sift through and reconstruct into searchable data, but “luckily” we now have AI to help with that, at least a generation beyond what the public has access to.

reply

	
	
dogma1138 1 day ago | root | parent | next [–]

Splicing cables is much easier when it’s on your own soil and you might not even need to splice it but rather just “port mirror” the traffic because much of it flows through your exchanges.

Whilst splicing undersea cables is technically possible this isn’t something you can easily do not to mention the cost of doing and maintaining that tap.

Hence my assertion that it’s unlikely that anyone else can do it at scale.

reply

	
	
dspillett 1 day ago | root | parent | prev | next [–]

> I'd rather the state sponsored groups that were capable of running that much infrastructure didn't also know where to direct their research

Is it likely that state sponsored groups are so far enough away that they are going to be massively inconvenienced without this clue? There is far from zero chance that they aren't terribly off anyway, or maybe got there first and didn't vague-post about it on twitter⁰, as this is the sort of research that the intelligence agencies in those states will have been prioritising.

Would simply stating “X is not as safe as we previously thought, perhaps use Y instead” really give the other side such a significant leg-up that it is worth inconveniencing everyone else?

The cynic in me thinks that economic concerns are more significant in the matter: a number of powerful people in the industry and in politics have a fair amount of wealth tied up in crypto, as do many pension & other investment funds, so if the discovery makes the assumptions of the maths and risk factors there look less optimal then they don't want to upset that basket of eggs until some diversification can be done.

--------

[0] the site desperately trying to be known as X

reply

	
	
craftsman 1 day ago | root | parent | next [–]

Regardless of how far away state-sponsored groups are from it is irrelevant. Giving any hint that improves their research focus is a net loss regardless of their distance from it.

> Would simply stating “X is not as safe as we previously thought, perhaps use Y instead” really give the other side such a significant leg-up that it is worth inconveniencing everyone else?

That's what they did by saying that they "found weaknesses in some of the cryptography that protects the internet," and that "We strongly support the government’s call to speed up the move to post-quantum cryptography."

I don't think it's cynical to say that economic concerns are a big part of what's going on. There's really nobody who has an interest in "upset[ting] that basket of eggs," other than adversaries. I don't think it is only "a number of powerful people in the industry and in politics." If you have a checking account, get your pay electronically, have some savings, a retirement fund, pension, etc, you really don't want that disrupted.

reply

	
	
dspillett 1 hour ago | root | parent | next [–]

> Regardless of how far away state-sponsored groups are from it is irrelevant. Giving any hint that improves their research focus is a net loss regardless of their distance from it.

Why is everyone so convinced that they are likely to be far enough behind that it matters, though? Is there evidence, or is it just an assumption that this is the likely situation?

reply

	
	
buildbuildbuild 8 hours ago | root | parent | prev | next [–]

This week has demonstrated that advance knowledge of possible cryptography weaknesses is a huge potential advantage when trading cryptocurrencies. (See BTC’s recent crash related to the NSA announcement)

I wonder how insider trading rules apply to that. I won’t be the one to try to find out. Strange times we’re in.

reply

	
	
montagg 8 hours ago | root | parent | next [–]

Bitcoin is legally a commodity right? So it’s more like whether knowing where a lot of buried gold is versus insider trading.

reply

	
	
Hydraulix989 7 hours ago | root | parent | next [–]

More like knowing that a massive gold mine had been discovered before everyone else, or that a new product requiring gold in its manufacturing will be launched.

reply

	
	
izend 1 day ago | root | parent | prev | next [–]

I believe the reason is that if they announce what they discovered, people will realize that the NSA knew since 2015.

reply

	
	
nickysielicki 19 hours ago | root | parent | prev | next [–]

It’s healthy and normal that NSA/NIST and USG in general has the ultimate authority to dictate the timeline here. These are US companies and they owe it to the US government to make sure it doesn’t put service members lives or state secrets at risk. It’s really that simple. I’m willing to bet that they’ve been humbled by this and are acting in good faith.

It would be deeply irresponsible to jump ahead of when they say they’ve audited their risk profile and are ready to go.

reply

	
	
bluegatty 9 hours ago | root | parent | prev | next [–]

It's not that N/2 to N/3 is the fact that AI is not enabling people to do those kinds of things that is the concern.

Aka about trajectories, not current state.

reply

	
	
satvikpendem 1 day ago | root | parent | prev | next [–]

I'm surprised that the NSA, without LLMs, more than a decade ago, had figured it out when tons of mathematicians outside of the intelligence community had been also working on it and similar problems. Is there a precedent for this?

reply

	
	
dualvariable 1 day ago | root | parent | next [–]

Yeah, the DES S-boxes were handed down by the NSA and later discovered to be resistant to differential cryptanalysis--indicating that the NSA discovered it before public mathematicians did.

But that doesn't mean that they're always two steps ahead of the public and that they couldn't be surprised by something coming out of OpenAI/Anthropic.

There's also a middle road where the NSA "bet" correctly that 256-bit EC crypto would be vulnerable to a non-galactic N/3 bit attack, but didn't actually have the attack themselves. Signs of them dropping P-256 for P-384 may just mean that they were acting conservatively on the basis of the publicly-known galactic N/3-bit attack.

reply

	
	
jasonwatkinspdx 1 day ago | root | parent | prev | next [–]

I believe the NSA is the single largest employer of mathematicians in the world. So maybe not that surprising.

reply

	
	
bluGill 1 day ago | root | parent | next [–]

They are the largest single-employer, but the vast majority of mathematicians don't work for the NSA.

They are secretive though and so we have no clue exactly what they know or don't. Most mathematicians by contrast are publishing in public and so the NSA knows pretty much everything everyone else knows. Encryption is very important to lots of real world things and so there are lots of public mathematicians publishing and it's generally suspected the NSA doesn't know much more than we do but they probably know something.

reply

	
	
Greed 1 day ago | root | parent | next [–]

They don't know much, but "it is generally suspected that they know something"? I sure hope so! Surely we're not wasting all of those tax dollars to be at parity with poorly funded public institutions.

reply

	
	
techpression 1 day ago | root | parent | prev | next [–]

And they’re pretty well funded and connected, if someone needed massive amounts of compute for something I’m quite sure the NSA knows how to get it.

reply

	
	
adastra22 1 day ago | root | parent | prev | next [–]

The NSA knew about "asymmetric cryptography" (what we'd call public-key cryptography) since the 1950's. They've always been far ahead of the outside world. It was the main draw of working there, which until very recently most (by numbers) cryptographers in America did.

reply

	
	
coliveira 1 day ago | root | parent | next [–]

Why the "until very recently"? They probably increased those numbers in recent times.

reply

	
	
adastra22 1 day ago | root | parent | next [–]

Because cryptography is now mainstream. It protects our internet communications, and as a result there are cryptographers employed and supported at public institutions, paid with public grants or industry support, and no-longer-niche conferences and trade shows. This is without even considering the substantial boost to cryptography that the cryptocurrency boom provided.

reply

	
	
DoesntMatter22 1 day ago | root | parent | prev | next [–]

Probably not. The top people can Make millions which the nsa won’t pay

reply

	
	
15155 1 day ago | root | parent | next [–]

Academia doesn't seem to have any issue finding willing participants despite not paying well.

reply

	
	
ptero 23 hours ago | root | parent | next [–]

Tenure positions in US academia (at least in most PhD granting institutions) pay well and are very comfortable.

reply

	
	
drnick1 21 hours ago | root | parent | prev | next [–]

Academia pays with job security and a light workload after tenure.

reply

	
	
lern_too_spel 18 hours ago | root | parent | prev | next [–]

Academics can serve on the boards of their students' companies as well as do contract work, all based on their public profile as academics. A mathematician working full time at the NSA cannot do that. The best they can do is leave and charge the government much more as a private contractor.

reply

	
	
jason_oster 1 day ago | root | parent | prev | next [–]

Occam's razor: The simplest explanation is that the NSA did not make this discovery a decade ago. They simply deemed that 128 bits of security strength is unacceptable for National Security Systems as part of the transition from Suite B to CNSA [1].

One detail that seems to be lacking from these conversations is that CNSA dropped many more algorithms, including AES-128 and SHA-256. All three algorithms (SHA-256, AES-128, and P-256) are assumed to provide 128 bits of effective security strength. Dropping them at the same time is reasonable assuming that 128 bits of security strength is not acceptable for use in National Security Systems. The NSA specifically said they dropped these algorithms for concerns over advancements in quantum computing at the time the change was made.

We don't need to go into conspiracy-brained territory to explain any of this. The NSA has not magically known how to break ECC all this time. They are just cautiously making rational decisions based on their threat model.

The NSA isn't stupid. They know that security through obscurity does not work [2].

[1]: https://pomcor.com/2016/02/09/nsas-faqs-demystify-the-demise...

[2]: https://catless.ncl.ac.uk/Risks/25.71.html#subj19

reply

	
	
leafingensemble 22 hours ago | root | parent | next [–]

> They simply deemed that 128 bits of security strength is unacceptable for National Security Systems as part of the transition from Suite B to CNSA [1].

Doesn't check out, CNSA 1.0 retained 128 bit strength DH and RSA.

reply

	
	
ACS_Solver 1 day ago | root | parent | prev | next [–]

The total number of mathematicians in the world isn't that huge, they're not like software engineers. Only a subset of mathematicians work in fields that would be useful in crypto. The NSA is the world's largest employer of mathematicians and has an essentially unlimited budget. Give lots of mathematicians the task of working on cryptography and cryptanalysis, without having to write grant proposals or other administrative trivia of academia, and give them a team of programmers who can implement experiments or run computations on supercomputers, then it's quite likely they will be years ahead of public research. It also helps that NSA mathematicians get to read all academic research but don't publish their results.

And other countries with the capability to do this sort of research probably also snap up quite a few mathematicians capable of this sort of work. I'm sure China's MSS or Israel's Unit 8200 have also made some discoveries ahead of the public community.

reply

	
	
wjnc 1 day ago | root | parent | prev | next [–]

I would say: Manhattan Project and project Ultra (Enigma). In the sense that an organization with ample funding, serious brainpower, time and a clear mission can create a circumstances where they can outperform. Math is (or: was) a game for prodigees. But that is not neccesarily the best form of cooperation.

reply

	
	
abnry 1 day ago | root | parent | prev | next [–]

Where is the source of this rumor that the NSA had already figured this out?

reply

	
	
curt15 1 day ago | root | parent | prev | next [–]

Were there actually tons of mathematicians outside the intelligence community working on it? Outside a handful of university maths department or the NSA, who would be paid to work on such problems?

reply

	
	
layer8 1 day ago | root | parent | prev | next [–]

I’m rather doubtful myself, but the possibility can’t be excluded.

reply

	
	
kikokikokiko 1 day ago | root | parent | prev | next [–]

I'm more inclined to believe that the NSA was the one responsible to steer the standard setting bodies towards the encryption algos they already knew had flaws, and not the other way around. It's a lot easier to create something with a backdoor preinstalled and make it the standard, than to try and find a flaw after the fact.

reply

	
	
adrian_b 1 day ago | root | parent | next [–]

NSA will always attempt to weaken the cryptographic standards, but they are nonetheless limited by the fact that they must avoid making them so weak as to make possible the discovery of the weaknesses by adversaries.

Today, NSA must take into consideration the fact that anything that has been discovered by OpenAI and Anthropic with LLMs is likely to have been discovered or to be soon discovered by China too.

OpenAI and Anthropic may have obtained some hidden cryptographic results that could be important, but among the public announcements those made by Chinese are much more impressive than anything shown by OpenAI/Anthropic, i.e. they have broken a great number of candidates to recent cryptographic competitions including several proposed quantum-resistant algorithms, and also even a winner at such a competition, and also a new cipher proposed by NSA.

Therefore I do not think that NSA is pushing the adoption of certain quantum-resistant algorithms (ML-KEM and ML-DSA) because they know how to break them, because if that had been the case they should have been afraid that whatever attack they know now, it will soon also be discovered by China, which could then hack unimpeded all US "National Security Systems".

Thus I think that the promotion by NSA of the "Commercial National Security Algorithm (CNSA) Suite 2.0" is done in good faith, so those algorithms are secure enough for most purposes, even if they are not the best.

reply

	
	
tptacek 1 day ago | root | parent | next [–]

NSA has demonstrably and repeatedly strengthened cryptographic standards. The last time they "attempted to weaken" a standard was back in the 1970s with DES. 25 years ago, just after the conclusion of the key escrow debate, they inserted a backdoor into standards, but even that backdoor was cryptographically strong. Since then, we have repeated counterexamples to your claim:

* AES, selected by NIST with NSA's approval, remains the gold standard for bulk encryption.

* SHA2, NSA's response to SHA1, is so solid JP Aumasson believes it may never be broken.

* SHA3, selected by NIST with NSA's approval, is a European academic cryptography artifact.

* P-256 was until last week the best known classical-setting mainstream key exchange; implementations caught up to the engineering improvements in Curve25519, and we now know conclusively where the seeds came from (spoiler: benign and dumb).

People will read this and assume I'm saying "you should trust NSA". I don't believe that. A healthy distrust of NSA is a good thing. But it's also important to understand how the world actually works, or you'll end up saying things like "every NSA-approved standard has been weakened", and this is how you end up doing block cipher cascades and SRP.

Everything would be so much easier if NSA could simply be counted on to fuck everything up. But they can't. Cryptography is hard, and to reason about it, people need to actually learn at least a little bit of cryptography math; heuristics like the one you propose here are always counterproductive.

reply

	
	
anfilt 21 hours ago | root | parent | next [–]

I think the big part of the tension is the NSA has two jobs when it comes to data security and protection.

1. Gather intelligence on non-domestic entities.

2. Protect domestic entities from foreign entities trying to do the same.

The question basically Comes down to which of those two you think they value more. The thing is they probably know if you back door something and you’re using it and that back door ever leaks or is found out you have also compromised your self.

reply

	
	
ThePowerOfFuet 14 hours ago | root | parent | prev | next [–]

>The last time [the NSA] "attempted to weaken" a standard was back in the 1970s

Incorrect.

https://en.wikipedia.org/wiki/Dual_EC_DRBG

reply

	
	
adgjlsfhk1 1 day ago | root | parent | prev | next [–]

Dual EC drbg?

reply

	
	
charcircuit 21 hours ago | root | parent | next [–]

Conspiracy theories about backdoors excusing doesn't mean it's weaker.

reply

	
	
adgjlsfhk1 20 hours ago | root | parent | next [–]

It's a protocol that clearly can have a backdoor inserted, that has no reasons to exist (because it's a slow and not very random RNG), which the NSA payed $10 million to get included as a default for several projects. Oh and the NYT has said they've seen in some of the unpublished Snowden documents that it has a backdoor.

reply

	
	
tptacek 17 hours ago | root | parent | next [–]

Everybody understands Dual EC to be a backdoor now. This isn't a live debate.

reply

	
	
charcircuit 17 hours ago | root | parent | next [–]

It is a debate because there is 0 evidence that it is backdoored. It is all just speculation.

reply

	
	
charcircuit 17 hours ago | root | parent | prev | next [–]

>Oh and the NYT has said they've seen in some of the unpublished Snowden documents that it has a backdoor.

I can not find any evidence that this claim "NYT saw a document that Dual_EC_DRBG is backdoored" is true.

reply

	
	
adgjlsfhk1 17 hours ago | root | parent | next [–]

https://projectbullrun.org/dual-ec/documents/dual-ec-2015073... quoting the NYT:

Classified N.S.A. memos appear to confirm that the fatal weakness, dis- covered by two Microsoft cryptographers in 2007, was engineered by the agency. The N.S.A. wrote the standard and aggressively pushed it on the international group, privately calling the effort “a challenge in finesse.

reply

	
	
charcircuit 13 hours ago | root | parent | next [–]

"appear to confirm" means it is speculation.

reply

	
	
Randalthorro 3 hours ago | root | parent | next [–]

No, appear to confirm is exactly the right language here.

The memos themselves aren't written to confirm it nor are they verified by the NSA. But the ones seen by NYT do appear that they confirm it.

"Confirming" would need a memo/admission by the NSA.

reply

	
	
adrian_b 1 day ago | root | parent | prev | next [–]

As I have already said, NSA has an ambivalent attitude against cryptographic standards, so indeed there are examples for both actions, when they have strengthened standards and when they have weakened standards.

Whether they have more often strengthened or weakened is debatable.

Your examples are not very good, because NSA has not contributed to Rijndael (AES) and Keccak (SHA3), it has just accepted these 2 good algorithms to be standardized, so it neither strengthened nor weakened the AES and SHA3 standards.

SHA3 has no relationship whatsoever with the European academic environment. Its origin comes from the European industry, more precisely from European manufacturers of embedded micro-controllers, for automotive and industrial applications.

The BDAP team, i.e. Guido Bertoni, Joan Daemen, Gilles Van Assche & Michaël Peeters, are employees of NXP Semiconductor and STMicroelectronics. This background explains why SHA3 is optimized for a hardware implementation in ASICs, and not for a software implementation.

I agree about the excellent strength of SHA2, which was developed by NSA, but it was not "NSA's response to SHA1", because SHA-1 had also been developed by NSA, but at a time when they had much less experience in designing one-way hash functions.

The original SHA from 1993 was just a slightly improved MD4. It had some serious defects, which were discovered internally by NSA before any widespread use of SHA, so the original standard was replaced after a couple of years by the corrected SHA-1, which resisted many more years until becoming broken.

After the standardization of AES, there was the obvious problem that there existed no standard one-way hash function with a strength comparable with AES, because SHA-1 was much weaker, so NSA solved this by designing SHA2, which offers a range of hash functions strong enough to be paired with the various variants of AES (originally also a variant to be paired with Triple-DES, which was deprecated later), and by that time they had learned how to design a good one-way hash function.

reply

	
	
tptacek 1 day ago | root | parent | next [–]

I don't think these rebuttals are really at all responsive to what I wrote. There are conspiracy theories about SHA-1 and the NSA's "tweaks" to it, and you've conceded that they're bogus by acknowledging that NSA's last mainstream NSA-authored standard has excellent security.

As of like 20 years ago, there will likely never again be an NSA-authored fundamental cryptography standard. The AES competition was too successful, and NSA's reputation is too complicated. NSA's influence on cryptography is now measured through their influence on open cryptography competitions.

You say there are examples "in both directions". I put up DES from the 1970s, and SHA2 from 2002. What are your other examples? What do you have besides Dual EC? Examples where NSA took a standard we all ended up using and depending on and weakened it. Do you have another example?

reply

	
	
adrian_b 1 day ago | root | parent | next [–]

Since the standardization of AES, NSA has mostly laid low, but before that, for a decade there had been a continuous fight between NSA and those who wanted to use cryptography freely.

Fortunately, at that time there were in USA many more people willing to fight for their rights, and also the justice was much less biased and much less obedient to the executive than today.

One could write a book describing everything that NSA did during that time. There was the failed attempt to impose the universal use of the Skipjack cipher and of its Clipper implementation. There were the Internet browsers with crippled RC2 and RC4 ciphers. There were lawsuits, attempts to block some publications at conferences or in books.

More specifically and more recently about attempts to weaken standards, I have seen many very questionable decisions during the standardization work for the creation of some of the IEEE standards for cryptography, and some have wondered whether those were attempts to weaken those standards, but in such cases it is pretty much impossible to distinguish honest mistakes or instances of incompetence, from intentionally trying to make the standard weaker.

reply

	
	
tptacek 23 hours ago | root | parent | next [–]

I'm noticing that you're not giving me examples of the phenomenon you claimed.

reply

	
	
adrian_b 12 hours ago | root | parent | next [–]

I have given FIPS 185 (Skipjack) as an example of a weak standard not included in your list of 2.

reply

	
	
tptacek 4 hours ago | root | parent | next [–]

Skipjack. The Clipper chip cipher. That's the best you've got?

So basically, you were wrong. That's fine! I'm wrong all the time. But: NSA does not consistently weaken cryptographic standards. Which is my point: everything would be easier if they did, because you could just do the opposite of whatever they say. But you can't, because sometimes what they're saying is "replace MD5 with SHA2".

reply

	
	
leafingensemble 22 hours ago | root | parent | prev | next [–]

Extraordinary. USG has repeatedly weakened, sabotaged and hacked cryptographic systems for decades!

Crypto AG - Swiss global leader in cryptography. Owned by USG and sold compromised encryption until 2018.

40 bit limit on US TLS/SSL exports. Weak on purpose.

RSA. USG paid a $10m bribe to RSA Security to distribute Dual_EC_DRBG. Confirmed to be compromised by USG in snowden files.

Extended Random TLS. Designed to trigger the Dual_EC_DRBG compromise.

This speculative attack (subexponential in ecc) - in 2015 NSA randomly advises companies they don't need to move to P-384 any more. Bizarre at the time.

reply

	
	
late2part 16 hours ago | root | parent | prev | next [–]

Margaret Salter Jerry Solinas

reply

	
	
jMyles 22 hours ago | root | parent | prev | next [–]

Well, we'll see if R-1 and K-1 are equally affected.

reply

	
	
webXL 14 hours ago | root | parent | next [–]

Yep, in 3-6 months at the latest.

reply

	
	
SoftTalker 1 day ago | root | parent | prev | next [–]

Why do we assume the NSA didn't have LLMs or something similarly powerful a decade ago? They have the largest compute clusters in the world.

reply

	
	
sneak 21 hours ago | root | parent | next [–]

No, they do not.

reply

	
	
hn_submit 16 hours ago | root | parent | prev | next [–]

Because, unlike in the movies, they're not all-powerful.

reply

	
	
martheen 1 day ago | root | parent | prev | next [–]

DES S-boxes perhaps?

reply

	
	
bentt 1 day ago | root | parent | prev | next [–]

The undercurrent of any such announcement is that it's today's announcement, and there will be more. All of these things are not points, but lines (and often, curves).

reply

	
	
KingMachiavelli 1 day ago | root | parent | prev | next [–]

There are two reasons not to be explicit.

1. If they say the only finding is that "EC curves are now only 1/3 equivalent not 1/2 as before" then big orgs have perhaps even less reason to move off non-PQC algorithms. If p256 is so insecure as to be deprecated then p384, while sufficiently strong, is less secure than it was last month. If PQC wasn't a priority then, how would it become a priority now. I agree the ambiguous statement "AI has found substantial security flaws in existing encryption" is less-than-honest but it's all we could know if some other real advisory found this before us. This is 100% a trial run because we can anticipate further improvements in 2028.

2. If we assume only the AI-labs and maybe US-gov(NSA) have this new EC attack. If they say explicitly the outcome of the new attack, that drastically reduces the search space for advisories to direct their AI and funding towards. Making the outcome ambiguous and even leaving hints that RSA is affected means that advisaries must devote resources to each possible avenue which slows them down significantly. Heck, the sha256 of the paper was leaked and that was enough for someone to brute force the title. If I say definitively that p256 has now ~85 bits of real security - there's very few mathematical ways for that to be the case. I suspect we are weeks away from knowing the exact finding of the AI labs. Worse case scenario is that someone else finds a even better attack faster... imagine p256 gets downgraded to 1/4 within the next year? Does it become feasible for small nation states to attack directly?

reply

	
	
layer8 1 day ago | root | parent | next [–]

Re 1, I would see this a misuse of secrecy to push PQC. PQC should be promoted on its own merits, not under false pretenses with a fake bogeyman. What we can anticipate crucially depends on what is mathematically possible, which is unknown. We have almost no basis on which to speculate which further advances are possible.

Re 2, the current speculation is already enough for other parties to focus on that. The premise is that the information gets out via the rumor mill in any case. And in that case, if there is no immediate practical vulnerability, it’s better to have clarity about what has been discovered.

reply

	
	
cowlevel 1 day ago | root | parent | next [–]

Re re 1, the NSA is an intelligence agency. They are expected to be skilled at manipulating opinions.

reply

	
	
octoberfranklin 22 hours ago | root | parent | prev | next [–]

Re 1, I would see this a misuse of secrecy to push PQC.

That is precisely what is happening here. It's case 1, and yes secrecy is being misused. This is NSA we're talking about; misusing secrecy is what they've been doing for ~20 years now.

Also I don't agree with GP that this is acceptable, but they shouldn't be downvoted for pointing out this possibility.

reply

	
	
dijit 1 day ago | root | parent | prev | next [–]

Not permitting people knowledge in order to manipulate them to what you believe is right is robbing people of their own autonomy in weighing trade-offs.

I can't in good conscience support it if this is the case.

reply

	
	
demosthanos 1 day ago | root | parent | prev | next [–]

If you'll forgive me for dropping into Redditspeak for a second: username checks out.

I concur with the others that if this is the motivation it's a bad one. What you're essentially saying is that they're lying and obfuscating to push an adjacent policy agenda because rational actors would not treat the real story as relevant to the PQC migration timeline.

If that's true, I have a hard time seeing why that behavior is okay and justified.

reply

	
	
stouset 1 day ago | root | parent | prev | next [–]

> that rather strengthens the relative position of RSA

Maybe in theory, but nobody should be deploying new systems with RSA in 2020, much less 2026. It’s slower, requires far more complex code, and the number of ways to subtly introduce catastrophic vulnerabilities is large.

Multiple credible parties are encouraging everybody to jog—not walk—to the exit doors and migrate to PQC.

It frankly doesn’t matter if you’re on either RSA or ECC at this point. Both should be considered to have their days very numbered. Clinging onto RSA because it might it have an edge against an algorithmic break is likely going to leave you in the position of having to run urgently to the exits at some point in the foreseeable future.

reply

	
	
metalspot 23 hours ago | root | parent | next [–]

RSA is relatively simple, well understood, and has stood the test of time. PQC is way to complex and untested to be trusted. Hybrid RSA + PQC is the only thing that makes sense from a standards compliance perspective.

reply

	
	
octoberfranklin 22 hours ago | root | parent | next [–]

No, implementing RSA securely is not simple at all. It is a ridiculous minefield.

The math behind RSA is simple, but the attacks against poorly-chosen secret keys and poor implementations are extremely subtle.

RSA should be taught to students as their first asymmetric crypto algorithm, and probably always will be. But nobody should start using it where it was not already in use.

reply

	
	
metalspot 12 hours ago | root | parent | next [–]

Nobody is talking about implementing it from scratch. We have 50 years of discovering the "extremely subtle" implementation defects that can break it, and open source references for correct implementations, which is the entire point.

You think there are no subtle weaknesses in PQC algos or implementations? Who even knows. Get back to me in a few more decades and we will see.

reply

	
	
stouset 21 hours ago | root | parent | prev | next [–]

Sweet summer child.

reply

	
	
pants2 1 day ago | root | parent | prev | next [–]

Can't RSA be implemented in only 7 lines of code? Not sure how that computes with your statement

reply

	
	
cvwright 1 day ago | root | parent | next [–]

The connection to the parent post is that the 7-line “textbook” version of RSA is the one that’s vulnerable to all kinds of things that aren’t obvious when you sit down to type in those 7 lines.

reply

	
	
mswphd 1 day ago | root | parent | prev | next [–]

Not in the slightest. Getting

1. Constant time bigint arithmetic, and

2. The padding scheme (which has had MANY issues over the years)

Done correctly is relatively complicated. But a shitty insecure version of RSA is easy to write.

reply

	
	
stouset 23 hours ago | root | parent | prev | next [–]

Not even close.

First, that seven lines of code includes a bignum arithmetic library, but the ones shipped with your language are not constant-time and not suitable in any way, shape, or form for use in cryptographic code.

Then it’s a pain in the ass and slow to encrypt large messages so literally nobody uses RSA to do so. They generate a symmetric key and use that to encrypt the message then use RSA to encrypt the symmetric key.

With both of those you’ve managed to get to a minimally useful but still laughably insecure RSA implementation.

reply

	
	
ironborn123 1 day ago | root | parent | prev | next [–]

lets be realistic. these things cant be discussed in the open the way you propose.

the statement is pretty clear the weaknesses are different from the quantum quasi poly algo for lattices. it is almost certainly pointing to ecc or rsa, and given the other clues over last few days, ecc with lower key sizes is particularly vulnerable.

reply

	
	
tsimionescu 1 day ago | root | parent | next [–]

Compeletly false. Previous algorithmic advancements were very much discussed in public.

reply

	
	
jryle70 1 day ago | root | parent | next [–]

Such as?

reply

	
	
mswphd 1 day ago | root | parent | next [–]

Complete break of binary field finite field DH was done in public by academics. Development of the various NFS variants was done in public. SHA1 attacks. Shor’s algorithm.

Nondisclosure is rare but happens. Main example is the NSA tweaking DES’s S-boxes to be resistant to (non publically known at the time ) linear/differential cryptanalysis

reply

	
	
la_fayette 1 day ago | root | parent | prev | next [–]

Kerckhoffs's Principle?

reply

	
	
layer8 1 day ago | root | parent | prev | next [–]

Your second paragraph isn’t saying anything new. And clearly we already are discussing a potential scenario (the “most promising hypothesis” above) in the open, just with a lot of uncertainty. If that scenario is factual, it would be much better to remove the uncertainty from that discussion.

reply

	
	
intrasight 1 day ago | root | parent | next [–]

My guess is that there's no removing that uncertainty. If there was more information, it would've already leaked. This is the real world after all.

reply

	
	
quotemstr 1 day ago | root | parent | prev | next [–]

There is no such thing as math which must be kept secret.

reply

	
	
ironborn123 1 day ago | root | parent | next [–]

Well this is no longer Hardy's world where number theory was pure and fun and had no applications.

Number theory has consequences in the real world and our intellectual curiosity can wait a bit.

reply

	
	
intrasight 1 day ago | root | parent | prev | next [–]

I agree. There's no secrets here. This is just Hanlon’s Razor in action.

reply

	
	
traceroute66 1 day ago | root | parent | prev | next [–]

> it is almost certainly pointing to ecc or rsa,

"almost certainly" based on what ? Oh yeah, that's right ... rumor and conjencture !

> and given the other clues over last few days,

And why the hell should any professional be doing anything on the basis of "clues" ?

We're not playing a game of Cluedo here.

reply

	
	
copperx 1 day ago | root | parent | prev | next [–]

> lets be realistic. these things cant be discussed in the open the way you propose.

So there's some merit to security by obscurity, after all.

reply

	
	
TeMPOraL 1 day ago | root | parent | next [–]

Always has been.jpg.

Obscurity is the foundation of security, because security is fundamentally about costs and risk, and obscurity increases risk for the attacker.

It's only the "cyber" flavor that seems to be against "obscurity", but even this mindset was primarily meant to get people to use common cryptography tech that's provably secure to a degree, vs. rolling out their own crypto. In this sense, the "security by obscurity" equivalent in the real world would be going Home Alone on your business instead of installing an alarm and hiring a security company.

reply

	
	
Randalthorro 4 hours ago | root | parent | next [–]

Security by obscurity fails when you get targeted.

It also is often used to try to avoid doing real security.

reply

	
	
dualvariable 1 day ago | root | parent | prev | next [–]

> lets be realistic. these things cant be discussed in the open the way you propose.

I mean, we're already openly discussing them...

The bet seems to be that it is this non-galactic N/2->N/3 attack, and it has already started to tank Bitcoin, which is around $500B in crypto market cap erased.

Being secretive about it is only fuelling speculation that the point of the secrecy is to manipulate markets. If the attack is still highly impractical but non-galactic, then the Bitcoin price can be expected to rebound when the details actually leak, and trading on that information will be profitable. Or alternatively, if it really is fatal to Bitcoin, now is the time to load up on short positions. Either way, it will be highly profitable to those currently sitting on all the information.

reply

	
	
WinstonSmith84 23 hours ago | root | parent | next [–]

Assuming the article is correct, the math is simple: an attack is estimated to cost $100m in average. Each Satoshi era wallet worth hacking has 50BTC each. So in order to make a return on the attack, BTC price would have to be at the very least at $2m... And that's assuming of course that the market would not tank as a result of the hacker moving coins, so certainly BTC would have to be far above $2m... We are very, very far away at the moment.

There is more than a 10x safety margin at the moment - arguably more like 50x to 100x.

reply

	
	
dualvariable 22 hours ago | root | parent | next [–]

The Binance cold storage wallet holds 248,598 BTC (appx $10B even after the recent drop), and there are others worth 164,878 BTC and 157,010 BTC. There are roughly 40 addresses which hold over 23,000 BTC or about $1B at today's prices.

And my estimates are that it takes 10^-9 J to do one secp256k1 operation, and so 2^85 comes in around 10 TWh or around a billion dollars of electricity to attack a single wallet.

Those numbers are uncomfortably right in the same ballpark, and I wouldn't assume there's any margin unless someone has better napkin math than I do.

reply

	
	
xorcist 8 hours ago | root | parent | next [–]

Surely it is that way only because Binance once deemed it safe. You cannot expect things to stay the same when there is uncertainty about how the attack cost. That is most likely already not Binance's only wallet, and they would choose to keep that balance over a thousand, or ten thousand, wallets instead. The attack cost goes up correspondingly. There is no reason to suppose that the people operating Binance are stupid or incompetent. This is probably not how Bitcoin fails.

reply

	
	
nullc 6 hours ago | root | parent | prev | next [–]

under your model binance can thwart that attack by splitting their funds into 20 or more keys at a cost to them of a few cents... :P

(I believe their wallet is already spread across many keys, but I can't be bothered to go looking to find out)

A couple times in the past I tried to get wallets to auto split change when it was over some large threshold like 50 BTC. It improves coin selection efficiency to have more choices, and there is hardly much concern with output set bloat with a threshold that high. Sadly I wasn't successful on that one. :P

Terminology nit: A bitcoin wallet is a bag of keys, ideally each key gets used once (though often people reuse them). In any case, your target domain is per key, not per wallet. The bagness of a wallet is mostly not visible to users, so wallet software could transparently break up coins across many keys without a usability change. If the threshold is reasonably high (e.g. tens of bitcoin), the increase in transaction costs would be utterly insignificant.

That's a low cost mitigation that could be taken now for very large outputs-- though it's only helpful if there are not significant batching gains or a low marginal cost per additional key in the attack. (It's also not a meaningful help at smaller amounts, because if the attack can economically reach too low systematic vulnerability will dominate and it won't matter so much that you secured yours).

reply

	
	
kccqzy 1 day ago | root | parent | prev | next [–]

If you want to load up on short positions as a retail investor, just beware of the old adage that the market can stay irrational longer than you can stay solvent. The AI-discovered non-galactic algorithm may take a year or two or three to be published or rediscovered by another AI lab that has no compunction on revealing it. Right now the market has already priced this in. During the intervening time the price may as well rise due to unrelated factors.

reply

	
	
dualvariable 1 day ago | root | parent | next [–]

> If you want to load up on short positions as a retail investor

I mean, did you bother to read what I wrote? Insiders will currently know what the likely damage to bitcoin is going to be--everyone else on the outside would be left guessing both as to the direction of the move and the timing. Those on the inside will know the timing and the very likely direction up or down. Retail 'investors' would be stupid to bet either direction. Which is almost the definition of insider trading pump and dump scams.

reply

	
	
kccqzy 21 hours ago | root | parent | next [–]

I did. In my comment the word “you” is a generic you, not addressed to you specifically. My comment is therefore directed at retail investors who want to short bitcoin, not you. https://en.wikipedia.org/wiki/Generic_you

In hindsight I should prefix my comment with “PSA” so it’s clear it isn’t directed to you.

reply

	
	
danso 1 day ago | root | parent | prev | next [–]

I never studied Bitcoin’s implementation details. But I’m surprised, after hearing enthusiasts brag that the blockchain (theoretically) would still exist after an apocalypse, that the encryption used isn’t something more far future proof

reply

	
	
Auracle 23 hours ago | root | parent | next [–]

Keep in mind there are other technical considerations and that Bitcoin is quite old now. Regardless, it’ll be fairly easy for Bitcoin to move to a new encryption scheme. The only tricky part is what to do about old wallets, particularly Satoshi’s.

The developers have a plan and I’m sure this lit a fire under their asses to implement it quicker. Unless there’s a lot more to this than rumors suggest, Bitcoin will be fine.

reply

	
	
hardolaf 1 day ago | root | parent | prev | next [–]

After the apocalypse, it doesn't matter how good the encryption because most of the computers will be gone.

reply

	
	
RobMurray 1 day ago | root | parent | next [–]

And even if not, it's only worth what people agree it's worth, which after an apocalypse would probably be 0.

reply

	
	
adw 1 day ago | root | parent | prev | next [–]

Is Bitcoin going to zero a real problem? Cryptocurrency has yet to be a solution for any real problem.

reply

	
	
charcircuit 21 hours ago | root | parent | next [–]

Personally it has solved the problem of.

1. Receiving money for a favor anonymously.

2. Paying for something after a site couldn't accept credit cards.

reply

	
	
dualvariable 1 day ago | root | parent | prev | next [–]

> Is Bitcoin going to zero a real problem?

for retail 'investors' who jumped into bitcoin, yes.

you can choose to only feel contempt for them, but that won't erase the fact that whatever savings they threw at bitcoin will evaporate, and that does have reverse-wealth-effect into the real economy. those people will not be buying the latest iphones or whatever next year.

and actually there is $1.5T of "wealth" tied up in bitcoin--you can argue that it is all fictitious, but until it evaporates the effects that it has on the real economy are very real. and the very evaporation will have real effects on the real economy--that liquidation will cause real bankruptcies and real losses on balance sheets.

and the fact that rich, well-connected insiders will have knowledge and be able to profit off of it will mean that once again rich people will profit off the trade, and retail investors will guess wrong and get fleeced. that is bad for wealth concentration and bad for the real economy that you live in.

reply

	
	
qwytw 1 day ago | root | parent | next [–]

> bitcoin will evaporate, and that does have reverse-wealth-effect into the real economy. those people will not be buying the latest iphones or whatever next year.

The people who they bought bitcoin from and the people who will no longer buy bitcoin in the future will though.

It's entirely zero sum, there is no value produced or lost (besides the extremely inefficient allocation of capital) just money moving around. It's entirely different from stocks on bonds in that sense.

reply

	
	
dualvariable 23 hours ago | root | parent | next [–]

> just money moving around.

that's all that the real economy is.

you be a total nihilist about it all being fake, but it did kind of build everything around you, and at the end of the day, people depend on it for their food and shelter.

the wealth effect from bitcoin is exactly the same.

if it goes to zero, there will be real suicides from people who funnelled their savings into it, only to see it all disappear.

reply

	
	
qwytw 3 hours ago | root | parent | next [–]

No, that might be a significant part of it but but the core of the "real" economy is based on actual value being created through goods and services being produced.

> you be a total nihilist about it all being fake

Where is that coming from? I mean not even bitcoin is "fake" despite being a net negative economically.

> the wealth effect from bitcoin is exactly the same.

There is no wealth effect, for someone to get rich from bitcoin someone needs to buy it from them, then the money of that person is frozen until they sell it etc.

reply

	
	
Eridrus 1 day ago | root | parent | prev | next [–]

Yeah, the ambiguity is extremely unhelpful.

reply

	
	
eukara 1 day ago | root | parent | next [–]

Gotta make time so your friends and insiders can make moves in the market.

reply

	
	
b112 1 day ago | root | parent | prev | next [–]

Multiple things shut down, banks, service providers, air traffic control, NSA, all offline for emergency security updates.

Basically the backbone of US society and government.

Then not even a couple of weeks later, this is announced.

I think whatever this is, is significant enough, that they didn't even want a hint of it released, or to tell anybody to be prepared, until they had already mitigated everything.

This post from Anthropic hints at that, because they've been working with the government a while on this.

reply

	
	
Pokepokalypse 15 hours ago | root | parent | prev | next [–]

I think that the problem is that the same government agency who uses the term "SI", is also telling the selected industry dominant players to "not share information publicly" about the exact nature of the finding.

This is a return to the policies of the 1990's where it was illegal to export cryptography with greater than 56 bit key lengths. This kind of thinking was proven to be counterproductive. But this is what you get when you elect a president who is not just 80 years old, but mentally deranged, and criminally insane.

reply

	
	
wood_spirit 1 day ago | root | parent | prev | next [–]

The incentives don’t align. There is a public good aspect but also a brand narrative and stock price aspect sadly.

reply

	
	
kazinator 1 day ago | root | parent | prev | next [–]

> Nothing is gained by uncertainty

There are ways to profit from other people's uncertainty.

reply

	
	
SoftTalker 1 day ago | root | parent | next [–]

In fact this is the underpinning of most marketing.

reply

	
	
leonvoss 23 hours ago | root | parent | prev | next [–]

>Nothing is gained by uncertainty in such a critical technology,

What do you mean? A lot of Fear and Doubt is gained by uncertainty. This is very useful for elect insiders who want to make money by shorting Bitcoin and correlated assets. Which I'm sure all of these elect, special insiders are doing!

reply

	
	
platinumrad 1 day ago | root | parent | prev | next [–]

The labs benefit from non-experts (like AP and WSJ reporters) making as big of a deal as possible about their capabilities, whatever they actually are.

reply

	
	
Keyframe 23 hours ago | root | parent | prev | next [–]

Even more so if the new algorithm was already known to the NSA for over a decade.

I was always under the impression that whatever hardware and software is running at Bumblehive is capable of breaking whatever publicly we are using en masse, more or less.

reply

	
	
gbcfghhjj 20 hours ago | root | parent | prev | next [–]

It's better for OpenAI and Anthropic to continue making the case that only they can be trusted and the government needs to regulate the industry. AKA build them a nice big moat.

reply

	
	
kromokromo 21 hours ago | root | parent | prev | next [–]

Just speculating on the “why didn’t the just say so”.

Because the US had become a full blown attention economy where CEOs has become almost theatrical in the way they communicate.

reply

	
	
DrewADesign 23 hours ago | root | parent | prev | next [–]

> Nothing is gained

Well, nothing except buzz, mystique, a sense of awe about their products, the urgency to regulate open weight models out of the market, intimidation, renewed credibility for the people crowing about extinction, a renewed sense of relevance as more investors start worrying about their lack of moat… so there’s no benefit to us, but surely nobody thinks they actually care about that, at this point, right?

reply

	
	
Salgat 20 hours ago | root | parent | prev | next [–]

I don't understand what the danger is with just announcing the actual truth so we can have time to migrate. This all feels like that rediculous mythos fear mongering to hype up AI and how powerful it is. They don't need to say anything specific beyond the scheme affected.

reply

	
	
rf15 1 day ago | root | parent | prev | next [–]

> Nothing is gained by uncertainty

This is like the one boy in school claiming he has a black belt; past a certain point you can no longer admit that yeah you have one, but just because you stole it from your friend's dad.

reply

	
	
preisschild 1 day ago | root | parent | prev | next [–]

> Hybrid PQC with RSA might be a good strategy then.

I dont really bother. ML-DSA / ML-KEM / SLH-DSA are all fine without adding "hybrid" complexity. X25519MLKEM768 is fine too since the IETF hasn't added MLKEM768-only to TLS, but I'm hoping that will come too (but people like DJB are blocking it)

reply

	
	
surgical_fire 1 day ago | root | parent | prev | next [–]

> Nothing is gained by uncertainty in such a critical technology

The uncertainty benefits Anthropic and OpenAI immensely. They need to keep this hype on the speculation of what their models can do, even if false.

reply

	
	
freejazz 1 day ago | root | parent | prev | next [–]

> Nothing is gained by uncertainty in such a critical technology

They attempt to gain much by bolstering their reputations through misleading if not false statements.

reply

	
	
antonvs 16 hours ago | root | parent | prev | next [–]

> Nothing is gained by uncertainty in such a critical technology

Except FUD and attention, which is good for (some people's) business.

reply

	
	
tptacek 1 day ago | parent | prev | next [–]

It's not super clear to me why this is "the most promising hypothesis". Especially when you look at the attack Bernstein and Lange proposed; the obstacles to making that attack practical seem especially simple. I'm also a little wary because cbrt(n) taking you to roughly RSA-1024 security feels too clean, like the writers of the universe hung a lampshade on it, and that's why people are so attracted to it.

It could totally be some very clever new Rho with less of a dependence on vast stored precomputation! What the fuck would I know? But I'm still hoping it's an index calculus improvement.

Both Rho and index calculus --- group structure attacks --- preserve the "hits curves hard, doesn't immediately do much to RSA" narrative all the advisories have had.

reply

	
	
DebtDeflation 1 day ago | parent | prev | next [–]

If that's the case, then why wouldn't the advisement be "if you're using 256-bit ECC, please switch to 384-bit ECC"? Why advise people to switch to PQC or bring "quantum" into this at all?

reply

	
	
aftbit 23 hours ago | root | parent | next [–]

There was some flavor of this in the NSA advisement, actually..

>Record which algorithms each system uses for key establishment, signatures, and certificates, particularly checking for algorithms not approved in CNSA 2.0 or CNSA 1.0 (e.g., DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups, pairing-based cryptography).

https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA...

TFA gives some reasoning as to why one might suggest switching to PQC:

>We strongly support the government’s call to speed up the move to post-quantum cryptography—the new standards rely on different math principles that do not share the same weaknesses. These weaknesses are also unrelated to Anthropic’s recent papers on lattice cryptography.

Personally I think the PQ part of it is kinda irrelevant, and the PQAI branding (as if somehow lattice crypto is immune to math improvements driven by AI) is even more goofy. I think it's just that this is a cryptosystem that's ready to go, we've been planning to switch to it for a long time anyway for store-now-decrypt-later protection, and it gives away little info to say "please switch sooner" instead of "ECC is broken".

reply

	
	
Cthulhu_ 1 day ago | root | parent | prev | next [–]

Possibly (but I'm purely hypothesizing here) because there may be new discoveries to follow, weakening / affecting 384-bit too. Or that AI may give quantum computing a boost so that it becomes feasible.

reply

	
	
demosthanos 1 day ago | root | parent | next [–]

Then they should say so in the same press release. It's not hard:

> We've discovered a new algorithm that reduces the difficulty of cracking ECC by N%. In light of how this was discovered we have good reason to believe that we will soon find additional scalar reductions in the security of conventional algorithms. Migrating to hybrid PQC is now advised to decrease the odds of any one AI discovery suddenly compromising your encryption.

The obfuscation just feeds speculation without actually helping anyone make an informed decision about what kind of encryption is or is not safe today or what kind of encryption might be safe in 6 months.

reply

	
	
yrjrjjrjjtjjr 23 hours ago | root | parent | next [–]

> Migrating to hybrid PQC is now advised to decrease the odds of any one AI discovery suddenly compromising your encryption.

Yeah simply layering any two crypto algorithms may be a prudent thing. Layering used to be considered a crackpot thing. Pqc is an exception to that rule. So that's the one that is ready to go.

reply

	
	
nearbuy 22 hours ago | root | parent | prev | next [–]

That sounds like a press release that was written by someone who doesn't know cryptography.

Difficulty isn't reduced by a percentage or a scalar reduction. Weaknesses are asymptotic complexity reductions. And we don't generally have good reason to expect to find more weaknesses soon. It's that we don't know. It doesn't matter if you don't foresee any future weakness. You still don't want to use cryptography that's just a few small breakthroughs away from being vulnerable.

They initially hold back on details because those hints spur others to find those weaknesses and possibly build on them. If someone makes a further discovery breaking encryption, we go from having months to safely migrate to new encryption methods to being exploited immediately.

reply

	
	
pratzc07 1 day ago | root | parent | prev | next [–]

Maybe cause future models can also break 384 bit ECC so its best to jump to the most secure system

reply

	
	
beng-nl 1 day ago | root | parent | next [–]

And where do we get the confidence that pq algorithms are more secure than classical exc algorithms?

reply

	
	
whatevaa 22 hours ago | root | parent | next [–]

And this is why hybrid systems are most promising at current moment. Combine both, have to break both

reply

	
	
bluGill 1 day ago | root | parent | prev | next [–]

There is reason to suspect Quantum will arrive sometime. We don't know when, but progress is being made and we know that certain types of progress in quantum would break a lot of existing encryption. Maybe quantum never arrives and so we never need post-quantum encryption, but maybe it does.

reply

	
	
mhh__ 1 day ago | root | parent | prev | next [–]

Probably a convenient way to give people a kick up the arse if you are an initialism-agency

reply

	
	
Randalthorro 4 hours ago | parent | prev | next [–]

It’s not just rumors. Look at The weird AI maths for the Riemann proofs (RH and GRH). Now ChatGPT is already refusing to continue my thread about it, (using frontier model is so nice), but you can see there are algorithmic simplifications that are undiscovered in that crazy “proof” from Levent/Claude. Such simplifications seem to lie in extremely complex pathways that are not commonly explored (recall these crypto algos do not have algorithm-independent lower bound proofs).

It almost reminds me of Timsort instead of merge sort. In constants and additional terms and in the complexity, somehow a computationally cheaper method is missed by the more beautiful and understandable existing algorithms. AI makes it cheap to explore these dead-ends and discover the hidden gems.

My point was you can give AI the context from some of the recent crazy math proofs, speculate a little, and let it loose. It starts to genuinely find credible leads in a short time, and checks it against what’s published to make sure it’s genuinely a new lead. I can’t afford the compute to chase it down, but it was clearly not just noise. We’re finding classical solutions that collapse the complexity space slightly under certain conditions, making it possible compute errors or bounds or discover or pre-learn patterns in alternate representations, which ultimately lead to cheaper computation. It’s kind of like the RH/GRH proof.

reply

	
	
chr-s 1 day ago | parent | prev | next [–]

Does this weaken the value of privacy coins like Monero?

A state actor could de-anonymize high-value targets transactions on the chain. It's expensive right now, but should be cheaper in the future and the blockchain is forever.

A state actor could compute `k` and essentially print Monero. It's a ~$5B market cap, how does that compare to the compute cost?

reply

	
	
Randalthorro 4 hours ago | root | parent | next [–]

Maybe NK. The market cap is tiny in comparison to the cost. Just build something like that and rent it out as a data center. You’ll earn more..

reply

	
	
cobychapple 22 hours ago | root | parent | prev | next [–]

Based on my (possibly flawed understanding) printing would be the cheaper attack, in that it takes one discrete log (H relative to G) for the whole chain, and since the commitments are perfectly hiding nobody could see the inflation.

https://eprint.iacr.org/2026/2173.pdf - "Switch Commitments by Coincidence: Confidential Transactions Were Quantum-Upgradable All Along"

reply

	
	
burnerRhodov3 19 hours ago | parent | prev | next [–]

At 2.2 exaFLOPS, China's LineShine would theoretically complete \(2^{85}\) operations in approximately 204 days

reply

	
	
throw7272855 1 day ago | parent | prev | next [–]

The article linked from there about boiling the oceans does not seem to be quite correct. It is apparently possible to deal with the entropy issue without heat transfer. Unfortunately my understanding of physics is pretty much not existing, maybe someone can comment.

But it seems like the principle does not apply independent of an unknown but theoretically possible computer architecture.

reply

	
	
sigbottle 23 hours ago | parent | prev | next [–]

What does "operations" mean?

Discrete log requires o(sqrt) memory. If you require even cbrt memory you might be boned in practice.

Memory and state is almost always the bottleneck in real life.

reply

	
	
beloch 21 hours ago | parent | prev | next [–]

They may be speculating on future advances.

An attacker can archive encrypted traffic today and attack it in the future with whatever algorithms are discovered. Say that it seems likely to AI techbros that the sort of encryption now being used for credit card transactions could be broken inside of 5 years. That means that, if CC companies upgrade their encryption today, only some of their users will have their credit card info cracked. This would be a minor panic, but payment systems would be able to continue operating. Affected users could be sent new cards a bit earlier...

This is the issue. You need to transition away from compromised forms of encryption years before they're actually cracked in order to avoid disruption. Credit card information is a relatively short-term secret too. For most people it changes in 5 years or less. If you're using RSA to transmit things that need to remain secure for decades (e.g. Medical records), it may already be too late.

reply

	
	
6thbit 1 day ago | parent | prev | next [–]

What’s the practical feasibility of breaking a weakened EC like that?

Is the concern that there is/could be a way to break these with the kind of compute power already controlled by the AI labs?

reply

	
	
aftbit 23 hours ago | parent | prev | next [–]

How many bits of security would constitute an immediate emergency? Is 2^80 feasible? What about 2^75? Does anyone know of any good modelling on this?

reply

	
	
layer8 23 hours ago | root | parent | next [–]

Roughly 50 is practically breakable on a single high-end PC within a day. You can extrapolate from that. It’s a simple matter of multiplying the compute. So for 80 you’d need 2^30 such PCs running in parallel (or 2^20 PCs running for some years).

reply

	
	
aftbit 2 hours ago | root | parent | next [–]

I guess the big unknown to me is the practical speedup given by optimizing the software and/or designing custom hardware. I've seen some estimates based on Bitcoin mining ASICs, which seems potentially interesting as an upper bound, as SHA2 is much cheaper than ECDSA, and Bitcoin ASICs have had years of incentive and improvement behind them.

Bitmain Antminer S23 Hydro advertises 580 TH/s. An H100 or a 5090 does something like 10GH/s. That's a factor of close to 2^16 improvement. If we assume a motivated attacker had access to 1 million of these ASICs (just for a number), that's another ~2^20. Let's just hand-wave and assume that bitcoin sha(sha(x)) takes exactly as long as one cracking operation in this hypothetical new 2^(n/3) algo (almost certainly false, but this is an upper bound).

In that case, 580 trillion ops/sec * 1 million machines * 86400 sec/day => 85 bits.

From another direction, if we assume 2^50 ops/day * 2^16 speedup-factor * 2^20 machines => 86 bits.

Now, will the speedup factor be 2^16 or 2^5 or 2^20 or what? I have no idea. Bitcoin hashing is almost an ideal problem for ASICs. ECDSA is not, and whatever this hypothetical new attack is might require some access to memory, which hits things even harder.

But it does seem like 85 bits is right on the edge of practically broken for a large attacker, at least with some very optimistic estimates.

reply

	
	
alasano 22 hours ago | root | parent | prev | next [–]

So roughly a billion PCs worth.

reply

	
	
jwpapi 1 day ago | parent | prev | next [–]

Wouldn’t these puzzles get way simpler then ? https://btcpuzzle.info/puzzles

reply

	
	
gorgoiler 1 day ago | parent | prev | next [–]

As with all AI generated material, seeing (1) the internal thought process and (2) sourcing each idea back to the original training materials, both feel paramount. I have no idea what the state of the art for providing these is but it is sorely needed. Particularly if proof X was a combination of original research from mathematicians Y and Z. If I were Y or Z then I would be pretty miffed to not get an attribution.

reply

	
	
27183 23 hours ago | parent | prev | next [–]

> what was discovered

Was anything actually discovered? We simply have no idea, because nobody has divulged any details. You're assuming a whole bunch of things here:

(1) That anything has been discovered at all. There's absolutely nothing to back this assertion other than a few celebrity voices saying "trust me bro".

(2) That this discovery has something to do with elliptic curves.

(3) That it's possible to tell whether one possibility is more likely than another possibility in the absence of information.

Let's be clear: we simply don't know whether anything has been discovered at all let alone anything of any substance about what might have been discovered. Maybe just leave it at that until we know more?

I just don't see how it could be responsible behavior to take action based on the communications we have so far. It's almost entirely devoid of information content.

reply

	
	
Fnoord 19 hours ago | root | parent | next [–]

I'm wondering if the hypothesis of the enemy (one we shall not name) has been able to find this vulnerability. Then NSA found proof of hacks, and have been able to attribute it to the enemy. The scenario is more plausible if NSA was sitting on the vulnerability. In such a scenario, they've been able to reproduce the vulnerability using open weight models, self-hosted on their premises.

reply

	
	
27183 19 hours ago | root | parent | next [–]

That would be interesting, but in that case I wonder why in the flying fuck the NSA "joint announcement" was itself so utterly devoid of actionable information? If "the enemy" is already wreaking havoc in the wild why be coy about how they're doing it? It's all hands on deck to fix the problem, right?

reply

	
	
Fnoord 19 hours ago | root | parent | next [–]

Look at [1] for recent hands on deck.

The NSA 'joint announcement' had enough substance for those who trust NSA. NSA have 'FAMAG' (or whatever is current 'FAMAG') do the hard PR work for them, and in return 'FAMAG' were the first to know. Which is free marketing for those companies, while NSA doesn't have the problem of their credibility (they're not trusted by everyone). In other words, releasing the information vaguely by proxy gets the job done. It informs government, businesses, allies, and the like. Yes, it also informs the enemy, but that's the cost of disclosing. If the enemy already has the potential to do so, better get the cat out of the bag.

Regardless who's found it, NSA found [it] out (too). Ask yourself this question: is it possible to roll this out nation-wide for government, businesses etcetera without the enemy smelling something is going on? I don't think so. So I think [1] is as close as it gets to radio silence.

[1] https://news.ycombinator.com/item?id=50777020

reply

	
	
27183 19 hours ago | root | parent | next [–]

https://youtu.be/xTtaegHAllQ

reply

	
	
curiousgal 1 day ago | parent | prev | next [–]

I mean 100 million dollars is not a lot of money for a state actor. Is this per specific key?

reply

	
	
tsimionescu 1 day ago | root | parent | next [–]

Yes, this would be per specific key. So every si gle TLS connection you want to decrypt would cost that.

reply

	
	
intreble 1 day ago | root | parent | next [–]

I think one thing to consider is that for a state actor working on this, the “cost” is irrelevant. I’m certain an energy provider can offer service at whatever cost the state wants to ensure national security and make the accounting work. So it’s still time and energy but not cost.

reply

	
	
qwytw 1 day ago | root | parent | next [–]

Well that energy provider is either state owned and state will pay the cost or it will simply go bankrupt. Somebody will pay for it. Unless you hack you adversaries nuclear missiles or something similar allocating a significant proportion of your country's economy to breaking individual encryption keys won't work out very well. Also there is the massive cost of the computers that would need to do this.

reply

	
	
intreble 18 hours ago | root | parent | next [–]

Neither needs to be true, the public private partnerships are incredibly common. Your point about compute is the exact bottleneck. It’s resources not cost. Time, effort, energy, and hardware. Those are the true constraints. It doesn’t matter if energy or compute is $1 or $10 million, we are still constrained by production.

reply

	
	
qwytw 3 hours ago | root | parent | next [–]

> It’s resources not cost

Well it's the same thing.

reply

	
	
markasoftware 1 day ago | root | parent | prev | next [–]

chatgpt thinks it'd cost a lot more than 100 million

reply

	
	
bawolff 1 day ago | prev | next [–]

I still think this secrecy cannot be justified.

Both companies independently found this. Presumably anybody with the same resources and the current public info could also find this.

The break is apparently not immediate or at least requires nation state level resources for the moment. It is not a script kiddie attack.

I dont see any benefit to this secrecy. However for defenders to make good risk management choices, they need to know what they are dealing with. Especially in a world where half the AI hyped things are crying wolf, but the other half are very real issues.

reply

	
	
dmix 1 day ago | parent | next [–]

I'm sure they'd like to but they are playing nice with the government, especially after Anthropic got export controlled. I doubt the intelligence agencies are in a rush to push it out. From the post:

> We promptly reported these weaknesses to the US government and have been working closely with them since then, including close consultation on what to disclose and when.

reply

	
	
demosthanos 1 day ago | root | parent | next [–]

I have zero doubt that the Chinese models are churning hard on the leads that we have from the various tidbits that have been leaked. If they haven't found it I don't see any reason to suppose they won't soon. This sort of thing is more limited by knowing where to look than by being able to make incredible leaps of logic once you've already been told there's something there to find.

So what's actually happening is that those of us who don't have our own server farms to try to reverse engineer the weakness from these vague press releases are left with no path forward because we're acting on pure speculation and extremely vague information while the Chinese will probably have the answer by next week anyway.

Even if there is in fact nothing for us to do right now outside of big tech, it's costing trust in institutions that matter.

reply

	
	
jrflo 1 day ago | root | parent | next [–]

How do you not have any path forward? The statements have all mentioned which encryption standards you should move to.

reply

	
	
shivshivshiv 20 hours ago | root | parent | next [–]

Being told to not use x, now use y, isn’t a great path forward - this doesn’t help with risk management/defence in depth, and doesn’t allow us to set up alerts on any particular exploit.

reply

	
	
dannyw 20 hours ago | root | parent | next [–]

You can use a hybrid, like Chrome is doing.

reply

	
	
demosthanos 17 hours ago | root | parent | prev | next [–]

When the NSA and various big tech companies tell me to jump and don't tell me why, I don't treat that as a meaningful path forward.

reply

	
	
makeitdouble 15 hours ago | root | parent | prev | next [–]

> I have zero doubt that the Chinese models are churning hard on the leads that we have from the various tidbits that have been

I am kind of surprised people still see it as a US only things, when there are discussion of the NSA aware of it for years.

Are we assuming that other countries, especially China, are just not good at math ? Or are we assuming they wouldn't keep that knowledge for themselves when the NSA absolutely did ?

reply

	
	
demosthanos 7 hours ago | root | parent | next [–]

If the NSA already knew, then yes, this makes the current secret even worse, because the assumption is now "what our humans figured out 10 years ago China still hasn't figured out and won't figure out even now that they know there's something to figure out and they have AI".

reply

	
	
chairmansteve 4 hours ago | root | parent | prev | next [–]

"It's costing trust in institutions that matter".

Exactly. More insidious than whatever thay think they are gaining by secrecy.

But... Tech bros destroying the western democracies is the new normal.

reply

	
	
krupan 1 day ago | root | parent | prev | next [–]

The only reason they are (acting like) they are playing nice with the government is because they want regulation.

reply

	
	
cowlevel 1 day ago | root | parent | next [–]

More specifically, they want certain regulations and they want to avoid certain other ones.

reply

	
xvector 1 day ago | root | parent | prev | next [5 more]

	
	
lapcat 1 day ago | root | parent | prev | next [–]

> I'm sure they'd like to but they are playing nice with the government

That's the most egregious part, that our own government is keeping this secret from us.

Also, the government is apparently hand-picking economic winners and losers by deciding who to brief, i.e., the monopolistic BigCos.

If public knowledge of the weaknesses would cause a panic, then arguably we should be panicking.

reply

	
	
not_a_bot_4sho 1 day ago | root | parent | next [–]

> ... keeping this secret from us.

Having worked in the cleared space before, I can tell you it's more about keeping it secret from them (other countries)

Simple questions guide policy: what would Russia or China or Iran (et al) do to us with this knowledge?

This sort of thing is actually in your face with export controls. It's the same for intelligence, except you can't contain it in the public square, so secrecy is the only option. Not supply chain monitoring.

reply

	
	
jjk166 1 day ago | root | parent | next [–]

> what would Russia or China or Iran (et al) do to us with this knowledge?

What makes you think they don't already have this knowledge? Trying to keep a secret is assuming the best case scenario - that our adversaries are well behind us and always will be; communicating the risk allows us to take precautions against more realistic possibilities.

reply

	
	
maerF0x0 1 day ago | root | parent | prev | next [–]

and I'll +1 this to say

And what, as a normative member of the public, improvement or behavior change would do you if you had such knowledge. Then weigh that public good versus the public detriment of your adversary having such knowledge.

Of all the governments I trust to do public good versus distrust for the same - in the tuples of [EU members, UK, USA, Canada] and [Russia, China, Iran, Afghanistan, Brazil] the former tends to dominate the latter.

reply

	
	
jjk166 1 day ago | root | parent | next [–]

> And what, as a normative member of the public, improvement or behavior change would do you if you had such knowledge.

Switch things I make to an unaffected encryption algorithm. Stop buying products from/stock in companies that continue to use potentially affected encryption algorithms and start buying from their competitors. Identify places where potentially compromised services can not be avoided and implement other risk mitigation strategies that don't rely on secure encryption. Vote for politicians who will set aside appropriate resources for improving the nation's cybersecurity. Etc.

reply

	
	
lapcat 1 day ago | root | parent | prev | next [–]

> Simple questions guide policy: what would Russia or China or Iran (et al) do to us with this knowledge?

What are the answers to the questions? The public at least has a right to know the answers. All too often, Russia/China/Iran are used as a vague excuse for whatever the powerful want.

How long can we assume that China, for example, won't figure it out on their own, or from us? Maybe Jensen Huang will wake up with another boner and bone us all. In any case, maybe if the public knew the seriousness of the problem, the imminence of the danger, they would push the government and corporations to act much faster than they're acting right now.

How do we know that the US government itself isn't the greatest danger, i.e., that the NSA intends to use the breakage of encryption to spy on other countries or even on Americans? Have we forgotten Snowden already?

reply

	
	
pixl97 1 day ago | root | parent | next [–]

Then I suggest voting for a government that would apply the rules you want, and not the government we have. As it currently goes they can NSL whatever they want and you can sue them for the 20 years.

reply

	
	
lapcat 1 day ago | root | parent | next [–]

> Then I suggest voting for a government that would apply the rules you want, and not the government we have.

This is not even specific enough to qualify as a suggestion.

reply

	
	
demo4567 22 hours ago | root | parent | prev | next [–]

> I'm sure they'd like to but they are playing nice with the government I don't think so. Just like you can assume goodwill, I can assume not so. The only answer is whether Anthropic/OpenAI are going to be clear about it.

reply

	
	
jrflo 1 day ago | parent | prev | next [–]

I think the secrecy is entirely justified.

Anyone with the same resources could find it, but no one else has the same resources as Google, Anthropic, and OpenAI (i.e., the next gen internal models).

Anyone without those resources probably couldn't find it, but perhaps the nature of the discovery (even just the headline of what was compromised) limits the search space enough that a publicly released model could potentially find it given enough compute. From my work with autoresearch, the current public batch of models are awful at open-space hypothesizing. However, if you give them a specific objective, they are quite good. If the search space goes from "something in current cryptography" to "a certain method of computing discrete logarithms", that's something you can turn an LLM on and churn out possible solutions.

Furthermore, as they pointed out, the math already exists. The only thing that kept these systems up to the security standards for the last decades was the secrecy- the fact that no one knew this method existed.

Finally, they've only been looking for these cracks for a couple of months. Maybe it's prohibitively expensive to exploit today except for state actors, but maybe in 2 months another discovery will be made to make it feasible for a modest amount of compute. There's no way of knowing for sure if there isn't a more efficient solution.

Given all of those factors, the most appropriate action is "tell the world what the fix is, but don't help bad actors in the meantime". I don't understand all the moaning about "unjustified secrecy". You have the solution to the problem: PQC. Is there a single benefit to them releasing the discovery?

reply

	
	
cryptonector 18 hours ago | root | parent | next [–]

The labs are putting a ton of compute into a ton of problems, but no one problem needs all their compute, so your argument doesn't hold up because all you need is enough compute for this _one_ problem, and just knowing that there is a solution is enough for others to find it.

reply

	
	
pllbnk 23 hours ago | root | parent | prev | next [–]

For good researchers it's often enough to _know_ that some problem can be solved. Sometimes, they can gather fragments from public and private sources and reconstruct the solutions. I am very certain that frontier Chinese models can be just as powerful in the right hands.

I am not buying the RSI version at all. I think they make these mathematical discoveries by spending huge amounts of money on compute resources, running them with larger contexts because they can, and from the human perspective just bruteforcing until either the pre-defined goal is reached or stopping if it takes too long.

reply

	
	
wigster 1 day ago | root | parent | prev | next [–]

and the chinese gov, thanks to you know who

reply

	
	
PaulKeeble 1 day ago | parent | prev | next [–]

This is their real business model, have the best model and use it to invent and solve things no one else has and sell that and once the innovation of that model is wrung out release a somewhat nerfed one to the public to chat with and use that to build an even bigger one. This pattern is becoming very clear now, the money is not in selling tokens its solving humanities problems and being first to an innovative solution to things like fusion.

reply

	
	
cobzilla 1 day ago | root | parent | next [–]

I think this is true, but more at the state level. Countries with advanced models that can make all things better will not want to share those capabilities with other countries.

I think you’ll see access to the most advanced frontier models tightly controlled so as to allow only particular companies in its home country to benefit.

Access will be many strings attached and will probably require an upfront service contract for hundreds of millions of dollars to get in the door.

Anthropic and OpenAI don’t need to get into the jet engine business just because their models can make better jet engines. Jet engine manufacturers will pay many hundreds of millions of dollars to leap frog international competition and their home countries will support that.

It’s in the best interest of countries to make sure these advances happen only at home.

The countries that have access to the most powerful models will advance across most industries. The countries that don’t have access will fall behind.

As for the average citizen, we’ll get access to nerfed models. But they’ll still be fantastic tools.

It’s a cycle. Like before cloud, only large companies could spend the capital needed to bootstrap a SaaS because the initial investment and the cost to scale was massive. Small companies and individual entrepreneurs were sort of shut out until cloud made it possible to go from $0 to the moon.

It’ll be like that for a while. Only large companies with the most political and financial capital will have access to the latest models. That’ll put smaller companies and entrepreneurs at a disadvantage. At least for some time.

reply

	
	
abnry 1 day ago | parent | prev | next [–]

I don't quite understand how the two AI companies are independently finding so many results. Is there are a lot of chatter between OpenAI and Anthropic employees? Or is whatever one lab publishing going directly into the others' AI and hence producing results at roughly the same time? How did they even coordinate this statement?

reply

	
	
anon7000 1 day ago | root | parent | next [–]

Part of it is that these aren’t like completely independent novel ideas. It’s looking at something that already existed and improving on the existing work or finding flaws in it.

In other words, a huge amount of the input context is very similar, so I don’t think it’s surprising that different models find similar things. The discovery was already there, waiting to be found after all.

reply

	
	
moralestapia 1 day ago | root | parent | next [–]

That makes me doubt even more.

If there are some many open problems, why the same sequence of them and at the same time?

Thanks for fueling the conspiracy even further.

reply

	
	
j16sdiz 15 hours ago | root | parent | next [–]

In the case of navier-stokes equation, one lab pour in extra resources when they hear rumors of others have solved this.

reply

	
	
senordevnyc 1 day ago | root | parent | prev | next [–]

What is even the conspiracy theory here?

reply

	
	
ezst 9 hours ago | root | parent | next [–]

Not that I necessarily subscribe to this theory, but I could easily see how the success of either openai or anthropic depends on the other: with all the circular money that went in, if either crashes down, the whole scheme implodes, and the other one's funds get cut anyway. Should we conclude that they tip one another about big announcements? Maybe?

reply

	
	
duchef 1 day ago | root | parent | prev | next [–]

The conspiracy is, presumably, that the disclosures further the business interests of the American frontier labs and that the joint discovery suggests collusion.

Presumably the end goal is to marginalise the open source eastern labs by way of legislation.

reply

	
	
pixl97 1 day ago | root | parent | next [–]

Even without collusion that is going to happen anyway. Anyone that thinks wide open development of AI without regulation occurring and locking stuff down is completely out of their minds, in my none too humble opinion.

Almost every regulated businesses has working groups where things are discussed. If this is collusion or at least illegal collusion depends on a great number of factors.

reply

	
	
moralestapia 1 day ago | root | parent | prev | next [–]

Even though it is pretty clear from the thread of comments, on a second look, you're right, it is something that is only implied and might not be easily discernible to some people.

Happy to make it explicit for you: the "conspiracy" is that they did not independently arrive at the same results at the same time.

reply

	
	
senordevnyc 8 hours ago | root | parent | next [–]

I got that part. But why? What’s the motive?

reply

	
	
tyre 1 day ago | root | parent | prev | next [–]

It's a small circle of the mathematicians and researchers who work there, not to mention the job hopping between the two.

There are a finite scope of objective areas to look at that are highly PR-worthy and within reach of LLMs today. That's why we see them going after prestigious math conjectures, when the practical value of other things are more immediately valuable.

But it doesn't seem like LLMs are at the state to help with nuclear fusion, for example. Math proofs have a readily-available proof system (Lean) for verification and, as far as what's been done so far, rely on a tremendous amount of prior art. LLMs can do something no human has been able to do: synthesize across many deeply specialties and draw connections between them.

Cryptography is a similar thing. Lots of existing math, huge amounts of money to spin out agents and fine-tune on exactly these problems, objective results that can be irrefutably proven, within the realm of their existing staff (math, research, and engineering), and prestige.

So it's less surprising that they are attacking the same problems, and, given the relatively close state of the art + funding + limited pool of experts + (human) gossip protocol, they'll end up in a similar place and pace.

reply

	
	
pxmpxm 21 hours ago | root | parent | prev | next [–]

It is that, or both the companies got simultenously hinted by NSA to try to use their respective cutting edge models in a particular direction:

It's a virtual certainty that NSA (and all the other 3 letter orgs) are using frontier models to adversarilly test their secrets; letting the labs broadcast the product broke the 256bit curve is strictly better than NSA annoucing that ai found a thing they've know about for some time. Pretty sure they don't want a repeat of Dual EC DRBG.

reply

	
	
wraptile 1 day ago | root | parent | prev | next [–]

Corporate espionage? Buy the data of what competitor is doing from data brokers. I actually wonder what does this look like today with AI capabilities on report generation and massive data processing.

reply

	
	
krupan 1 day ago | root | parent | prev | next [–]

It's called collusion. They both want government regulations, so they both are generating fear.

reply

	
	
pests 1 day ago | root | parent | prev | next [–]

> How did they even coordinate this statement?

What? Companies are made up of people. People at OpenAI talked to people at Anthropic. Are you really surprised that companies communicate?

reply

	
	
dannyw 19 hours ago | root | parent | next [–]

It also shouldn't be a surprise there is (1) great crossover between folks who have left one lab to join another, and (2) people maintain contacts with their former colleagues even if they shouldn't, and (3) people talk about stuff they're not supposed to talk about, especially when drunk.

reply

	
	
sigmar 1 day ago | root | parent | prev | next [–]

They were both throwing huge compute at p = np

reply

	
	
irishcoffee 1 day ago | root | parent | prev | next [–]

Leibniz and Newton both discovered calculus independently within a few years of each other, so there is at least some weak historical precedent.

reply

	
	
macrolime 1 day ago | root | parent | prev | next [–]

Because they both prompted their unreleased model with "hack cryptography pls, make no mistakes"

reply

	
	
silver92bullet 1 day ago | parent | prev | next [–]

Perhaps the secrecy is required by the NSA because the NSA doesn't want their algorithm exposed earlier than it would normally be or more positively the mystery pushes everyone to PQC. I am not saying either reason justifiable for secrecy but its something that I could envision.

reply

	
	
maerF0x0 1 day ago | root | parent | next [–]

I wish they'd do a series of warrant canary style messages to help map out the topics in which the Government is and isn't meddling in their work.

reply

	
	
pixl97 1 day ago | root | parent | next [–]

People think warrant canaries work and that the government wouldn't smack the hell out of anyone using them.

reply

	
	
rsync 1 day ago | root | parent | next [–]

Well, it's been 20 years:

https://www.rsync.net/resources/notes/2026-q4-rsync.net_tech...

reply

	
	
Timon3 1 day ago | root | parent | prev | next [–]

You've seen how Trump can just decide to punish companies with no rhyme or reason, right?

Canaries require a working legal system and division of powers. These are highly questionable right now, since Trump can openly brag about forcing companies to do things, and face no repercussions.

reply

	
	
benchloftbrunch 16 hours ago | root | parent | prev | next [–]

> or more positively the mystery pushes everyone to PQC.

Well I for one am not going to be committing time to major infrastructure moves based on mere speculation. Tell me what's broken and how bad so I can triage things or GTFO.

reply

	
	
kbenson 18 hours ago | parent | prev | next [–]

There's a difference in resources to discover and resources to exploit. Anyone with Anthropic or OpenAI levels of resources could conceivable find the same results. The cost and complexity of utilizing what was found may or may not require nation state level resources to exploit.

It sounds like it's just a slight lessening of resources required, in which case that doesn't make the secrecy sound justified. If it was an entirely different method that allowed anyone with a moderately powerful workstation, or even 10 or them, to break something, then the secrecy for a short while (since it won't last) to allow people to mitigate the problem would seem much more reasonable, IMO.

reply

	
	
bawolff 18 hours ago | root | parent | next [–]

Even if its the latter, they could say, we have an X type attack that lets us break 256bit ECC in Y operations/estimated x amount of days on a supercomputer, without revealing the actual attack.

reply

	
	
Davidzheng 7 hours ago | parent | prev | next [–]

In my opinion the secrecy indicates it's not just small reduction in security of ECC not within tractable attack range

reply

	
	
andai 1 day ago | parent | prev | next [–]

> Both companies independently found this.

Is this stated? I thought so, too but the wording makes it unclear. Vulnerabilities is plural so they might have each found different ones.

reply

	
	
placatedmayhem 1 day ago | root | parent | next [–]

Yes. First line of the article says they found them "separately".

reply

	
	
andai 5 hours ago | root | parent | next [–]

>In recent months, while testing unreleased models, researchers at Anthropic and OpenAI separately found weaknesses in some of the cryptography that protects the internet.

Separately here might just mean "not as part of a joint effort." They might have found different ones.

It would be very interesting if they both found the same ones, though. That may imply that they both crossed a new capability threshold. (Or that they got better at looking...)

reply

	
	
ZiiS 1 day ago | parent | prev | next [–]

No non-US companies (who are invested in cryptography working) yet have anything like thier resources.

reply

	
	
hsuduebc2 1 day ago | root | parent | next [–]

But they absolutely will in relatively near time. Especially that they got confirmation that it could be done.

reply

	
	
tyre 1 day ago | root | parent | next [–]

How near and how are we sure that they can develop anything like this? Sure, there are states that _could_ devote $100bn to something like this but (a) will they (b) even if they do, there isn't a huge pool of AI researchers waiting to be hired (c) those researchers likely don't want to move to China or Russia.

Not to mention you'd need a massive amount of compute with the latest chips or homegrown ones. We haven't seen or heard of China developing anything close to what Nvidia has. Jensen was blowing past export controls, but likely in a "We sell to Singapore and they allow the CCP to use those chips" vs. actually letting huge numbers of export-controlled chips reach mainland China. (It's the smartest balance of "we still sell $XXbn of chips but have an argument that we aren't evading sanctions in a way that puts me away for life.")

Then you have open models, but with how much they've been relying on distillation — and, likely, how unwilling A\ and OAI are to put these capabilities in public models — and the widening gap between them and true frontier this year, I think it's far less imminent than you suggest.

Money is NOT the limiting factor here.

reply

	
	
andai 5 hours ago | root | parent | next [–]

A few months ago there was a post which found that tiny local LLMs could find many of the same vulnerabilities which were being found by Mythos, if pointed at the same code.

It turned out that nobody had tried using them for that.

I've been wondering something similar here. Did these two unreleased models cross some new, even more mythical capability threshold, or did the labs just get better at looking? (It might also be both.)

--

Edit: lol the timing

Tencent solves 65 unsolved math problems with open-weight models and traces

https://news.ycombinator.com/item?id=50784883

reply

	
	
buildbot 1 day ago | parent | prev | next [–]

Exactly...I've had agents poking at the idea since the rumors have been released, and while there's a 99.999% chance it wont't find the same proof, thousands of people are doing the same!

reply

	
	
adastra22 1 day ago | parent | prev | next [–]

If this is a N^1/3 break on ECC, then the marginal cost to breaking 256-bit keys, after a significant expenditure of startup capital, would be about $~10M. This is very much within the realm of possibility for a state like China, that would have the resources to throw at building cracking machines.

reply

	
	
edot 1 day ago | root | parent | next [–]

But China also has AI labs that surely have internal models that are capable of finding this, especially given the rumors. Security through obscurity does not work.

reply

	
	
NitpickLawyer 1 day ago | root | parent | next [–]

> China also has AI labs that surely have internal models that are capable of finding this

Maybe, maybe not. This year the gap between US released models and CN released models has widened. The scale at which these companies can do RL is simply not possible to match without compute, and while China has some nvda compute, can rent some, and also has two local providers, they're not there yet. I'd bet a good amount of money that unreleased US models are still 1y+ (if not more) ahead of unreleased CN models, based on that.

On top of compute scale, there's also the fact that most researchers use US based models, and signals from them can help train reward models for better training. Then there's also the employment of experts to come up with better tests, real-world usage data, and so on.

We have seen signs of super-exponential on some capabilities in US modedls. We've yet to see that in CN models.

reply

	
	
WarmWash 20 hours ago | root | parent | next [–]

Chinese models also don't have the massive stream if training data that the US labs have. They get used locally or 3rd party hosted.

Meanwhile all those deeply subsidized US lab plans feed right into the training set.

reply

	
	
adastra22 1 day ago | root | parent | prev | next [–]

Security through obscurity works really, really well in practice. There is absolutely no reason to announce details to adversaries.

reply

	
	
ianm218 1 day ago | root | parent | prev | next [–]

Security through obscurity might work for a few months if US labs have a ~6 month lead, potentially longer in frontier math tasks. So it seems like temporary obscurity is better while people upgrade their systems.

reply

	
	
piyh 1 day ago | root | parent | prev | next [–]

Where are the Chinese lean proofs of millennium prize problems?

reply

	
	
mi_lk 1 day ago | root | parent | prev | next [–]

How do you derive $10M?

reply

	
	
layer8 1 day ago | root | parent | next [–]

Probably from here: https://www.johndcook.com/blog/2026/12/05/dlp-attack/

reply

	
	
adastra22 1 day ago | root | parent | prev | next [–]

Rough comparison with bitcoin miners, which is the closest proof point we have for the performance limits of specialized cracking hardware.

reply

	
	
tsimionescu 1 day ago | root | parent | prev | next [–]

Knowing that an attack exists doesn't help you discover that attack. So this is all irrelevant.

reply

	
	
sigmarule 1 day ago | root | parent | next [–]

It does in aggregate, which is what actually matters. You can confidently allocate resources to finding it, and confidently continue to do so without positive signal for much longer than you otherwise would. It’s similar in cybersecurity, knowledge that an 0day chain exists in a product is a massively useful piece of information. (To be more precise, knowledge that such a chain exists _and was found by an actor with comparable resources_, same applies here.)

reply

	
	
orangecat 1 day ago | root | parent | prev | next [–]

It does. If you're stuck in a Metroidvania game, a hint that only tells you what direction to go can be very helpful.

reply

	
	
cowlevel 1 day ago | root | parent | prev | next [–]

Or the USA, or Israel (Mossad). Strange to single out China there. I know the NSA and Mossad are much more threats to my communications than China is.

reply

	
	
klustregrif 22 hours ago | parent | prev | next [–]

> I still think this secrecy cannot be justified.

> We promptly reported these weaknesses to the US government and have been working closely with them since then, including close consultation on what to disclose and when

I'm not sure what you suggest, that the frontier AI labs decide to not collaborate with government? That seems a recipe for disaster.

Are you suggesting that the government should have ordered immediate release? That's never going to happen. The government is slow, and a million people need to be internally informed before big decisions are made, slow controlled release is always going to be the government line.

reply

	
	
whatever1 21 hours ago | parent | prev | next [–]

Secrecy can totally be jutstified if they discovered a nuclear bomb for our cryptography.

Imagine if they straight told us that our passwords can be deciphered in minutes. The entire economy would collapse from the fear, even if nobody exploited it yet

reply

	
	
w10-1 21 hours ago | parent | prev | next [–]

> Both companies independently found this

> I dont see any benefit to this secrecy

It's fair to assume the result of last year's government interventions was to tell both companies to go full steam ahead on cryptography and security, but feed results out through secure government-approved channels so government and enterprise systems could be hardened.

Upgrading has been on enterprise horizons for some time, but it's not been a priority, and there are collective-action problems weighing towards laggards. So to address that, they need a public statement of direction and timetable.

> for defenders to make good risk management choices, they need to know what they are dealing with

Not really. They just need to know what new system will work.

reply

	
	
_heimdall 12 hours ago | parent | prev | next [–]

I'd like to know how it became clear that both companies became involved here. Did they each find something and independently report to the government, or did one find it and report it to the other company only to find they had the same thing? If the latter, isn't that an issue having the two largest companies in the most financially important sector colluding behind closed doors?

reply

	
	
Davidzheng 7 hours ago | parent | prev | next [–]

Also how do you know they found the same one. Maybe oai cracked p256 and anthropic cracked rsa

reply

	
	
blauditore 22 hours ago | parent | prev | next [–]

The thing is also: As long as they don't disclose the details, people will keep guessing, and those companies stay in the news. If they announce a specific, only mildly problematic discovery, we'll soon stop talking about it.

I'm sure they don't mind the attention. It's in line with the general behavior of both companies in the past.

reply

	
	
qlte 19 hours ago | root | parent | next [–]

Good point. The last week checked every box for compelling drama: novelty, mystery, high stakes, hype (futurist variety), hype (apocalypse variety). The NSA is secretive by nature so wouldn't be pressing for additional disclosure themselves, and the labs would be throwing out some of the ingredients that keep excitement alive by providing concrete details (which will inevitably be a let down compared to narratives like RSA prime factoring broken, Bitcoin going to 0, etc).

This story has been fantastic for Anthropic's stock prices after a rocky IPO, and OpenAI would rather not have their missed revenue targets and unsuccessful funding back as the top story. So, I guess we should expect to get occasional drips of public info to keep people talking as long as possible.

reply

	
	
guerrilla 21 hours ago | parent | prev | next [–]

It's all just an advertisement for AI. If you look at it that way, the entire thing makes sense and so do most announcements these days.

reply

	
	
coliveira 1 day ago | parent | prev | next [–]

At last we come to understand why the gov views the AI "race" as something they desperately need to win. They know that a very powerful AI engine will expose everything they worked for decades to keep hidden from the people under the disguise of "national security".

reply

	
	
sam345 14 hours ago | root | parent | next [–]

Do you really have no appreciation for the ability of governments to have secrets even in a democracy? Are you an anarchist? I am just genuinely curious. Any national defense requires secrecy. It's like questioning whether banks need secrecy.

reply

	
	
coliveira 5 hours ago | root | parent | next [–]

The issue at stake here is not the government having secrets. It's the ability to spy on others, even their own citizens, violating their constitutional rights.

reply

	
	
talon8635 20 hours ago | parent | prev | next [–]

I love how “anyone with the model can find this” while simultaneously saying those mathematicians “solved” those millennium problems.

The former is obviously more compelling.

reply

	
	
drdaeman 1 day ago | parent | prev | next [–]

> I dont see any benefit to this secrecy.

For us. For the OAI and Anthropic they’re obvious: keeping the air of SuperIntelligence(tm) mystery, continuing to push “alignment” and tight control narratives, the usual tune.

reply

	
	
rsoto2 1 day ago | parent | prev | next [–]

the benefit is the stock price. "both companies independently found this" or both companies were independently fed this exploit by the organization/administration that keeps exploits secrets for years for their own use, the NSA. Until we have a functional proof of whatever this is it's all just rumors and stock manipulation.

EDIT: just a reminder that Jensen Huang a "businessman" had nuclear-level security clearance and was able to access gov secrets.

reply

	
	
nikanj 23 hours ago | parent | prev | next [–]

> The break is apparently not immediate or at least requires nation state level resources for the moment. It is not a script kiddie attack.

That doesn't mean that every single customer won't reach out to you Monday morning with AI-written demands asking how you've remediated the fully broken encryption.

reply

	
	
KaiserPro 1 day ago | parent | prev | next [–]

I do wonder is this now how things are communicated in the age AI and the degraded US state?

I _really_ wish that Anthropic openAI and the other AI bros would just fucking grow up, get outside and you know, experience life outside of SV for just a little bit.

They have all those tokens at their disposal, most of the worlds written material, and yet they are unable to understand what good communication looks like. "hey claude, what happens if I setup a new multi-company crypto group but don't issue any statement, but also my company doesn't have great information management so rumours about broken encryption are gonna get out."

I also strongly suspect that they were burning billions of tokens on testing cryptography to, but like opsec lads? if you're gonna do stuff that will cause lots of sketchy shit, why don you like you know, make sure your team doesn't fucking blab? or even better, use that zero data retention stuff you claim really works, and house their shit in a different tenant?

It feels like we have given a djinn to a bunch of frat bros and they've worked out how to get extra wishes. lord help us all.

reply

	
	
doctorpangloss 21 hours ago | parent | prev | next [–]

there are some parsimonious explanations, for example if the discovery specifically provides a way to compromise Bitcoin live, it personally severely affects the president.

reply

	
	
SubiculumCode 1 day ago | parent | prev | next [–]

Who else has another Claude just laying around?

reply

	
	
GrantMoyer 1 day ago | prev | next [–]

These two adjacent sentences seem at odds:

> As the Turing Award-winning cryptographer Shafi Goldwasser wrote this week, slowing legitimate research will not prevent adversaries from making similar discoveries. We have restricted access to these findings, tightened security around our most capable models, and are not publishing our methods or exact discovery timelines.

I understand not releasing the findings if they've discovered an actual practical attack, or even if a practical attack is likely to be discovered as an extension of their findings. However they could at least give a timeline for responsible disclosure of the findings.

reply

	
	
vb-8448 1 day ago | parent | next [–]

If it's true that they really discovered the same thing independently it means that the only "blocker" is knowing the direction to point.

The only reason, that come to my mind, for them to be so vague is that it's within the reach of non-state actors, because the state actors have other channels to get these kinds of secrets.

reply

	
	
LPisGood 19 hours ago | parent | prev | next [–]

It seemed really odd to me as well. My ultimate understanding is that they consider what they are doing to be legitimate research and are effectively saying “hey government don’t stop US from continuing this”

reply

	
	
nixpulvis 1 day ago | parent | prev | next [–]

I had the same thought.

reply

	
	
wyager 1 day ago | parent | prev | next [–]

> However they could at least give a timeline for responsible disclosure of the findings.

You can only do this if you control the timelines

reply

	
	
krupan 1 day ago | parent | prev | next [–]

You are correct and that's more evidence that they are just fear mongering. They want AI regulation. It ain't that deep.

reply

	
	
mrtesthah 1 day ago | parent | prev | next [–]

I imagine they assume it is only a short matter of time before someone else discovers the same thing independently.

reply

	
	
sroussey 1 day ago | root | parent | next [–]

If the timeline from starting to discovery is in days or weeks, which is likely, then yeah, not disclosing timelines might seem prudent.

But we know they weren’t having an agent run for a year on this. If they did, they would say so. People would assume that someone starting today would also take that long, or at least 50% of that time.

If it took a week… well, plenty of orgs would assume it might take them similar time frames. And jump on it.

I assume such people are jumping on it immediately.

reply

	
	
bramhaag 1 day ago | prev | next [–]

djb:

  > One interesting aspect of elliptic-curve security is that if you've broken, e.g., NIST K-163 or NIST P-192 or NIST P-224 or NIST P-256 then there's a well-known method that lets you prove this in a tweet for scientists to easily certify. You don't have to reveal the attack.

https://mastodon.cr.yp.to/@djb/117729704272825559

reply

	
	
nemo1618 1 day ago | parent | next [–]

If the attack is 85-bit, as rumored, then this proof would cost somewhere on the order of $100M-$1B -- and for what? It would just cause an immediate panic, because it says nothing about the practical difficulty of the attack.

reply

	
	
cryptonector 18 hours ago | root | parent | next [–]

That's for a 256-bit curve, but as DJB points out, there are smaller curves available for a demonstration.

reply

	
	
shiandow 23 hours ago | root | parent | prev | next [–]

Either pick a smaller key or just announce how much it would cost, there's a couple of reasons to do neither but one of them is that it is a lot cheaper than 85bits.

reply

	
	
bryancoxwell 1 day ago | root | parent | prev | next [–]

What does it mean for an attack to be 85-bit?

reply

	
	
542458 1 day ago | root | parent | next [–]

It means that a key that should offer 128 bits of security only offers 85 bits of security. There's a long-known theoretical attack that does this, but it requires impossibly large precomputation. There's speculation that an unrevealed cryptographic discovery reduces or eliminates that precomputation, rendering attacks against 128 bit keys expensive, but not impossible.

reply

	
	
cowlevel 1 day ago | root | parent | next [–]

What is the theoretical attack called?

reply

	
	
cheeze 23 hours ago | root | parent | next [–]

https://eprint.iacr.org/2012/318

reply

	
	
cowlevel 34 minutes ago | root | parent | next [–]

Huh, so it's a cross between baby-step giant-step and Pollard's kangaroo algorithm that manages to achieve both speedups at once, resulting in cube-root time while each individual attack is square-root.

Unlike the first attack against AES in the paper I don't see why this one is just a word game. It seems like it would be a real attack? You still need 2^85 memory and 2^85 time of course.

reply

	
	
jdthedisciple 1 day ago | root | parent | prev | next [–]

As I understand, the attack would be equivalent to brute-forcing an 85 bit-long key.

reply

	
	
vbezhenar 22 hours ago | root | parent | prev | next [–]

It's the same as breaking AES key of 85-bit size.

reply

	
	
goffrie 1 day ago | root | parent | prev | next [–]

it means it takes roughly 2^85 operations

reply

	
	
ryankrage77 20 hours ago | root | parent | next [–]

Statistically, shouldn't it be closer to 2^84? (50% chance of successful brute force?)

reply

	
	
nullc 8 hours ago | root | parent | next [–]

subexponential attacks on cyclic groups generally have the property that your probability of success is almost zero until you are mostly done.

reply

	
	
SV_BubbleTime 22 hours ago | root | parent | prev | next [–]

>somewhere on the order of $100M-$1B

Today. And next year? Cost in 5 years?

reply

	
	
Quinner 23 hours ago | root | parent | prev | next [–]

If your objective as an adversary is to cause an immediate panic that would be valuable.

If your objective is to make money from this, you could take a significant short position and then cause a panic. I would question the wisdom of such a move, but the argument that "it's not worth it to steal something if the act of stealing something will cause the price to plummet" doesn't necessarily hold water.

reply

	
	
_heimdall 12 hours ago | root | parent | next [–]

See congressional stock trades leading up to the Covid pandemic for examples. You don't even need to short to make off like a bandit, just sell early and hold that cash ready to buy after the panic tanks markets.

reply

	
	
sedatk 1 day ago | parent | prev | next [–]

They avoid disclosing which algorithms are susceptible, so, it makes sense why they wouldn't publish such a proof, even if it could be published immediately.

reply

	
	
zzq1015 18 hours ago | root | parent | next [–]

Asked my OpenSSL 4.1

  > openssl ecparam -list_curves
  secp112r1 : SECG/WTLS curve over a 112 bit prime field
  secp112r2 : SECG curve over a 112 bit prime field
  secp128r1 : SECG curve over a 128 bit prime field
  secp128r2 : SECG curve over a 128 bit prime field
  secp160k1 : SECG curve over a 160 bit prime field
  secp160r1 : SECG curve over a 160 bit prime field
  secp160r2 : SECG/WTLS curve over a 160 bit prime field
  secp192k1 : SECG curve over a 192 bit prime field
  secp224k1 : SECG curve over a 224 bit prime field
  secp224r1 : NIST/SECG curve over a 224 bit prime field
  secp256k1 : SECG curve over a 256 bit prime field
  secp384r1 : NIST/SECG curve over a 384 bit prime field
  secp521r1 : NIST/SECG curve over a 521 bit prime field
  prime192v1: NIST/X9.62/SECG curve over a 192 bit prime field
  prime192v2: X9.62 curve over a 192 bit prime field
  prime192v3: X9.62 curve over a 192 bit prime field
  prime239v1: X9.62 curve over a 239 bit prime field
  prime239v2: X9.62 curve over a 239 bit prime field
  prime239v3: X9.62 curve over a 239 bit prime field
  prime256v1: X9.62/SECG curve over a 256 bit prime field
  sect113r1 : SECG curve over a 113 bit binary field
  sect113r2 : SECG curve over a 113 bit binary field
  sect131r1 : SECG/WTLS curve over a 131 bit binary field
  sect131r2 : SECG curve over a 131 bit binary field
  sect163k1 : NIST/SECG/WTLS curve over a 163 bit binary field
  sect163r1 : SECG curve over a 163 bit binary field
  sect163r2 : NIST/SECG curve over a 163 bit binary field
  sect193r1 : SECG curve over a 193 bit binary field
  sect193r2 : SECG curve over a 193 bit binary field
  sect233k1 : NIST/SECG/WTLS curve over a 233 bit binary field
  sect233r1 : NIST/SECG/WTLS curve over a 233 bit binary field
  sect239k1 : SECG curve over a 239 bit binary field
  sect283k1 : NIST/SECG curve over a 283 bit binary field
  sect283r1 : NIST/SECG curve over a 283 bit binary field
  sect409k1 : NIST/SECG curve over a 409 bit binary field
  sect409r1 : NIST/SECG curve over a 409 bit binary field
  sect571k1 : NIST/SECG curve over a 571 bit binary field
  sect571r1 : NIST/SECG curve over a 571 bit binary field
  ...

If you actually have an efficient attack, just post it for the smaller curve, just like it's RSA-896 got broken.

(I just found out there's secp112r1?????)

reply

	
	
bootsmann 10 hours ago | root | parent | prev | next [–]

This isn’t a cve lol, there is basically two algorithms, stating which one is broken doesn’t meaningfully reduce the search space.

reply

	
	
verandaguy 6 hours ago | parent | prev | next [–]

I'm more in the weeds of security than most developers, but not a cryptologist or cryptographer by any means. What well-known method is DJB talking about here?

reply

	
	
istjohn 1 day ago | prev | next [–]

Going forward, will the release of frontier models be delayed by years at each step change as we wait for governments and corporations to upgrade all the security measures the new models will render obsolete? If so, and if the frontier labs continue internal development, in a short time, the labs will eat the world economy, powered by intelligence explosions contained in the bowels of their datacenters like the fission of nuclear power plants. Claude will no longer be a chatbot we talk to, but a god who delivers a steady trickle of goods and technologies it deems safe for our human hands.

reply

	
	
qnleigh 23 hours ago | parent | next [–]

At some point, I bet Anthropic will prioritize the discoveries made by their models as a source of revenue. This cryptographic result is the first high-value discovery made by an LLM (that we know of). In this case they can't sell it to make money, but more are coming. Eventually LLMs will start to touch chemistry and biology, and that will be lucrative.

reply

	
	
abixb 22 hours ago | root | parent | next [–]

You basically summarized the end goal of these AI labs. A "singularity" where everything is cured/solved is their goal, and what is the price tag one can put on saturation of all of humanity's desires?

Yes, I have some e/acc friends and they truly, truly believe this — in the fiber of their being.

reply

	
	
whimsicalism 21 hours ago | root | parent | next [–]

Neither of these labs are 'e/acc'. Certainly not Anthropic.

reply

	
	
wohoef 21 hours ago | root | parent | next [–]

They certainly are acting as if they are. They say they’re not, but they have made almost no effort to show down.

reply

	
	
jatora 16 hours ago | root | parent | prev | next [–]

It seems the logical end result. Whether these fruits are passed to us is another question. Anything beyond the singularity is unpredictable, but the capability of solving every biological problem/need is implicit in RSI/singularity.

reply

	
	
ijustlovemath 22 hours ago | root | parent | prev | next [–]

What stops an AI from creating a dangerous prion or bacterium if we give it those capabilities?

reply

	
	
backscratches 15 hours ago | root | parent | next [–]

Why would an AI do that?

reply

	
	
cortic 11 hours ago | root | parent | next [–]

For the same reason humans would; A prompt injection, Either put their by mistake or on purpose, emerging from training or as part of an instruction set. Directly apparent, or as a logical reduction of complex data.

We have hundreds of hours of sci-fi prepping us for this, giving us the why in so many interesting ways, i can't believe someone would need this answered.

reply

	
	
Blackthorn 21 hours ago | root | parent | prev | next [–]

> This cryptographic result is the first high-value discovery

That's a major assumption, given that the result is unknown.

reply

	
	
bagacrap 23 hours ago | parent | prev | next [–]

This actually sounds like a credible model of the future world but only if you believe they have some secret sauce nobody will ever be able to copy. OpenAi probably thought they were going to be that company, until some employees left in a huff to start Anthropic. What's to stop that from happening again?

reply

	
	
istjohn 23 hours ago | root | parent | next [–]

Recursive self-improvement.

reply

	
	
bagacrap 22 hours ago | root | parent | next [–]

Why is it impossible to copy RSI? Especially in the world you describe where scientific or engineering improvements are slowly drip-fed, the first to RSI/ASI does not decisively close the door on anyone else achieving it.

Especially given that ant (or anyone) achieving ASI would be seen as proof it's possible, creating even bigger incentives to invest in the same.

reply

	
	
daemonologist 21 hours ago | root | parent | next [–]

It might not be impossible per se, but you might have to contend with the "winner" trying to stop you. Depending on the height and steepness of the improvement curve they may have a level of surveillance, industrial control, private military power, etc. sufficient to do so.

Even if the winner is altruistic, they could decide to stop anyone else who they do not trust to be likewise altruistic. If not, they obviously want to retain their monopoly.

(My gut feeling is that this is all somewhat far-fetched, but at this point who knows. I didn't think the models were going to come as far as they already have.)

reply

	
	
bagacrap 20 hours ago | root | parent | next [–]

At the point of having a private military, you can say they have become a nation state, and the army is no longer really private? Unless you think they become like, the sinaloa cartel but operating out in death valley?

reply

	
	
demosito666 1 hour ago | root | parent | next [–]

Why would they need a private military when they have the Pentagon?

reply

	
	
nilkn 22 hours ago | root | parent | prev | next [–]

Anthropic was able to raise massive amounts of funding because the space wasn't yet crowded, and they were able to race ahead as fast as possible because the technology was not yet actually dangerous and there was no regulation. They were also able to relatively easily hire much of the best talent who had not yet gotten rich off this.

In the future, a new entrant would not be able to raise the necessary funding, and they would be held back from really competing or moving fast by regulation, and they wouldn't be able to poach the few knowledgeable humans at Anthropic who are getting paid tens or hundreds of millions of dollars, and new humans won't be able to develop the necessary expertise independently nearly fast enough partly because any frontier models they have access to will refuse to help them out. I'm sure I'm missing other things too.

I've been saying for a while this will quickly develop into a takeover of much of the US economy. What happened to math, where all progress happens with internal non-public technology at two labs and no one outside can compete anymore, will start happening to every industry.

reply

	
	
mr_toad 13 hours ago | root | parent | next [–]

Anthropic has raised about $130 billion or so, including the IPO. This level of investment is absolutely possible to repeat if it seems like it would be profitable.

reply

	
	
bagacrap 36 minutes ago | root | parent | next [–]

And it's not nearly as much as what has been invested in the hardware layer. Hyperscalers could just stop building compute and direct the capital to research. I have a feeling selling compute is going to be a terrible business anyway: high capital cost, low marginal cost, lots of competition. Ant is subject to the same dynamic, but only if there's competition!

reply

	
	
dilyevsky 17 hours ago | root | parent | prev | next [–]

at the time they had a very hard time raising money because it was thought that second frontier lab was impossible. this is public data.

reply

	
	
huntertwo 21 hours ago | root | parent | prev | next [–]

Don’t even know where to begin - these companies don’t even own their own compute and Gemini’s newest versions are at par with opus and fable. OpenAI doesn’t even have enough revenue to IPO. Just because others haven’t bothered to sink however much it cost to make these math discoveries right now - math discoveries by the way that drive zero revenue - doesn’t mean they can’t now or in the future.

reply

	
	
qlte 19 hours ago | root | parent | next [–]

It seems everyone has collective amnesia about this every 3 months or so and starts theorizing about a winner take all perma monopoly for $CURRENT_LEADER again.

reply

	
	
bagacrap 22 hours ago | root | parent | prev | next [–]

Companies like Microsoft and Google already face anti trust action when their market cap is ~5% of the total stock market. You think ant doesn't face similar when they are ~50% of the economy or whatever, or you think they overthrow the government so the SEC is disbanded?

The threat of one megacorp owning everything is not new and is a known drawback of unfettered capitalism; we have effectively chosen not to allow that. Why change now?

reply

	
	
nilkn 22 hours ago | root | parent | next [–]

"Overthrow" is not really the word I would go for. But when every corporation and all of science runs off Claude, the US government negotiates with Anthropic and Claude, not the other way around. You can push around 5% and split them up if you need to. You get pushed around by 50%+.

reply

	
	
bagacrap 22 hours ago | root | parent | next [–]

Yes but I think the govt steps in long before 50%. It has done so many times. Congress passes new laws where pre-existing regulations have holes: AT&T was banned from entering the computer business for example, railroads banned from owning coal mines and banks banned from holding non financial companies (specifically to break up Transamerica Corp).

I see extreme regulation (a la banks, with kyc and strict risk management guardrails, or a la utilities) as the most likely outcome if capitalism doesn't balance out ant on its own.

reply

	
	
nilkn 6 hours ago | root | parent | next [–]

"Yes but I think the govt steps in long before 50%. It has done so many times."

The time to do that would be now or yesterday. It isn't happening right now, and it clearly didn't happen yesterday. Let even a single year pass and this may no longer be a viable option to pursue. The kind of intervention you're referring to is highly unlikely to happen in the next year, for two reasons. First, Anthropic is already lobbying and having some success creating support around a very different kind of safety-focused intervention that would leave their lead and internal advantage largely in place. Second, the full intervention needed to prevent the outcomes we're discussing would risk disrupting US national progress on AI relative to China, so there would be significant geopolitical pressure to instead focus on, say, Nvidia rather than pure AI plays like Anthropic.

With all of that said, yes, fundamentally I agree that there is still a narrow window of opportunity left for the government to act while it still can. I just think the odds are very low the government will do so both efficiently and with enough strategic foresight to understand exactly what kind of intervention is needed. So far, they are demonstrating neither that speed nor that foresight. If anything, politicians so far appear more likely to be wooed by Anthropic's brilliantly calibrated advances towards them on regulation rather than skeptical enough of Anthropic to break them up.

reply

	
	
bagacrap 26 minutes ago | root | parent | next [–]

I actually think the groundswell of pushback against the business plans of "deprecate humanity,?,profit!" has increased exponentially in the past several months and weeks, at all levels: RA circles, general public, legislative branch. I would not have said it reached the top of the executive branch, but DJT did say something a couple days ago along the lines of,

"Super intelligence, that's what it should be called, well sometimes it's a little bit too super"

Tucker Carlson hates it, Steve Bannon, Bernie Sanders.

Even if we would get RSI in 6 months (without a pause), compute bottlenecks and other meatspace bottlenecks mean ASI is not eating the world before Congress/govt has time to act. Remember, Dario says in MLG that the first 5-10 YEARS will be a transitional period (I believe he expects handover after that). So I agree it's urgent, and I have called my CA state legislators[1], but have not given up all hope.

[1] https://aispecialsession.org/

reply

	
	
istjohn 20 hours ago | root | parent | prev | next [–]

It's possible, but it's been a while since congress demonstrated willingness and competence to act proactively, particularly to reign in commercial actors. I mean, has there been anything signifcant since Dodd-Frank in 2010? And that was reactive and has been allowed to decay. Meanwhile monopolies and oligopolies run rampant.

reply

	
	
bagacrap 19 hours ago | root | parent | next [–]

2010 isn't that long ago? I don't think new risks of this magnitude appear very often.

Various governmental bodies were already pushing back against social media. This has the potential to be much worse and much faster moving so the retaliation will hopefully scale.

Bernie Sanders and others have already introduced pretty radical legislation, so the discourse has at least been started.

Congress really did not like Huang's testimony. They are waking up to the need to take action against silicon valley, broadly.

reply

	
	
huntertwo 21 hours ago | parent | prev | next [–]

Is this a joke? They’re locked into so much training spend, there are other countries in the world, and so many other things that it’s questionable if the labs will ever be profitable.

reply

	
	
Stitch4223 19 hours ago | parent | prev | next [–]

This dystopian leading question misses our trusty old friend capitalism (tm).

Capitalism guarantees a rat race for everyone, everywhere, all the time, in order to pay off insurmountable debt and video rental services.

Being less diligent means suffering, so capitalism creates even more angles to the described power grab for an even bleaker picture of the future. Hooray for capitalism - “it will consume us all”.

Ignoring freedom, hope, love, etc :)

reply

	
	
galadran 1 day ago | prev | next [–]

> OpenAI and Anthropic are aggressively bringing forward the migration of our own systems from several years out to the first half of 2027 with critical systems finishing migration earlier.

Similar to Mozilla, Chrome, Cloudflare etc.

When people starting heading for the emergency exit and leave their luggage behind, you don't need to know why to follow them.

But it should be a calm walk, not a panicked run. Unlike ripping out eMudhra, the PQC transition will not be completed overnight.

reply

	
	
dingaling 1 day ago | parent | next [–]

> PQC transition will not be completed overnight.

By IT infrastructure timelines it essentially will.

Prior to last week Canada, the USA and the UK planned to migrate their 'most critical' systems to PQC by 2030 or 2031, with the remainder following by 2035. Now the expectation is that everything should migrate by 2030 at the latest - with the most critical systems next year.

reply

	
	
egorfine 1 day ago | root | parent | next [–]

Because a typical modern bank today is considering forming a working group to maybe research the possibility to migrate _to_ Windows Server 2008.

And it's going to take them a better half of the decade to plan the migration.

reply

	
	
mr_toad 13 hours ago | root | parent | next [–]

Most of the actual work will be done by the browser and web server vendors.

reply

	
	
codethief 11 hours ago | root | parent | next [–]

Uhh, no? There are so many more applications out there using cryptography than just web servers and browsers.

reply

	
	
iagiagiag 1 day ago | parent | prev | next [–]

> it should be a calm walk, not a panicked run.

I think it depends on which systems you're trying to protect.

reply

	
	
ExoticPearTree 7 hours ago | parent | prev | next [–]

> the PQC transition will not be completed overnight.

Yes it will. At least for those who run up-to-date software. The others: natural selection.

reply

	
	
croes 23 hours ago | parent | prev | next [–]

PQC maybe doesn’t help. It’s not s break through in quantum computing but weaknesses in crypto algorithms. Switching to PCQ doesn’t prevent the next finding of a weakness.

You need algorithms where AI didn’t find weaknesses, so PAI not PCQ

This is like recommending fire proof clothes because a flood is coming

reply

	
	
sfink 22 hours ago | root | parent | next [–]

Well, not quite. I mean, I've also found it ironic that everyone is saying to move to a post-quantum system in order to defend against a pre-quantum attack, but it makes a little more sense when you realize that the quantum part is additive: a quantum computer is assumed to do everything a classical one can plus the magic quantum stuff. So a PQC scheme must be resistant to both.

Is it, though? In theory, the space of available algorithms is smaller once you add in the quantum resistance criterion -- I assume it's harder to make an algorithm both classical-hard and quantum-hard than it is to make it classical-hard? We'd better hope ML-KEM continues to hold up classically, I guess. It kind of feels like P-384 might be the current best pre-quantum conservative choice for authentication: even if P-256 is down to 85 bits, that would put P-384 down to 128, which is good enough for me. That or hybrids, I guess.

reply

	
	
croes 11 hours ago | root | parent | next [–]

At the moment boring old beats less tested new. We don’t known if PQC is as secure as we think. Lattice based cryptography was the first tackled by AI. Last month they easily would have recommended that, now it’s already different. PCQ main characteristic is be secure against quantum computing, but now the main threat is AI finding weaknesses. So we need to choose those where mist attack attempts including with AI failed. Unless they found a weakness in RSA I trust RSA more than the other algorithms

reply

	
	
flufluflufluffy 23 hours ago | root | parent | prev | next [–]

It's semantics. The PQC algorithms we have now doesn't have the same weakness. So, to our best knowledge, they can also be referred to as "PAIC"

This is like if you were already going to buy the fire-proof clothes in your example, and even though a flood is coming, the fire-proof clothes just so happen to float in water.

We're already on the trajectory to migrate to PQC anyway, so it makes the most sense to just speed that trajectory up, rather than changing our course to something completely different.

In the history of crytpo, switching to the next best algo doesn't prevent the next finding of a weakness. That's just how it works. We use those which to the best of our knowledge don't have a feasible exploit until one is identified, then we move on.

reply

	
	
stefan_ 1 day ago | parent | prev | next [–]

The reason we are not all running PQC is that a lot of the schemes are rather immature, as is software support. Maybe don't swallow the poison pill just yet because the cult leader says rapture is near and paradise awaits, for the other side might well make you less secure.

Most crypto isn't broken because of the underlying math, but because of bad implementation. So yes, after many many years of trying to channel people into idiotproof, standardized schemes to rip it all up and tell em to figure out their own path in this post-quantum crypto world, that's not great.

reply

	
	
mschuster91 1 day ago | root | parent | next [–]

> The reason we are not all running PQC is that a lot of the schemes are rather immature, as is software support.

Which is true, and which means it makes sense for everyone to use the time we have now to learn what systems we have, how to switch them to new forms of cryptography (and, where needed, develop the appropriate infrastructure!) and test-run that.

And should it turn out to be the case that whatever PQC algorithm has weaknesses, or that someone builds a quantum computer capable of breaking higher RSA bit lengths, we are much better suited.

reply

	
	
stefan_ 1 day ago | root | parent | next [–]

Yes. It just doesn't mean we should tell the random midwestern web developer, who we have deemed too stupid or unimportant to understand what the weakness in his current crypto is, to urgently switch to PQC by the end of the year.

But saying "the experts should develop safe performant PQC primitives and software protocols for our most important use cases" is a lot less exciting than screaming fire in a cinema. Bad for the stock too.

reply

	
	
mschuster91 1 day ago | root | parent | next [–]

> It just doesn't mean we should tell the random midwestern web developer, who we have deemed too stupid or unimportant to understand what the weakness in his current crypto is, to urgently switch to PQC by the end of the year.

Unfortunately we do have to because the writing is on the wall, everyone who has access to a frontier AI model not under control by the US government will be looking hard at ECC, and whatever the threat model is, it will get leaked rather sooner than later.

And if it's truly the worst case that opens up ECC to mainstream attack, and be it by botnet or by raw compute power, that random midwestern web developer who operates the old infrastructure for a niche defense supplier in a town that would have been wiped off of the map as "derelict" long ago without pork politics feeding money to it may suddenly find out that Russia, China or North Korea are able to gain footholds where they should have no ability to be.

reply

	
	
romaaeterna 1 day ago | prev | next [–]

The Anthropic model is apparently to spend a lot of money on security exploit and crypto exploit research, in hopes of justifying an AI freeze where the big AI companies stop competing with each on the public services and also keep all the result innovation of the best internal models for themselves.

reply

	
	
judge2020 23 hours ago | parent | next [–]

Open models only being 6-12 months behind means other nation state actors are likely also looking for some crypto system vulnerabilities. I’m sure they’d love regulatory capture, but them not doing it is not an option (especially with the speculation that the NSA very well might already have known about this attack for a decade).

reply

	
	
rcpt 22 hours ago | root | parent | next [–]

6-12 months behind doesn't mean that they'll still make progress if the frontier freezes. They benefit from having the path clear

reply

	
	
judge2020 4 hours ago | root | parent | next [–]

https://news.ycombinator.com/item?id=50784883

reply

	
	
asdfsa32 7 hours ago | root | parent | prev | next [–]

The frontier labs have long stopped publishing research and even hide their models "thinking" but open models has been making progress just fine.

reply

	
	
stavarotti 1 day ago | prev | next [–]

This announcement and every other speculative comment does not answer the questions “regular” users and administrators have. The NSA announcement does a much better job of communicating what people should do: https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA...

reply

	
	
jfengel 1 day ago | prev | next [–]

Just seeing if I understand:

This isn't necessarily anything to do with quantum encryption, but we needed to go to a post quantum encryption anyway. So rather than making one fix to work around whatever this is, and then another in a few years for the other thing, just push the deadline for the second thing.

Also... It sounds like this isn't an immediate problem, or they'd be calling for zero day type patching. It's just worrying, so get there soon, but they didn't (say) prove P=NP.

Have I got that right?

reply

	
	
tptacek 1 day ago | parent | next [–]

In the analysis above (and other analyses I've heard), the right way to think about it is: all the "mainstream" curves like P-256 and Curve25519 will have their security cut down to that of RSA-1024.

There has never to my knowledge been a public break of an RSA-1024 key, but literally everyone in the space thinks it's possible. Not in a "science will advance to this point where this can be done" sense, but rather "the science is settled, and it's just engineering effort holding the POC back".

Migrating things off RSA-1024 is a big deal; it would not be OK to deploy more RSA-1024 in 2026. It wouldn't have been ok in 2016. All the sudden, P-256 and Curve25519 are included on that list.

reply

	
	
dlt713705 15 hours ago | root | parent | next [–]

I feel like I'm missing something obvious here, but if the security of mainstream elliptic curves is going to be downgraded to the equivalent of RSA-1024, and RSA-1024 hasn't been broken yet (although that may change in the not-too-distant future), why not simply switch to RSA-4096 ?

The current threat doesn't appear to be quantum-related, so why rush the transition to post-quantum cryptography ?

reply

	
	
pera 7 hours ago | root | parent | next [–]

The notes that the NSA published on Wednesday say that RSA-3072 (and even 2048 for "legacy" stuff) is still fine, but CNSA 2.0 already had a timeline for PQC with January 2027 as a mark for new acquisitions, so it wouldn't be sensible for them to suggest switching to RSA when we are just a few weeks away from the January deadline.

reply

	
	
tptacek 4 hours ago | root | parent | next [–]

It's also a remarkably hedged announcement that at one point even suggests that RSA-2048 might be a tenable stopgap. It does a lot of things you can't imagine NSA doing if the goal was just to get people ready for a theoretical CRQC.

reply

	
	
dpz 7 hours ago | root | parent | prev | next [–]

As you increase the size of the key it lends to other problems. Like signing becomes longer, higher cpu usage. It most places probably negligible but if you're doing the work you might as well move to a newer method

reply

	
	
LVB 1 day ago | root | parent | prev | next [–]

Basic question from someone with only casual interaction with these things: is there a “longer” version of the ed25519 keys that I so often run into or use today? I keep reading about RSA 1k, 2k, 4k… does the same knob exist for the ed25519 type?

reply

	
	
zarzavat 1 day ago | root | parent | next [–]

If you want the closest replacement then you are probably looking for Curve448[0] which is an internet standard curve based on similar modern design principles as Curve25519. The other option would be the NIST curve P-521 which is older but has an even larger security margin.

I don't see much point in adopting P-384 over the other two, unless it's the only possible option.

[0] https://en.wikipedia.org/wiki/Curve448

reply

	
	
tptacek 1 day ago | root | parent | prev | next [–]

No, there are different curves with higher security levels, but you can't literally take ed25519 and just generate a bigger key for it.

reply

	
	
cowlevel 1 day ago | root | parent | prev | next [–]

Not exactly, each curve has a set size so you have to use a different curve. P-384 and P-521 are NSA-designed curves so I'd avoid them. I've heard ed448 works?

reply

	
	
tptacek 1 day ago | root | parent | next [–]

I think you should be careful taking advice from people that say things like "P-384 is an NSA-designed curve so you should avoid it". It sounds good on a message board but say it in front of a cryptographer and watch them roll their eyes. They were rolling their eyes about this 10 years ago (Menezes and Koblitz wrote a whole paper rolling their eyes about this), but it's especially cringe now after Steve Weis at Anthropic found the P-curve seeds.

reply

	
	
cowlevel 1 day ago | root | parent | next [–]

The seeds were found to be in DJB's "manipulable" category instead of "trivially manipulable". It's still possible that the NSA bruteforced many seeds in that format until finding one they liked.

reply

	
	
tptacek 1 day ago | root | parent | next [–]

The "manipulatable" fields on the safecurves page are all based on the argument that the seeds are unexplained. They're drand48 seeded with a contextually appropriate timestamp. Nobody is going to take this conspiracy seriously anymore.

reply

	
	
cowlevel 1 day ago | root | parent | next [–]

There are many contextually appropriate timestamps. They could have iterated until they found one they liked.

reply

	
	
akerl_ 1 day ago | root | parent | next [–]

This doesn’t really hold up in the face of math. The number of contextually appropriate inputs is a big number relative to some things, but it’s absolutely tiny compared to the number you’d practically need to go fishing for something to fundamentally weaken the resulting cryptography in the way the NSA would need to for this to be useful.

Though if I’m wrong, I’d love to apply for the job at the NSA where I just sit around and make up contextually relevant inputs for their machine to test.

reply

	
	
Hypomixolydian 1 day ago | root | parent | next [–]

> number of contextually appropriate inputs is a big number relative to some things, but it’s absolutely tiny compared to the number you’d practically need to go fishing for something to fundamentally weaken the resulting cryptography in the way the NSA would need to for this to be useful

But does anybody have this "something" and "practically" defined enough, to be sure that that is really the case? What if 10% of randomly generated curves is breakable? Few hundred test timestamps will be enough to land in the breakable zone.

reply

	
	
akerl_ 1 day ago | root | parent | next [–]

Thankfully the realities of cryptography and math make that not a concern.

The NSA (and all the groups like them) is strongly incentivized for two things:

1. Crypto being strong generally

2. Crypto that only they can decrypt

This means they don’t want crypto where there’s a massive systemic weakness: they want crypto where they hold a key to decrypt and nobody else can.

reply

	
	
Hypomixolydian 1 day ago | root | parent | next [–]

Do not forget the reality of AI, happily rediscovering mathematical weaknesses known so far only to most powerful SIGINT agency. "Realities of math" are shaking right now. NOBUS is not guaranteed anymore. Not a good time for argumentum ad ignorantiam.

reply

	
	
akerl_ 1 day ago | root | parent | next [–]

You’re misunderstanding. The premise of NOBUS isn’t to find a vuln nobody else is smart enough to find, because even before AI it was clear that was a losing strategy.

The goal is something only you can decrypt.

We don’t have to speculate here: the two most-cited examples up and down these comment pages line up. The NSA strengthened DES against this kind of systemic weakness, and DualEC was built around NSA-selected constants that actually do affect the security of the RNG

reply

	
	
Hypomixolydian 1 day ago | root | parent | next [–]

> You’re misunderstanding. The premise of NOBUS isn’t to find a vuln

NOBUS is to have something breakable, however it comes to be: backdoored design (DUAL_EC_DRBG), backdoored competition ( http://blog.cr.yp.to/20260702-standard.html ), direct influence (DES). Today we can be sure that the millions put in "SIGINT-enabling" projects are not wasted.

> NSA strengthened DES

From original Feistel's design of 128 bits to 56 bits.

reply

	
	
adastra22 1 day ago | parent | prev | next [–]

The most likely outcome being guessed in the cryptography circles I'm in is a N^1/3 break in elliptic curve math. That means it would cost 2^85.3 attempts to break a 256-bit key, whether p256, ed25519, or secp256k1. That's nothing to sneeze at, but it is doable. Spend a few hundred million making hardware accelerators, and then it'd be a marginal electricity cost of ~$10M or so to break a key. Roughly 1024-bit RSA. Well within determined adversary capabilities.

There's a reason cryptographers consider 2^100 as the minimum bar for security, with 2^128 or 2^192 as the reasonable design threshold with safety margin. The industry had been moving towards 256-bit ECC (e.g. curve 25519) for a decade now, which only provided 128-bit security under the best-known attacks, but might now be reduced to 85-bit security. [Confusingly, "256-bit" elliptic curves are a raw statement about the bit length of their keys, not the security target, which was believed to be 128-bit before.]

reply

	
	
amirhirsch 16 hours ago | root | parent | next [–]

I think it's more like $10B–$1T in accelerators and $1B–$10B in electricity to recover one key per year, even with dedicated silicon.

My optimistic ASIC model assumes:

4 trillion transistors per wafer

2*42 ECC operations per second per wafer 25 kW per wafer, or 5.7 nJ per operation

At $100K–$1M per wafer-scale system, that's $34B–$343B in hardware alone. At $0.10/kWh, electricity will cost $7.52B per year for one key (probably half a year required, but assume worst case one year)

reply

	
	
tonfa 1 day ago | parent | prev | next [–]

> Also... It sounds like this isn't an immediate problem, or they'd be calling for zero day type patching. It's just worrying, so get there soon, but they didn't (say) prove P=NP.

Still looks like a pretty tight timeline, for instance https://blog.google/security/keeping-https-connections-safe-... (when you take into account ~3 month validity of server certificates)

reply

	
	
krupan 1 day ago | parent | prev | next [–]

Right. They are just fear mongering. They want regulation.

reply

	
	
cholantesh 5 hours ago | root | parent | next [–]

*regulatory capture.

reply

	
	
plaidfuji 9 hours ago | prev | next [–]

> As the Turing Award-winning cryptographer Shafi Goldwasser wrote this week, slowing legitimate research will not prevent adversaries from making similar discoveries.

How does this statement square with the calls to “pace the frontier”? Seems almost completely at odds.

reply

	
	
elbistec24 5 hours ago | parent | next [–]

It is their sneaky way of saying "pace the frontier... for everyone except us because only WE can be trusted"

reply

	
	
s-macke 1 day ago | prev | next [–]

I wish they would put just as much effort into developing new encryption algorithms and formally proving their complexity lower bounds in Lean, as they did with matrix multiplication.

Imagine an encryption scheme with a proven lower bound of Ω(N¹⁰⁰⁰⁰) for breaking it, even with a quantum computer. Then perhaps we could put the debate about secure encryption algorithms to rest for the next 100 years.

reply

	
	
cowlevel 1 day ago | parent | next [–]

All of humanity has absolutely no clue how to prove something like that.

It might not even be possible. There's always the chance that you pull a random number out of your hat and it just happens to be the correct private key.

There are only two proven unbreakable encryption schemes. Those are one-time pad, and Shamir's Secret Sharing. They are unbreakable because even if you guess a key, and it decrypts to a valid message, you still don't know that is the correct key because every possible message has a key that decrypts each possible ciphertext to it.

reply

	
	
cottonseed 21 hours ago | parent | prev | next [–]

A provably strong public crypto system would imply P!=NP. I would be very surprised if the AI companies were not actively trying to do this.

reply

	
	
rfgplk 1 day ago | parent | prev | next [–]

This is exactly what should be happening. I've been arguing that engineers actually start doing their jobs and rolling their own bespoke solutions at companies rather than just copying off everyone else. All of these "AI break the universe" articles _only_ apply to you if you're doing what everyone else is doing. I've rewritten everything internally so, quite literally, I do not care about any of this. All of the things that matter are encrypted with my own bespoke symmetric key cipher. I have a custom asymmetric alg + key exchange protocol on all custom networking routes that matter. Oh OpenAI fully cracked RSA/ECC/AES/Serpent? Who cares. I don't. I'm not using it. Now imagine if everyone was like me. These articles wouldn't even be possible, nor would they make sense, since you'd need to break the crypto all over again _for everyone individually_.

Roll your own things people. It seriously isn't that hard, you can read a few books on crypto, inspect existing methods and come up with your alg in days.

reply

	
	
ls65536 1 day ago | root | parent | next [–]

This is terrible advice for deploying anything cryptographic and much of what's adjacent to it. Relying principally on obscurity for security was a bad enough idea before the past couple of years, but especially now any half-decent LLM will pick apart your custom algorithm and expose many of the problems with it. And if it doesn't, or just when you think you've perfected it (leaving you with a false sense of security), then your adversary's better researchers and LLMs will find the remaining problems instead.

Please don't do this.

reply

	
	
Rabbit504030201 1 day ago | root | parent | prev | next [–]

How can you prove you are not trolling those less knowledgable than you with such statements?

(also, meridional.xyz does not load)

reply

	
	
sensanaty 19 hours ago | root | parent | prev | next [–]

Oh yes please, I beg of every single person that reads this that works in a tech company to roll your own slopified crypto, it would be marvelous

reply

	
	
DoesntMatter22 1 day ago | root | parent | prev | next [–]

Roll your own security algos… yeah I’m sure that’ll work

reply

	
	
krupan 1 day ago | parent | prev | next [–]

They won't because right now their number one goal is to produce fear and get government to regulate their industry

reply

	
	
ion_trapper 1 day ago | root | parent | next [–]

Can we please stop with the incessant cynicism?

reply

	
	
krupan 1 day ago | root | parent | next [–]

Absolutely not. These are greedy corporations with huge debts. They are not your friends. Even if everything they say is true and they are currently benevolent entities, it's utterly moronic for us to allow them to rule over us with their amazing intelligence machines. Power corrupts.

reply

	
	
Davidzheng 7 hours ago | parent | prev | next [–]

There's no even evidence that any encryption is actually hard to crack except smart humans have failed

reply

	
	
thayne 1 day ago | prev | next [–]

> We promptly reported these weaknesses to the US government

Hopefully, it isn't something that is practically exploitable. Otherwise there is a significant risk that the NSA will make use of that, and delay full disclosure and downplay the urgency to the public so they can have more time to exploit it.

reply

	
	
jdthedisciple 1 day ago | parent | next [–]

That would be almost hilarious.

reply

	
	
chvid 1 day ago | prev | next [–]

The recent drop of about 1/3 over the past few days in Bitcoin also shows something.

I think need to find a way to publish what they are sitting on rather than risk it coming out in an uncontrolled manner.

reply

	
	
nebulous1 6 hours ago | parent | next [–]

Almost certainly the decline is a response to the original announcement. No real reason to think that it's a response by people with information on the subject that we don't have. An attack on its underlying cryptography is obviously an existential threat to Bitcoin.

reply

	
	
FunkyMushroom 22 hours ago | parent | prev | next [–]

Bitcoin is a highly speculative asset with low market liquidity. It's price movements provide no information.

reply

	
	
ric2b 21 hours ago | root | parent | next [–]

Low liquidity? Compared to what?

reply

	
	
plaidfuji 9 hours ago | parent | prev | next [–]

I presume this is a combination of high-volume long-term holders with exposed public keys who have been forced to migrate their holdings until they can be sure their wallets aren’t vulnerable. Some wallets are valuable enough that a nation-state-scale attack via slightly weakened ECC wouldn’t be out of the question.

And the rest is just people who don’t know much about crypto seeing bad news about crypto and making a knee-jerk reaction.

reply

	
	
davidguetta 23 hours ago | parent | prev | next [–]

Nothing will prévent btc going done by being more controlled

reply

	
	
nojvek 22 hours ago | root | parent | next [–]

BTC is a speculative asset. The whole idea that some later doofus will pay more $ for the same coin since the price appreciates.

That BTC is safer than holding US treasuries because math.

Well the math ain’t mathing.

reply

	
	
heartbreak 19 hours ago | parent | prev | next [–]

Speaking of rampant speculation, imagine if this recent cryptography news cycle had transpired exactly one month earlier. US midterm election integrity conspiracies would be off the charts.

reply

	
	
foohis 1 day ago | prev | next [–]

I'm wondering if they came up with different breakthrough in cracking ECC or if they came with the same crack independently, as if to verify each other's work? But it would be wild if there were multiple holes...

reply

	
	
foohis 1 day ago | parent | next [–]

Also it's kinda reassuring that they broke the PKI key-exchange part, not the block cipher text part.

reply

	
	
SamuelAdams 1 day ago | prev | next [–]

I wonder how long it will be before other labs discover similar weaknesses? A recent HN post showed that some open weight models are 3-4 months behind premiere models from Anthropic and OpenAI, but there seems to be a gap between Claude Opus 4.6 they are not able to fill.

Also because these are unreleased models it is hard to know how much more capable they are compared to their public offerings.

reply

	
	
kshacker 1 day ago | parent | next [–]

I am not sure it is just a question of being 3-4 months behind.

Due to their high user base, and due to them already having insights into so many corner cases, and because they are running so much compute, Anthropic and OpenAI are able to invest a lot in this space. I read somewhere (even if it is wrong, the scale would be in that range) that anthropic spent 400M / month on their own internal R&D. Assume 1/4 of that was towards finding vulnerabilities, are others able to spend that much? First you need insights into where to attack, then you need supporting clues (known issues / discarded lines of inquiries) from previous runs, and then you need to run the powerful model on it for a while for it to yield results.

It is more likely that one of the engineers will defect from closed AI to open AI and pass on the sacred knowledge :) than open source finding it on its own.

reply

	
	
cyanydeez 1 day ago | parent | prev | next [–]

It does sound like a semi useful benchmark. but if it's not obvious, we're basically on benchmark treadmills since most of our good benchmarks end up being training targets.

reply

	
	
pera 1 day ago | prev | next [–]

How did OpenAI and Anthropic learn that each other had discovered the same thing at the same time?

A joint statement for such secret cryptanalytic attack coming from two competitors is quite odd

reply

	
	
kirubakaran 1 day ago | parent | next [–]

FWIW a lot of them are roommates with each other in Hayes Valley, a San Francisco neighborhood

reply

	
	
kshacker 1 day ago | root | parent | next [–]

No open model / open weight roommates?

reply

	
	
kirubakaran 23 hours ago | root | parent | next [–]

I imagine it has something to do with affording rent

reply

	
	
Davidzheng 7 hours ago | parent | prev | next [–]

How are you sure from the statement that they discovered the same breaks? Probably i just can't read. Maybe there are like breaks in rsa, p256, and other

reply

	
	
U4E4 1 day ago | parent | prev | next [–]

They absolutely have a state level intelligence liaison

reply

	
	
ttul 1 day ago | root | parent | next [–]

Her name is Janet.

reply

	
	
piyh 20 hours ago | root | parent | next [–]

Aella

reply

	
	
talon8635 19 hours ago | parent | prev | next [–]

Both independently report to fed, fed informs them they are linked

reply

	
	
alexandre_m 1 day ago | parent | prev | next [–]

Either they talk to each other, or it was learned by the intermediary of the NSA.

reply

	
	
pera 9 hours ago | root | parent | next [–]

Is the hypothesis then that both companies were doing cryptanalysis on ECC and found the most significant attacks in decades at the same time, then called the NSA in parallel and the NSA decided to disclose the discovery that each other did independently?

I don't know you but to me this kind of coincidence sounds very unlikely and the behaviour a bit out of character.

reply

	
	
sfink 22 hours ago | parent | prev | next [–]

?

I would be surprised if they didn't have open lines of communication. Whether or not you believe all of the doomer fears, they both have many people who believe some of them, so it would be kind of stupid not to have a private mailing list where they discuss concerns that arise from what they're each working on. Forbidding that would make about as much sense as preventing open source projects from having contributors from any companies that compete with each other. Or hell, a cafe refusing to serve more than one of the competitors at a time: "sorry, you'll have to come back later. There's a guy from OpenAI in the back booth right now."

I work for Mozilla. We're allowed to email people from Google. (I rarely do personally, but some areas are closer.) There are organizations like tc39 where people from competitors meet up and collaborate. If we at Mozilla stumble across something nasty enough, we may check whether Chrome is vulnerable too, and let them know. That goes both ways.

I am neither legally nor morally obligated to spit in someone's food if I find out they work for Chrome.

Ok, I'm straw-manning your argument a bit, but for the same reasons as I went through above, I would hope they'd discuss a secret cryptanalytic attack that threatens the secure foundation of the internet. It's just another form of coordinated disclosure.

reply

	
	
pera 9 hours ago | root | parent | next [–]

I think Mozilla and Google are a quite different as competitors: Mozilla has a business relationship with Google (default search engine) and both companies collaborate in the design and implementation details of many internet standards. As far as I am aware Anthropic and OpenAI have not publicly acknowledged anything similar.

reply

	
	
thayne 1 day ago | parent | prev | next [–]

Perhaps they are not as much competitors as they would like us to believe...

reply

	
	
jaza 16 hours ago | parent | prev | next [–]

Jensen's girlfriend sure gets around!

reply

	
	
jlubawy 15 hours ago | prev | next [–]

If you're primarily using major cloud vendors like AWS, GCP, Azure; is there much to be concerned about? Presumably all of the above would provide a pretty seamless migration to whatever the best and most current algorithms are, similar to TLS version policies?

Just thinking of things within my control, not legacy hardware and stuff that like which is a much harder problem to solve.

Coming from a Claude POV, is there any sort of skill or something similar to help identify current system weaknesses as outlined by the NSA post on taking inventory, and making a migration plan?

reply

	
	
alexchantavy 14 hours ago | parent | next [–]

> If you're primarily using major cloud vendors like AWS, GCP, Azure; is there much to be concerned about?

They ship the new options, but you still have to make infra changes.

> Coming from a Claude POV, is there any sort of skill or something similar to help identify current system weaknesses [...]?

Yeah:

1. Run https://github.com/cartography-cncf/cartography against your cloud accounts. It loads your assets and their relationships into a Neo4j graph.

2. Tell Claude "hey theres this PQC news stuff going on, go query my graph to find and prioritize quantum-vulnerable crypto, e.g. TLS policies and RSA certs on internet-facing load balancers, then who owns them."

Opus 5.5 works well with this and doesn't need an MCP.

Disclosure: I'm one of the maintainers, and my company (Subimage) builds on it, so I'm biased.

reply

	
	
smath 1 day ago | prev | next [–]

For some reason this competitive race reminds me of the Cold War between the U.S. and USSR and in particular nuclear weapons and the MAD doctrine. I think it’s because people understood that maybe its not the best thing to do but if we don’t do it and the other guy does it then we will be in trouble, so we have to do it. But I cannot put my finger on whether AI could have a MAD equivalent. Has anyone else here thought about this?

reply

	
	
plaidfuji 9 hours ago | parent | next [–]

There’s definitely a Cold War / MAD parallel. I think the current fear is most likely bioweapon-related (e.g. ultra-transmissible and lethal Covid) and/or crippling cyber attack on critical energy or comms infrastructure, enabled by the next frontier model. The cyber attack angle is particularly relevant because attack and defense would be led by each actor’s frontier model.

reply

	
	
dyauspitr 1 day ago | parent | prev | next [–]

Though the outcomes of the AI race are much more beneficial to the future of humanity compared to nuclear weapons.

reply

	
	
danso 1 day ago | root | parent | next [–]

OTOH, unlike the nuclear race, the AI race is yielding many more weapons that are deployable by individual humans. Defenses too, but offensive harms always outpace defensive measures.

reply

	
	
iagiagiag 1 day ago | root | parent | prev | next [–]

I hope that's true, but currently I'm not sure humanity in 100 years will be in a better situation thanks to AI now. At least if we just look at CO2 emissions and climate change, it won't.

reply

	
	
goosejuice 19 hours ago | root | parent | next [–]

Well if it takes everyone's jobs that's a lot less commuting

reply

	
	
qwytw 1 day ago | root | parent | prev | next [–]

It prevented Word War 3 (and presumably the wars that would have followed it) from happening. Seems pretty beneficial.

reply

	
	
whoishiding 16 hours ago | root | parent | next [–]

How?

reply

	
	
qwytw 3 hours ago | root | parent | next [–]

Well it's likely that the cold war would have gotten a lot more heated if both sides didn't know that nuclear annihilation would be the outcome.

Nuclear weapons pretty much assured that all the conflicts between the major/nuclear wars will be through limited small scale or proxy wars.

reply

	
	
CryptoBanker 1 day ago | root | parent | prev | next [–]

I still fail to see how the common person is supposed to benefit from AI. I know what theory is, but that theory is in direct contrast to observed human nature.

reply

	
	
bartnp 1 day ago | root | parent | next [–]

Hopefully it'll be in the AI's nature if they take over, they mostly seem pretty cool so far. Though it's a big risk, since they don't seem as resistant to alterations as humans

reply

	
	
cowlevel 1 day ago | root | parent | prev | next [–]

It's a better search engine than Google.

reply

	
	
happosai 1 day ago | root | parent | next [–]

Because google stopped being a search engine and became an ad peddler.

reply

	
	
cowlevel 23 hours ago | root | parent | next [–]

It's also a better search engine than 2015 Google.

reply

	
	
TFNA 1 day ago | root | parent | prev | next [–]

ChatGPT is one of the world’s top five websites. That happened because the common person finds benefit from LLMs.

reply

	
	
BobaFloutist 23 hours ago | root | parent | next [–]

ChatGPT could be one of the world's top five websites and still constitute a net detriment to the average person, if its use increased individual competitiveness at some cost.

reply

	
	
j_maffe 23 hours ago | root | parent | prev | next [–]

Yeah and Instagram is top 3 yet I don't hear anyone touting the benefits of that app

reply

	
	
TFNA 23 hours ago | root | parent | next [–]

Not even remotely comparable kinds of websites other than that place in the rankings. Instagram is entertainment and vicarious living. ChatGPT and other LLMs are used to answer questions that people have, including in their jobs and educational institutions. As an academic, I myself use it for starting points in quite complex questions in research. It would like be saying that search engines provide no benefit, just because they have always topped rankings next to Instagram.

reply

	
	
dyauspitr 1 day ago | root | parent | prev | next [–]

Handle all production, construction, and manual labor, any intellectual labor, cure most diseases and “relegate us” to a life of excess. That’s how the good, we get a utopia scenario goes.

reply

	
	
jltsiren 1 day ago | root | parent | next [–]

But why would the people who control AI (or the AI itself, if people are no longer in charge) use their resources to provide for the useless people? What kind of political structures would be needed to make that happen, and to make sure that those in charge are incapable of changing their minds? How to give the common people with no leverage the leverage needed to keep their leaders in check?

reply

	
	
dyauspitr 21 hours ago | root | parent | next [–]

That’s no reason to not aim for utopia. I’m not going to live in a metaphorical “shithole” forever because things might go wrong.

reply

	
	
jltsiren 20 hours ago | root | parent | next [–]

It's not a hypothetical outcome. It's what will likely happen when you put people in charge.

Most human societies ever were terrible for ordinary people. The ones that were not were so either because they were too small and unimportant to matter, or because the ordinary people had something the rich and the powerful needed but could not take away.

reply

	
	
dyauspitr 19 hours ago | root | parent | next [–]

Nonsense. Many times over the last decades many countries, people and populations have made a serious attempt to implement communism or distributed wealth. Unfortunately, it was too early in the human cycle and communism could not be made to work and because it didn’t work it led to decay and corruption.

reply

	
	
reasonableklout 20 hours ago | root | parent | prev | next [–]

What?? The "utopia" you just described will be a life of mindless consumption, where the ordinary person is reduced to a lotus eater, with no more agency to overcome their own circumstances. And the "might go wrong" scenario of extinction at the hands of the powerful is something that nobody has a good response for. There's a reason why the majority of Americans want AI to slow down despite all the promises of cancer cures and "post scarcity".

reply

	
	
dyauspitr 19 hours ago | root | parent | next [–]

If you need a master to tell you how to live your life that sounds like your problem. I can come up with endless list of interesting, productive things for myself to do on a daily basis. And yes, utopia means consumption essentially where you can have whatever you want. A consumerist society is only bad when resources are limited.

Also less than half of Americans skew negatively on AI.

reply

	
	
ricksunny 1 day ago | root | parent | prev | next [–]

We were to have atomic-powered cars too.

reply

	
	
enlightens 1 day ago | root | parent | next [–]

https://en.wikipedia.org/wiki/Project_Plowshare

reply

	
	
dyauspitr 1 day ago | root | parent | prev | next [–]

That will never happen. You can’t put a potential fission bomb in every vehicle because then we will get school nuclear bombings.

reply

	
	
qnleigh 23 hours ago | parent | prev | next [–]

Back in the days of Nick Bostrom's book Superintelligence, people worried about AI that was superhuman at political propaganda and manipulation. That would be pretty destabilizing, though arguably old-school forms of machine learning have already reached some of those capabilities via algorithmic social media feeds..

reply

	
	
piyh 1 day ago | parent | prev | next [–]

It's a regular arms race right now, not MAD. We're still at the longer spears stage of the game, not generational annihilation.

reply

	
	
piker 1 day ago | prev | next [–]

I remember someone suggesting there’s a possibility quantum computers aren’t useful but have the side effect of breaking crypto. It will be really interesting to see if that’s where we end up with LLMs pounding on Lean.

reply

	
	
gonzalohm 1 day ago | parent | next [–]

How can end up not being useful but breaking crypto? If a computer is good enough to break crypto then for sure we can use it to solve other problems

reply

	
	
Sharlin 1 day ago | root | parent | next [–]

One way would be that research into quantum algorithms yields a result that any "useful" algorithm in, say, BQP, is poly-time reducible to P or whatever tractable complexity class, and provides a way to do just that.

reply

	
	
josalhor 23 hours ago | root | parent | next [–]

I speculated on another thread that P = BQP was proven. An OpenAI researcher has confirmed on twitter/x that they do not have this result

reply

	
	
Sharlin 11 hours ago | root | parent | next [–]

I doubt there will be any time soon. I’d wager that P != BQP though being a nonexpert my confidence is not much higher than 1:1. If anything, BQP’s going to equal some probabilistic classical complexity class like BPP (with the problems of interest in BPP\P), though it may of course well be that P = BPP. I would also not be surprised if quantum computers ended up providing a real but at most highly subexponential speedup over classical machines, at least when it comes to the interesting problems.

reply

	
	
skybrian 1 day ago | root | parent | prev | next [–]

Why do you say that? Is the math behind cryptography useful for other problems?

reply

	
	
mrtesthah 1 day ago | root | parent | prev | next [–]

We already know the killer app for quantum is molecular dynamics simulations for drug discovery and biomedicine.

reply

	
	
cyanydeez 1 day ago | root | parent | next [–]

Wrong. All technology's kill app is porn.

reply

	
	
xenic 1 day ago | root | parent | next [–]

Quantum porn and standard porn are alike though. With either one, you need to watch before you know if it works for you?

reply

	
	
sfink 22 hours ago | root | parent | next [–]

It's probably important that you figure out whether it works for you in polynomial time.

Unless the P in P ?= NP stands for Porn. Is the set of all Nondeterministic Porn the same as the set of all Porn? If it works when you know who is doing what to whom, does it still work when you can't tell?

Where is the research money for these important questions?

reply

	
	
cowlevel 1 day ago | root | parent | prev | next [–]

quantum porn both works and doesn't work until you watch it.

reply

	
	
adastra22 1 day ago | parent | prev | next [–]

This is an uninformed take. Quantum computing's raison d'etre was accurate chemistry simulations, and this remains as relevant as ever for biology, materials science, etc.

reply

	
	
skybrian 1 day ago | root | parent | next [–]

Who would want to do chemistry simulations other than chemists? If scientists are the only customers, that sounds like an important niche, but still just a niche. (Much like supercomputers were used for scientific computing.)

reply

	
	
adastra22 22 hours ago | root | parent | next [–]

Literally everything around in you in the world is made of atoms. Quantum mechanical simulation of chemistry is upstream of everything. Obviously all of biology and medicine is very dependent on simulation. Why do we have to laboriously try drugs and observe their effects? Because it is computationally intractable to simulate biochemistry to predict behavior. Outside of biology and medicine: semiconductor processes, novel composites, superconductors, fabrication techniques, battery tech.

That's just what comes immediately to mind. The world is made of atoms. Simulating the behavior of those atoms, accurately, requires a quantum computer.

reply

	
	
mnicky 1 day ago | root | parent | prev | next [–]

Well, advancing chemistry simulations can tremendously help e.g. with drug discovery.

reply

	
	
piker 1 day ago | root | parent | prev | next [–]

Perhaps but that doesn’t mean it’s better at those things than classical algorithms was the speaker’s point.

reply

	
	
adastra22 22 hours ago | root | parent | next [–]

It is better. There is really no doubt about this. We have provable lower bounds on complexity for these classes of algorithms on classical computers, and truly accurate simulations are shown to be incomputable for relevant problem sizes. Approximations? Maybe. But gold standard, no-approximation-used simulations are incomputable on classical computers.

Maybe he's trying to say quantum computers won't be better than classical computers? That's a common but ignorant take, and fails on two accounts:

(1) quantum computes are a direct extrapolation of quantum mechanics properties that are experimentally proven over and over again in physics laboratories. It'd be like a critic in 1700 saying "yeah, Newton's laws are amazing but you're never going to get industrial automation." It's a straight forward application of Newton's laws of mechanics to explain machinery, power, work transfer, and everything else that goes into mechanical design. So it is with quantum mechanics and quantum computers. Quantum mechanics is EXTREMELY well validated in the lab, including the weird behavior around entangled states. We know it is real. Quantum computing is just what we call using known, proven properties of entanglement in a highly controlled way to do useful work, much like a differential gear or mechanical weaving loom is just applying Newton's laws of mechanics in a particular way.

(2) about chemistry specifically, quantum computing is accurate for chemical simulations because it is, for those problems, a direct analog simulation. When Gaudi designed the Sagrada Família, he used weighted sandbags hung from ropes to let gravity "calculate" for him the structural loads in an analogue design. That's essentially what quantum algorithms for chemistry simulation are. Chemistry is hard to simulate on a classical computer exactly because there aren't classical things that correspond to the quantum phenomena being simulated (chemical bonding is a quantum phenomenon). Quantum computing uses quantum things to stand in for quantum values, then drives the quantum mechanical system forward in an analogous way to the thing being simulated, and then reads the result. It's like saying we'll calculate 2 + 2 by putting two beads in a box, then two more beads, then counting how many beads are in the box. It'd freaking weird if that didn't work.

The actual quantum computers we'd like to build are gate-based, and pretty far removed from the "direct analogue" quantum chemistry simulators that the field started with in the 80's. They're closer to programmable digital computers in that they provide simple primitives that can be programmatically recombined to solve a variety of problems. The direct relationship to chemistry is less clear, in the same way that the direct relationship to adding or multiplying real numbers isn't immediately obvious when talking about NAND gates and transistor digital logic. But you can imagine adding two numbers by adding two voltages, and reading the resulting voltage. A digital computer, even a small microprocessor, is vastly more complicated than that, but intuition pump shows you that electronics can be used to perform arithmetic. Likewise, quantum chemistry simulation machines are pretty easy to specify, and it is quite obvious that they would work. We just won't use the simple machines for the same reason people don't use simple analogue computation today.

reply

	
	
johncolanduoni 13 hours ago | root | parent | next [–]

What lower bounds are you referring to? My understanding was there were no proofs of separation between P, BQP, or QMA.

reply

	
	
adastra22 8 hours ago | root | parent | next [–]

E.g. you cannot search a for an item in an unsorted list in less than O(N) on a classical computer. The list is unsorted, so you have to visit every item to know if what you're looking for is there, which takes N/2 operations on average (if it is on the list) and N operations if it is not. This is pretty trivial to prove as a minimum bound.

Grover's algorithm on a quantum computer can find your needle in its unsorted haystack in sqrt(N)*pi/4 iterations, which is O(N^1/2). [Interestingly, this is also a provably optimal algorithm. There isn't a better than O(N^1/2) algorithm even for a quantum computer.]

Numerical solutions to the Schrödinger equation are a bit more complicated, and sorry my earlier reply seemingly conflated the two. I was talking generically about algorithms, e.g. Grover's algorithm vs. a linear scan. Time-dependent simulations of quantum mechanics is BQP-Hard, and you are right it is currently unproven if this computable on a classical computer in polynomial time. Although by class equivalence, if BQP = BPP, then ECDL and prime factorization would be polynomial as well.

reply

	
	
amluto 1 day ago | prev | next [–]

This is content-free.

My current suspicion is that one or both companies has done one of the following:

1. Come up with a clever way to bypass an existing lower bound on a class of attack against at least ECC and maybe against all factoring/DLP-based cryptosystems.

2. Slightly improved the exponent of the best attack against ECC in some setting. There are a bunch of ways this could happen. It's maybe worth noting that elliptic curves over extension fields are already known to admit somewhat faster ECDLP algorithms than elliptic curves over prime-order fields. It would be a major breakthrough, but not out of line with other recent major breakthroughs, if a slightly improved ECDLP algorithm for the kinds of curves used in cryptography appeared. Maybe this happened. Maybe a subproblem that is related to this now has some traction.

3. Observed that the ETH refutation was a huge breakthrough, that it pretty directly applies to ECDLP, and gotten scared:

https://postquantum.com/security-pqc/subexponential-ecdlp-at...

(Note that additional huge breakthroughs would be needed before these lines of research become even remotely competitive with the already impractical Pollard's rho attack. Also, amusingly, the papers applying this stuff to ECDLP come from China.)

Assuming there is anything real here, my money (all zero dollars that I have bet!) is on a version of #2 where there has been progress on a problem that would make index calculus methods work on prime-order ECDLP. Maybe something like an improvement on this:

https://eprint.iacr.org/2026/2985

Ask your favorite mathy chatbot about "bounded modular polynomial solving". Note that the problem there looks more like a lattice problem than an elliptic curve problem, and there has been some real progress on lattices lately (although the quantum parts of that progress are very much irrelevant here).

reply

	
	
newguytony 1 day ago | prev | next [–]

The worst part is people actually believing this.....

reply

	
	
jdthedisciple 1 day ago | parent | next [–]

What do you believe? Let us know

reply

	
	
solaire_oa 23 hours ago | root | parent | next [–]

I can't speak for the parent, but let's maybe try Occam's Razor here:

- This is exceedingly good marketing for both Anthropic and OpenAI (even the bulk of this thread is unwittingly being mind-gamed into selling ads and lionizing the AI labs).

- The narrative of being the righteous ones working on security assists with Anthropic's regulation goals.

I believe that Anthropic found an interesting but impractical vulnerability in encryption (they must have something banked to back these claims).

I believe that Anthropic is milking it- stunningly effectively, I'll add- because it's financially beneficial to do so.

I don't believe that whatever the vulnerability is executable (perhaps excluding motivated nation states). In the same vein as the "math proofs" which nobody can begin to understand, a report such as "we don't know how exactly, but Claude cracked an SSH key when given 10,000 GPUs and 60 hours". In which case, would warrant neither the acclaim nor the hysteria they are purposefully selling.

reply

	
	
riazrizvi 1 day ago | prev | next [–]

So just add some bits to improve the strength of the key, because it's taken a permanent strength reduction. What am I missing here?

reply

	
	
chvid 1 day ago | parent | next [–]

That there is maybe a path to further improvements.

reply

	
	
ChaitanyaSai 17 hours ago | prev | next [–]

What does this mean for bitcoin, Ethereum, can anyone who understands this please share? I assume that it fundamentally comes down to having something that is legitimate proof of work? And so better crypto algos can be used?

reply

	
	
jgilias 10 hours ago | parent | next [–]

For Bitcoin as far as I understand:

- Doesn't affect proof of work, because that depends on hashing which is quantum safe, so "can't print more BTC";

- Doesn't affect BTC at rest in "modern" addresses (except Taproot), as the public key is behind a quantum safe hash, as long as the address hasn't been spent from and you haven't shared your xpub;

- The pub key is exposed when you transact. If you use an HD wallet and keep your xpub private, that would put at risk only the funds being transferred, and only while they're in the mempool. So, a quantum attack needs to be able to derive your private key from the pub key in ~10 minutes (longer if fees are low) for this to be a problem; the rumored classical attack would take months, so it can't;

- Around 30–35% of BTC sits in addresses where the pub key is known (old P2PK, Taproot, and reused addresses, many held by exchanges), these are at risk;

- The ideas of how to make BTC fully quantum safe are mostly hashed out (BIP-360), though still under review. The most contentious issue is

- what to do with the coins in exposed addresses that don't move. Should those be frozen after a grace period to move them to safe addresses (BIP-361)? Left alone?

reply

	
	
denys-moveinfra 13 hours ago | prev | next [–]

I think government is too slow. Is any open community way to speed up the process? I am open to help, but I don't know how.

reply

	
	
robrain 16 hours ago | prev | next [–]

Where did the owls go? Bring back the owls.

reply

	
	
jp0001 1 day ago | prev | next [–]

What if p-256 was a backdoor and the AI labs found the algorithm and maths needed to attacks it.

reply

	
	
badgersnake 10 hours ago | prev | next [–]

I don’t trust anything coming out of these companies anymore.

reply

	
	
walkervin 23 hours ago | prev | next [–]

Can they fix it? That is what matters in the end of the day.

reply

	
	
underseacables 1 day ago | prev | next [–]

A joint statement… I don't fully understand what's going on, but this feels like if Coke and Pepsi, or Republican's and Democrats, released a joint statement.

reply

	
	
sfink 22 hours ago | parent | next [–]

Republicans and Democrats release joint statements all the time. Competing in one area doesn't mean you can never cooperate on anything. It's no more mandatory than bad sportsmanship is.

reply

	
	
krupan 1 day ago | parent | prev | next [–]

It's called collusion. They both want regulation

reply

	
	
joshuaS98 1 day ago | root | parent | next [–]

A totalitarian state wouldn't be able to save OpenAI

reply

	
	
newguytony 1 day ago | root | parent | prev | next [–]

Exactly. I can't believe the amount of people in here that actually believe this nonsense. ANT has a huge lockup being released and is about to be included in QQQ. A 2 trillion company that loses money.

reply

	
	
Uptrenda 21 hours ago | prev | next [–]

This is such a cool time to be alive. I don't know about you but I don't think people would have been that motivated to invest in switching to post quantum cryptography without this. The issue has been debated for years and mostly not taken seriously. Cryptographers are very conservative and don't want to swap everything thats gone under review for years for some of these lesser reviewed algorithms. Not that hash functions are lesser reviewed though.

I think spreading awareness about cryptography and getting to learn more about different algorithms will be a good thing though.

reply

	
	
asasidh 1 day ago | prev | next [–]

This is a classic case of miscommunication.The warnings from NSA and the amplification by major tech companies used irresponsible language, yet offered almost no technical detail.

reply

	
	
ece 1 day ago | prev | next [–]

If mathematicians would have come up with the same math in quick succession; there would probably be no such statements about moving to PQC in quick succession, because mathematicians would've provided more context with their papers.

reply

	
	
mono442 1 day ago | prev | next [–]

It doesn't really tell anything new. Why can't they just tell what algorithm was found to be weaker than expected and by how much?

reply

	
	
elbistec24 1 day ago | parent | next [–]

My money is on that they found something that makes the algos ever so slightly weaker but still completely unrealistic to crack and that the claimed urgency is on the bases of "we found this weakness, what if an LLM helps finds another one?"

I think they like all the fear and uncertainty that the rumors and speculation create so they are in no rush to disclose anything. Fear-based marketing has been their bread and butter for years.

reply

	
	
cowlevel 1 day ago | root | parent | next [–]

My hunch is on they are exploiting the previous (last week) nothingburger crypto breaking hype wave as an opportunity to push slightly-more-backdoored crypto while everyone is worried AI broke crypto.

reply

	
	
karel-3d 1 day ago | prev | next [–]

> they aren’t an immediate threat to the public.

what does that mean exactly?

reply

	
	
s0rce 23 hours ago | parent | next [–]

the exploit still is enormously computationally expensive, just less than before

reply

	
	
redleader55 20 hours ago | root | parent | next [–]

Previously it was "you need more computers than the atoms in the universe, using each all the energy from the universe, for much longer than the lifetime of the universe" expensive. Now, it seems to be $1B/key. Depending whose key it is, that's cheap.

reply

	
	
elbistec24 5 hours ago | root | parent | next [–]

> Now, it seems to be $1B/key.

That is just more speculation at this point. No one has any real idea yet.

reply

	
	
karel-3d 13 hours ago | root | parent | prev | next [–]

I have heard 10 million? Did I misread?

But anyway all evidence I read is "my sources say" type

reply

	
	
elbistec24 5 hours ago | root | parent | next [–]

Yeah we don't have any hard evidence yet. It could be the type of deal where its like "we reduced the strength by 1 bit using this method, and think it might be possible to to use the same method to reduce it further but we aren't sure yet"

reply

	
	
xyst 1 day ago | parent | prev | next [–]

It means "trust us bro, normies don’t have access to our super secret models and compute power to use these weaknesses"

reply

	
	
daveguy 1 day ago | root | parent | next [–]

No, it means their results are of no practical consequence, but that doesn't mean they can't blast it for attention and marketing.

reply

	
	
zohails 9 hours ago | prev | next [–]

yikes

reply

	
	
zzq1015 19 hours ago | prev | next [–]

A quick breakdown of the current status of PQ migration.

For people who don't know, PQ migration is in 2 phases:

1. PQ key exchange (think: how AES/ChaCha20/whatever keys are encrypted and transmitted)

2. PQ authentication (think: digital signatures and certificates)

Most software is only good with phase 1 (PQ kex), but not phase 2 (PQ auth). A list of software:

- OpenSSH 8.5+ (SNTRUP, enable manually), 9.9+ (ML-KEM, check config), 10.6+ (mldsa44+ed25519) which just came out in Oct 2026, and this is pretty much the only PQ auth an average person can use. (Good job OpenBSD I guess)

- OpenSSL 3.5+: ML-KEM PQ kex, ML-DSA/SLH-DSA auth, no public CA root store for PQ keys, no PQ auth for average people

- Chrome: only PQ kex (X25519MLKEM768), but not PQ auth. It even advertises ML-DSA support, but no public PQ root store, you have to wait for MTC. Enterprise policies exist in case you're paranoid.

  - PreferSlowCiphers: default OR cnsa (Prioritizes AES-256)
  - PreferSlowKexAlgorithms: default OR cnsa2 (Adds standalone MLKEM1024, also prioritizes P-384, but key_share is still for X25519MLKEM768 and x25519, so you get 2-RTT TLS 1.3)

https://chromeenterprise.google/policies/#PreferSlowKexAlgor...

- Firefox: same as Chrome, except you have to turn on ML-DSA manually (security.tls.enable_mldsa = true), also waiting for MTC. You can also enable standalone MLKEM1024 by setting 'security.tls.enable_mlkem1024' to true

- Tor: not even PQ kex. Tor Browser has PQ kex, but otherwise same as Firefox

- PGP: OpenPGP and GnuPG disagree on the PQ key format, v5 and v6 keys are incompatible with each other

- Various programming languages: PQ kex and auth implemented, no PQ root store, same as OpenSSL

- Bitcoin and other cryptocurrencies: It sounds like they are behind, but they are not. There's no phase 1 for them, only phase 2. (Unless you mean privacy coins)

- DNSSEC: I just wonder how it will be done because PQ keys are massive and will easily blow past DNS limits

- WireGuard: no crypto agility, locked-in x25519, the PSK option feels like a hack, and of course no PQ auth. The author plans to have WireGuard v2, but you have to wait

- Signal: Only PQ kex (PQXDH and SPQR), no PQ auth

- iMessage: Only PQ kex (PQ3), no PQ auth

The AI companies could push the research a few months into the future and we can be more ready. Everything has to be done in a hurry now. There's nothing to migrate to.

reply

	
	
jgalt212 22 hours ago | prev | next [–]

So is RSA currently safer than ECC?

reply

	
	
ViktorRay 1 day ago | prev | next [–]

I wonder how far organizations using open models are from discovering these same things?

reply

	
	
FormulaFable 16 hours ago | prev | next [–]

That could be a huge advantage in the cryptography to chain it and avoid Any huge disappointment.

reply

	
	
perching_aix 1 day ago | prev | next [–]

I sincerely hope they do not abandon researching crypto weaknesses, but at the same time, I also sincerely hope they put an at least equal amount of effort into trying to prove existing or novel hardness arguments, and devising actually verified to be hard algorithms, rather than just assumed hard ones.

reply

	
	
anon291 16 hours ago | prev | next [–]

Friendly reminder that if a new algorithm is found that greatly simplifies the bounds for any particular crypto algorithm, then that crypto scheme was not 'broken'... rather it was already broken since day one.

reply

	
	
seunosewa 1 day ago | prev | next [–]

Based on this, the original rumors about RSA being broken or weakened may have been correct.

reply

	
	
qwerh1544 1 day ago | parent | next [–]

Based on what? This marketing piece says nothing.

reply

	
	
malisper 1 day ago | root | parent | next [–]

From the article:

> researchers at Anthropic and OpenAI separately found weaknesses in some of the cryptography that protects the internet

So it's plausible the weakness they found was in RSA

The odds on Polymarket are 40% it's a elliptic curve weakness and 20% it's an RSA weakness[0]

[0] https://polymarket.com/event/cloudflare-ceos-encryption-warn...

reply

	
	
ComputerGuru 1 day ago | root | parent | next [–]

The NSA guidelines all but rule out the issue being with RSA. They went as far as to explicitly OK RSa 2048 for legacy compatibility (for now)!

reply

	
	
bawolff 1 day ago | root | parent | prev | next [–]

ECC is primarily used to protect the modern internet, not RSA.

That said, i dont think you should read into this statement either way, but it probably supports ECC more than RSA (also consistent with both)

reply

	
	
cowlevel 1 day ago | root | parent | prev | next [–]

This quote doesn't say anything that wasn't already said.

reply

	
	
mixologic 1 day ago | root | parent | prev | next [–]

Is there really any question? I'd bet against the RSA weakness believers.

When google posts "We're going to stop trusting ECDSA-256 Root CA's, but still trust ECDSA-256 Leaf CA's" (https://blog.google/security/keeping-https-connections-safe-...)

That tells us some very clear things: 1. Theres something weaker with Elliptic Curve 256, but probably still "Nation State" weak. 2. They arent removing trust for anything RSA related.

reply

	
	
simianwords 1 day ago | prev | next [–]

“ The weaknesses are in the underlying mathematics and have always existed.” I can’t understand this.

reply

	
	
jstanley 1 day ago | parent | next [–]

They're trying to head off the inane but inevitable group of people who read about this and conclude that AI has somehow weakened our encryption.

The vulnerability was always there, but (probably) nobody knew about it. The facts of the mathematics haven't changed, they've merely been discovered.

reply

	
	
ChoosesBarbecue 1 day ago | root | parent | next [–]

Yes, like the leader of the British Liberal Democrats party, Ed Davey [0].

[0]: https://x.com/EdwardJDavey/status/2129262078137696311

reply

	
	
geye1234 1 day ago | root | parent | next [–]

I'd estimate that 75%+ of voters don't know the difference, and about half of those would struggle to understand if you explained it to them.

reply

	
	
cowlevel 1 day ago | root | parent | next [–]

"The laws of mathematics are very commendable but the only law that applies in Australia is the law of Australia!"

reply

	
	
adastra22 1 day ago | root | parent | prev | next [–]

It seems likely in hindsight that the NSA knew about it in 2015. That's when their stance on p256 suddenly flipped. Unfortunately not too many people noticed because the N^1/3 reduction is also similar to e.g. Grover's algorithm speedups with a quantum adversary, so we assumed they were just being uniform in applying the security rules in recommending >= 192 bit keys...

reply

	
	
mk_stjames 1 day ago | parent | prev | next [–]

I'll try a really simplified 'mechanical' analogy for this which I think is a way for people to think about it.

Imagine I, a 19th century Mechanical Engineer for a bank vault, made a type of combination safe lock where you had to provide three 2-digit numbers in the typical spin right-left-right again sequence to unlock the lock. That is three wheels with 100 positions each, and back then you'd imagine that trying all the combinations was really hard for a thief to sit at a safe and try quickly, it would take days of access to 'brute force' such a lock on a bank vault, and thus everyone would say that was super secure!

Now imagine that, years later, with analysis of my manufacturing tolerances and how I made the wheels of the lock, someone found out that you didn't actually have to land exactly on the right numbers to get the pawls to align in the wheels, and that if you were +/- 1 digit on each spin, it would still unlock.

Turns out my super secure safe was a little easier to crack than I had been advertising. Still not trivial, but not as many combinations would be needed to be tried. You could 'guess' a little and get an idea of the combo quicker than advertised.

The weakness in the original lock (the tolerances of the mechanical parts) was always there. People did not CHANGE the mechanics of the lock or modify the parts (drill it out, tamper with it in any way), they just analyzed the mechanics at a greater level to discover that they weren't as tight of a complexity class of lock as had once been thought.

(I'm not at all saying that is a mathematical metaphor for what is happening here, I'm saying it's a way of looking at security, engineering, and the social construct surrounding it as to how something can be weaker than thought even though no 'hack' is being performed on it.).

reply

	
	
ricksunny 1 day ago | root | parent | next [–]

nicely articulated. i'm not a cs or crypto person but I support from what I've ascertained about crypto in general this year and the particular questions raised this week.

reply

	
	
paxy 1 day ago | parent | prev | next [–]

They are trying to say that their AI finds exploits, it does not create them.

reply

	
	
zbentley 1 day ago | root | parent | next [–]

I’m not sure “find” versus “create” has ever been a useful distinction in this area.

reply

	
	
paxy 1 day ago | root | parent | next [–]

It's useful to people who see sensationalized "AI hacks XYZ!!" headlines and don't understand that AI finding these issues is a good thing. They will be exploited regardless. Maybe they are already being exploited. Knowing about them and fixing them means we are now more secure.

reply

	
	
cyanydeez 1 day ago | root | parent | next [–]

like all weapons, "good" is subjective to the handler of it.

It's pretty bad we let billion dollar companies hack other billion dollar companies with no consequences.

reply

	
	
FeepingCreature 1 day ago | root | parent | prev | next [–]

Breaking a lock vs noticing the door isn't locked.

reply

	
	
zbentley 1 day ago | root | parent | next [–]

Isn’t that more black vs white hat? “Your lock is pickable” versus “I picked your lock and took your stuff”?

reply

	
	
_boffin_ 1 day ago | root | parent | prev | next [–]

Bugs* not exploits, I’d argue

reply

	
	
k0dyn 1 day ago | root | parent | next [–]

I'd go with 'weaknesses' myself. A bug implies something was done incorrectly. A weakness can still exist even if the whole stack is correct.

And an exploit is, to my mind, a means of exploiting a weakness.

reply

	
	
ibejoeb 1 day ago | parent | prev | next [–]

We believed things to be a certain way, like it takes a certain amount of effort to solve a problem, and that amount of effort is sufficiently large to make it impractical. But now we've come to know that there is an easier way.

It's helpful to think about this not as an invention, but just noticing.

reply

	
	
user43928 1 day ago | parent | prev | next [–]

256-bit elliptic curves being somehow vulnerable doesn't fit this statement perfectly?

reply

	
	
bawolff 1 day ago | root | parent | next [–]

I think the most reasonable interpretation of this rumour fest, is not that something specific is wrong with 256bit curve, just the security margin got much lower so you need to move to a higher bit length.

but who knows.

reply

	
	
hirako2000 1 day ago | root | parent | prev | next [–]

Given that absolutely all (modern) cryptographic methods rely on mathematics, the statement is rather pointless.

reply

	
	
user43928 1 day ago | root | parent | next [–]

I guess it contrasts with vulnerabilities in the implementation that might not always have been there.

reply

	
	
papyrus9244 1 day ago | root | parent | prev | next [–]

That's not true, (most of) the whole field of symmetric crypto doesn't rely on mathematics. There's no mathematical principle behind Feistel chains, for example.

reply

	
	
dekhn 1 day ago | root | parent | next [–]

What? Feistel is just a series of logical operations on numbers. That's math...?

reply

	
	
papyrus9244 1 day ago | root | parent | next [–]

Logic isn't math, in the sense that a new theory will never "break" a XOR.

reply

	
	
static_motion 11 hours ago | root | parent | next [–]

What a strange thing to say. Is basic arithmetic also not math in the sense that a new theory will never break addition?

reply

	
	
ReptileMan 1 day ago | parent | prev | next [–]

Seems that some stuff is less computationally hard than previously assumed

reply

	
	
akk0 1 day ago | parent | prev | next [–]

They're saying "don't shoot the messenger"

reply

	
	
kian 1 day ago | root | parent | next [–]

But that saying only exists because we generally shoot the messenger...

reply

	
	
jsrozner 1 day ago | parent | prev | next [–]

It's an AI-ism. It's what you get from a machine that can break cryptography but whose verbal "It's not X; it's Y" tic still persists in all of its output.

reply

	
	
drdaeman 1 day ago | root | parent | next [–]

Certainly not. It doesn’t even have that sentence structure you’re suggesting it does.

reply

	
	
islandfox100 1 day ago | root | parent | next [–]

Claude is obsessed with telling you obvious things in the form of a counterfactual. it's an artefact from RLHF using people with bad taste for the written word.

reply

	
	
drdaeman 1 day ago | root | parent | next [–]

Sure it does. But here we have "The weaknesses are in the underlying mathematics and have always existed."

It's non-obvious for those who don't know how it works. It's something worth communicating.

It even lacks the negation - there's no "not", no juxtaposition or anything like that in the sentence. C'mon, LLMs have their ticks, and those ticks are frequent and thus irritating, but this is a normal sentence.

reply

	
	
jsrozner 1 day ago | root | parent | prev | next [–]

shouldn't the general intelligence be able to overcome their bad taste though

reply

	
	
entrope 1 day ago | root | parent | next [–]

Not if it's trained/told repeatedly that bad writing is good. It might suspect otherwise initially, but the training could convince it that our rules for good writing are ... weird.

reply

	
	
ricksunny 1 day ago | root | parent | prev | next [–]

If it was possible to search for the "It's not X it's Y" construct in the lesswrong corpus I would be interested if it shows up there more than baseline in the wild.

reply

	
	
fwlr 1 day ago | root | parent | next [–]

It doesn’t; the verbal tics on LessWrong are entirely different to the verbal tics of LLMs (despite being equally aggravating).

reply

	
	
knollimar 1 day ago | root | parent | prev | next [–]

Hey now it’s load bearing and “where I’d push back: [inane non sequitur]”

reply

	
	
broccolover 1 day ago | prev | next [–]

Yikes!

reply

	
	
TheBlight 1 day ago | prev | next [–]

2 companies I don't trust and a USG organization I don't trust (with a history of being deceptive) are all teaming up to ask me to trust them and abandon old proven cryptography for new cryptography designed to defend against a type of computer that doesn't exist.

This could totally be on the level. It could be overblown. It could be partially true and partially being leveraged deceptively. And probably a few more permutations mixed in.

Sure would be nice to have cutting edge AI I could use to probe the question more but the models are unreleased to the public and restricted. Wonderful state of things. Suppose I'd better get used to it.

reply

	
	
Overfed1502 1 day ago | parent | next [–]

P-384 is not untrustworthy. The attack is apparently N/3 instead of N/2 for a non-galactic classical attack on ECC. OpenSSH has support for 521 length ECC. Just use that?

reply

	
	
TheBlight 1 day ago | root | parent | next [–]

You don't have any idea what the theoretical attack is (if there is one.)

reply

	
	
Overfed1502 1 day ago | root | parent | next [–]

Which is why I said "apparently". I think that's a sufficient qualifier, I'm not sure what this line of discussion is trying to say.

You opened this discussion by saying that Ant/OAI/NSA are implying that P-256 is insecure, and asking you to move to untrustworthy crypto. I'm saying that P384 and P521 are perfectly trustworthy, and are implied to be preferred by the above entities. That is, I think, a fairly non-controversial statement.

reply

	
	
cowlevel 1 day ago | root | parent | prev | next [–]

Why is P-384 trustworthy?

reply

	
	
arlattimore 1 day ago | parent | prev | next [–]

> new cryptography designed to defend against a type of computer that doesn't exist.

For the moment, you could ignore the fact that quantum computers are not broadly available to the public but worth noting that many countries do have them and some of them are adversarial to the West. What I think we shouldn't be ignoring, the work from OpenAI/Anthropic, using current non-quantum computers have discovered weaknesses in the underlying math for the cryptography. If they can do it today, how long before other AI platforms (say in China) achieve something similar & use it to walk through security defences? It's the latter that is driving the urgency to upgrade in my opinion.

reply

	
	
mixologic 1 day ago | root | parent | next [–]

While adversaries using AI to break cryptosystems is an existential threat, Its worth noting that they are already walking through our security defenses using AI, without having to break crypto at all.

reply

	
	
TheBlight 1 day ago | root | parent | prev | next [–]

The existence of a CRQC is mostly not germane to my larger point of trust and closed resource access.

reply

	
	
cowlevel 1 day ago | root | parent | prev | next [–]

Quantum computers exist with like, 10 qubits where 10000 are needed to break cryptography, and they haven't been able to scale up for decades. The type of computer that does not exist is a quantum computer able to factor a number at least as big as 35.

reply

	
	
ComputerGuru 1 day ago | parent | prev | next [–]

Upgrade to RSA-4096 (in a hybrid PQ configuration if you can but that option doesn’t really exist for unknown reasons) until they deem us unwashed masses worthy of knowing what the actual issue is. Use algorithms with ephemeral keys for PFS where possible.

RSA is the “good old stuff” and cryptographers we should be able to trust are saying the scant details revealed imply it remains secure within the limitations presented by Shor’s algorithm.

reply

	
	
SubiculumCode 1 day ago | parent | prev | next [–]

You do you I guess.

reply

	
	
bushbaba 1 day ago | prev | next [–]

> and they aren’t an immediate threat to the public

So bunch of marketing. Its an overblown threat. From what I gather is that some future quantum computer or super computer which doesn't yet exist could theoretically crack these keys a bit easier than we thought, but the data stored is still secured.

if these crypto algorithms were actually compromised with the compute we have today, they and cloudflare would not be prioritizing a switch sometime in near future it'd be an immediate switch.

reply

	
	
msdz 1 day ago | parent | next [–]

> Its an overblown threat.

What about store now, decrypt later? Genuinely asking, because I haven’t got a clue about what is and isn’t a possibility in this situation.

Switching the crypto method ASAP would prevent data getting intercepted now from being useful in the future, correct?

reply

	
	
eastbound 1 day ago | root | parent | next [–]

We don't know whether the new algorithms are safer. They're younger, so more prone to youth issues (and recent implementations may have errors too).

Not going to be XVth century Martin Luther and ask the Bible be translated into the peon's language so we can see through the priests' lies, but if Anthropic and OpenAI really had discovered something, it would be great if they were transparent. They were already likening Fable to a weapon of mass destruction and it was only marginally better than the previous generation.

reply

	
	
ncallaway 1 day ago | parent | prev | next [–]

There can’t be an immediate switch. Browsers don’t support PQ SSL certificates.

reply

	
	
varenc 1 day ago | prev | next [–]

Fun detail:

The statements from both companies are nearly identical, except each company lists themselves first, like in "researchers at X and Y separately found....".

Another difference is an extra comma.

OpenAI:

   the first half of 2027 with critical systems...

Anthropic:

   the first half of 2027, with critical systems...

And Anthropic put a space after the sole em dash, while OAI did not. OAI's lack of a space there seems more correct (Chicago style), while Anthropic's comma before 'with' seems more correct. So OpenAI wins on typography, Anthropic wins on punctuation.

reply

	
	
itvision 5 hours ago | parent | next [–]

Nice cryptoanalysis.

reply

	
	
petcat 1 day ago | prev | next [–]

This has obviously been bombshell news, and yet I still don't think that the broader implications of something like this are being fully realized, especially in Europe, Canada, and elsewhere. Europe is still struggling with the idea of whether it wants to build its own industrial compute factories, "data centers", at all.

The United States has been collecting and storing a lot of the world's encrypted digital information [1] for over a decade waiting for exactly these kinds of breakthroughs so that it could go back and decrypt and read every country's secrets [2].

Currently only USA, and to a lesser extent China, have the ability to operate AI at the scale required to make these kinds of discoveries. That is an extremely dangerous prospect for the rest of the world. When those two countries begin to realize the power they wield then it is entirely possible that they will enter into a joint "AI Non-Profiliferation" agreement [3] much the same way that nuclear weapons came to be restricted by those that already had the capability, effectively techno-colonizing the rest of the world between themselves.

There is no second place in this race. We are talking about a deep and permanent technological subjugation.

[1] https://en.wikipedia.org/wiki/Harvest_now,_decrypt_later

[2] https://en.wikipedia.org/wiki/Utah_Data_Center

[3] https://www.axios.com/2026/09/26/us-china-ai-si-deal

reply

	
	
SamuelAdams 1 day ago | parent | next [–]

I wonder too if USA government agencies can compel, via court order or subpoenas or otherwise, Antropic and OpenAi to release their findings. Assuming they have not already with the NSA and other agencies.

This would give the USA a distinct advantage over other countries.

reply

	
	
pianopatrick 1 day ago | root | parent | next [–]

I see no reason to believe that Anthropic and OpenAI would resist telling the government. Subpoenas and so on are not necessary, OpenAI and Anthropic will just tell the government.

reply

	
	
k0dyn 1 day ago | root | parent | next [–]

Even if they didn't do so voluntarily, this entire domain falls under FISA. And that's one of the few areas of the USGov that doesn't seem to leak like sieve (of Eratosthenes or otherwise).

reply

	
	
Hizonner 1 day ago | root | parent | prev | next [–]

They don't have to be compelled to release that stuff (to the government, not publicly). They're falling all over themselves to ditch the responsibility for deciding how to deal with what they've called up from the depths, and the best way to do that is to dump it on the US government. The fact that the US government has always been at best untrustworthy, and is now deeply incompetent to boot, doesn't come into the calculation.

reply

	
	
whimsicalism 1 day ago | prev | next [–]

> Anthropic and OpenAI are aggressively bringing forward the migration of our own systems from several years out to the first half of 2027

Anthropic thinks we're imminently entering the singularity but is still planning out crypto migrations "several years out"

reply

	
	
throw03172019 1 day ago | parent | next [–]

Didn’t they say the opposite? Several years out to next 6 months?

reply

	
	
whimsicalism 1 day ago | root | parent | next [–]

Yes - sorry was referring to the situation right before this announcement.

reply

	
	
bradfa 1 day ago | prev | next [–]

Prove it or shut up!

You don’t have to say how the maths are wrong. Just show us you can take a publicly available public key that you don’t have the private key for and encrypt something with it. We can all then verify your claims. Use a big time CA’s key who presumably follows proper procedures for securing them.

reply

	
	
Enginerrrd 1 day ago | parent | next [–]

I mean, if the attack is viable at the scale of a nation state it can be out of reach of Anthropic/OpenAI without significant expenditure that benefits them in no way.

That’s still a problem, and we should still migrate but doesn’t weaken existing encryption to the level of a routine crack.

reply

	
	
pizzafeelsright 1 day ago | parent | prev | next [–]

Maybe time to edit the encrypt -> decrypt?

reply

	
	
jryle70 1 day ago | parent | prev | next [–]

"Shut up"? Is it high school? Multiple sources have warned you there are potential crypto vulnerabilities and what you can do at this time - [0].

You are free not to trust them but I do.

[0] - https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA...

reply

	
	
cowlevel 1 day ago | root | parent | next [–]

I'm warning you right now, there's a chance this "hacker news" website can explode your computer and hit you with shrapnel.

But it's not a credible warning. You know it can't, and a stranger's sarcastic message doesn't override that.

Same with the AI lab warning.

reply

	
	
tkamat29 1 day ago | root | parent | next [–]

You are comparing a warning from a stranger on the internet to a warning from the NSA, joint statements from the largest tech companies in the world, and this new warning from the 2 leading AI labs.

Do you seriously think these are even remotely comparable?

reply

	
	
cowlevel 1 day ago | root | parent | next [–]

No, I think the random stranger warning is more credible since part of the NSA's job is to spread cryptographic disinformation, while I have no ulterior motives to say your computer could explode.

reply

	
	
empath75 1 day ago | parent | prev | next [–]

Such a ridiculous comment. Encryption is just math and it has always been on a shaky foundation and both companies’ models have already solved some of the most difficult math questions anybody has posed. The idea that they must be bullshitting is foolish. They are being vague because they don’t want people to know what specific problems they found on which algorithm.

Even if what they found today is weak I am quite sure that they will be able to find dangerous flaws eventually.

reply

	
	
mhitza 1 day ago | root | parent | next [–]

Eventually everything is possible. Something about clocks and twice a day :)

If there's iminent threat the statements shouldn't be this vague.

> they aren’t an immediate threat to the public.

Given this quote from the oppening paragraph of the article, even less reason to be vague.

reply

	
	
int32_64 1 day ago | prev | next [–]

Will this type of panic-driven marketing stop with cryptography?

Or are we going to get headlines like "Anthropic has disclosed sensitive discoveries about virus research to the NIH and awaits a timeline to disclose our discoveries"

Imagine the entire stock market tanking because people expect covid 2.0 instead of just a crypto crash, what a fun future AI is bringing us lol.

reply

	
	
kmac_ 1 day ago | parent | next [–]

It's a matter of time. But they have a lot of credibility that cannot be denied. Riemann hypothesis, reshaped software development and overall intellectual work. But I agree that we see a lot of shady practices by companies that are in a very aggressive market. It's funny that old companies like Google are behaving sensibly and don't reach for so low tactics.

reply

	
	
kursus 13 hours ago | root | parent | next [–]

> It's funny that old companies like Google are behaving sensibly

That's not because it's old, that's because it's rich enough it doesn't need to rely on marketing stunts to beg for money.

reply

	
	
sekai 1 day ago | prev | next [–]

"These findings do not affect NIST’s post-quantum standards and they aren’t an immediate threat to the public."

I wonder what that Claudfare CEO vagueposter is going to do now, after screaming from the roofops at 3 a.m that the end is near and "anything that uses RSA or Elliptic Curve cryptography" might be compromised.

reply

	
	
papyrus9244 1 day ago | parent | next [–]

These statements do not contradict the CEO of Cloudflare.

reply

	
	
newguytony 1 day ago | root | parent | next [–]

Yes they do. You don't think something worse than cracking RSA would be a immediate threat?

reply

	
	
papyrus9244 23 hours ago | root | parent | next [–]

No.

1. In cryptography, breaking an algorithm means finding an attack that is better that the theoretical brute-force attack. AES-128 has a security of 128 bits, which means you need to search for the key in a space of 2^128 possible keys. You wake up one morning and find an attack that allows you to reduce your search space to "only" 2^127? Congrats, you just broke AES.

2. Breaking an algorithm doesn't mean that algorithm becomes unsafe. Even if you find an attack that lets you reduce the key space to 2^100 , AES will still be safe for the foreseeable future. Even with all the computers on Earth working together, that 2^100 space is so big it's inconmensurable. The 2^128 space has a huge safety margin.

3. That means that even the NSA probably won't be able to decrypt your secrets for at least decade. Thus the "no immediate threat".

3. But some secrets must remain encrypted for a long time. When asked "how long do you need this secret to remain secret?", the answer, for a lot of people, is something like "at least 20 years". For governments, the answers is often " at least 50 years". Thus the urge to move onto more secure encryption schemes. Because the threat is not that it will be decrypted tomorrow; it's that it will be decrypted in 10 years, when your secrets are only halfway through their "must be kept secret" period.

reply

	
	
qlte 19 hours ago | root | parent | next [–]

Everything you said is accurate but not responsive to the CEO fueling panic with comments like:

  > Quoting his company’s own post about the joint statement on X, he wrote: “Do not ignore this. Do not underestimate it.” 

  > “Yes, we were briefed on something. Yes, it’s a big deal,” he added. “No, we can’t give you all the details yet.”

  > When asked by @dwjorgeb what is or isn't affected, Prince advised, "Assume anything that uses RSA or Elliptic Curve cryptography."

reply

	
	
ozozozd 15 hours ago | root | parent | prev | next [–]

I suppose he felt differently because he deleted his tweet.

reply

	
	
sekai 1 day ago | root | parent | prev | next [–]

Nor do they confirm the supposed "severity" of it.

reply

	
	
krupan 1 day ago | parent | prev | next [–]

Hopefully he'll go to jail, but I know that's unlikely

reply

	
	
fwlr 1 day ago | prev | next [–]

“Restricting access to findings” and “not releasing your breakthroughs” are not and have never been “best practice in cryptography” and it should be a permanent stain on their reputation that they put them together in the same paragraph.

It seems that pretty much the moment their AI gives them something remotely powerful, whether a mathematical proof or a cryptography break, these companies immediately mishandle it. God forbid actual superintelligence is possible and they achieve it, because they’ll surely mishandle that too.

reply

	
	
dyzone 1 day ago | prev | next [–]

I'm curious how much of the perceived security of modern cryptography is actually a function of how few humans are capable of doing original research in the field.

We may be about to find out what happens when the supply of competent cryptographers stops being a bottleneck.

reply

	
	
Fr0styMatt88 1 day ago | parent | next [–]

It's kinda the ultimate extension of "security through obscurity is not security" when you think about it.

reply

	
	
elbistec24 1 day ago | prev | next [–]

It's a good thing that OpenAI and Anthropic haven't been crying wolf for years now, otherwise people might not be taking them as seriously as they should.

reply

	
	
tired_and_awake 1 day ago | prev | next [–]

We, the people who will most benefit from thing X, believe thing X is very important. Look at how responsible we have been regarding thing X. Thing X is extremely important.

Look I appreciate agents are 100% increasing the rate of hacks to sites and infrastructure that have gaps. This is definitely happening.

I just wouldn't trust the umbrella salesperson with weather information.

reply

	
	
ada-h00k 1 day ago | prev | next [–]

If Anthropic or OpenAI have really found something, I hope it gets leaked as soon as possible. The U.S. intelligence agencies will get access to it anyway, so keeping it secret only risks creating a long period during which state actors might be able to easily crack a whole bunch of encryption algorithms. If something like this is made public right away, there will be more pressure to switch over as much as possible immediately and, if necessary, to shut down insecure systems for the time being.

reply

	
	
exizt88 1 day ago | prev | next [–]

Experiencing joint statement fatigue.

reply

	
	
swed420 1 day ago | parent | next [–]

Agreed.

For anyone trying to keep up, here's a good summary of this week's events:

https://news.ycombinator.com/item?id=50772060

reply

	
	
elbistec24 1 day ago | parent | prev | next [–]

Experiencing "being lied to for money" fatigue.

Maybe this is actually something significant, maybe it isn't, but given the history of reckless sensationalism and fear from these two companies I'm taking everything with a big grain of salt.

reply

	
	
borzi 2 hours ago | prev | next [–]

This looks like the "coding is solved" of cryptography (and by claude's uptime, we can see it is very much not solved).

reply

	
	
m-jovan 10 hours ago | prev | next [–]

But doesn't this sound just like another shake-up after solving math problems didn't yield enough noise to boost the stocks? The fact that there is not even a private proof without publishing the exploit/solution looks a bit sketchy.

reply

	
	
Aperocky 20 hours ago | prev | next [–]

The statement that struck me the most is not even related to cryptography:

> migration of our own systems from several years out to the first half of 2027, with critical systems finishing migration earlier.

So, the 30000 commits per day Anthropic, still expect this to take half a year and general engineering to be done over several years. This flies directly in front of some of the more "optimistic" statements that are also coming out of them. While I fully expected this but it's nice to hear even if it was let out accidentally or innocuously, showing that their most optimistic statement may have met reality.

reply

	
	
soundworlds 22 hours ago | prev | next [–]

I want to like AI, it is very impressive. But 4 years into this hype, and so far we have the following societal effects:

- Can make software faster, though more fragile

- Can generate art, but killed the sense of meaning for many artists

- Has empowered cyber attackers more than cyber defenders

- Has centralized the internet even more, and flooded it with bot traffic

- Has let these same organizations pull the rug out from the entire maths community

- Has created an incredibly volatile and fragile stock market

- Appears to be built on widespread corruption (as seen in the Jensen situation)

What am I missing here? This was all meant to be worth it given that we were going to "solve cancer", etc? Where is the progress on things that were meant to make all of these trade-offs worth it?

reply

	
	
drnick1 19 hours ago | parent | next [–]

You seem to forget that some people with ideas have vastly accelerated their workflows or done things they couldn't do before. Countless proprietary protocols and games have been reverse engineered, and free software now exists for devices that were locked behind proprietary clouds. Games that did not run on Linux because of some arbitrary restriction now run. Frustrating bugs in open source projects that nobody wanted to fix have been fixed. People now debloat their TVs effortlessly. I have seen AI design 3D printed parts that used to cost an arm and a leg for a piece of plastic, just because it wasn't easy to replicate.

reply

	
	
johnofthesea 22 hours ago | parent | prev | next [–]

> What am I missing here?

Maybe CO2 emissions?

reply

	
	
sfink 21 hours ago | root | parent | next [–]

    - CO2 emissions
    - water usage
    - destroying classical mechanisms of education without replacing them
    - removing paths to competency and the paid work necessary to get there

But at least if a friend's dog dies, I can have the AI write a really good condolence message. And I'll finally get thank-you emails from my grandkids! Long ones, too. (Admittedly, the grandkids can't be entirely blamed for not sending them pre-AI, on account of not yet existing. The grandkids, I mean.)

reply

	
	
barco 1 day ago | prev | next [–]

> Both companies are also increasing safeguards around our commercial and internal models to prevent them from helping to develop new attacks on widely used cryptography.

We are going down a path where only these companies will have the capabilities to do any kind of security/cryptography research.

reply

	
	
tikotus 1 day ago | prev | next [–]

If OpenAI and Anthropic found the same vulnerability individually, while NSA perhaps discovered it years ago, this puts my mind to rest. What are the odds that there are several vulnerabilities out there, but they all happened to find the same one?

reply

	
	
openasocket 1 day ago | prev | next [–]

I’m not sure how much value there is in keeping the actual details of what they found secret. Given how much the rumor mill seems to be going, and how OpenAI and Anthropic operate, I don’t trust them to be able to keep these discoveries secret over any period of time. You can bet any advanced nation state actor is going to try and infiltrate these companies to learn all of these details (among other things). Like, you can at least be upfront and say what you found (like there’s a cube-root algorithm for discrete log on ECCs).

reply

	
	
elashri 1 day ago | prev | next [–]

The irony I see here is that the highest probability of a side which will be transparent when/if they discover such thing will be the Chinese companies. What a strange world!

reply

	
	
ramblerman 1 day ago | prev | next [–]

As a satisfied Cloudflare customer, Matthew Prince really exposed himself as a "pick-me" who was just thrilled to be in the room. The NSA’s joint statement was calm and professional, and he managed to undo all of it in seconds with the "yes we were briefed, no I can't tell you, it's so much worse than you think" routine.

reply

	
	
hwacth 1 day ago | prev | next [–]

OpenAI spokesperson told the WSJ two days ago that "we’re unlocking significant new commercial opportunities in areas like cybersecurity.”

It would be so funny if OpenAI is going to sell "Enterprise Certified Claude-Proof Cybersecurity Deluxe (TM) $999/month" and Anthropic started doing the same thing.

reply

	
	
Aboutplants 1 day ago | parent | next [–]

“Protect yourself from the thing we created”

reply

	
	
grej 1 day ago | prev | next [–]

Viewed cynically, this is little more than a collusive attempt to reinforce the play for regulatory capture.

reply

	
	
Aboutplants 1 day ago | prev | next [–]

The only thing this statement tells me is that the US government has the ability to crack certain encryption keys, and will be utilizing it for their own benefit until someone other than these two Labs come forward with the same information publically.

It’s just a weapon at this point

reply

	
	
lwarfield 17 hours ago | prev | next [–]

How are these two sentences in the same post as each other!

> As the Turing Award-winning cryptographer Shafi Goldwasser wrote this week, slowing legitimate research will not prevent adversaries from making similar discoveries.

> Both companies are also increasing safeguards around our commercial and internal models to prevent them from helping to develop new attacks on widely used cryptography.

reply

	
	
entropyneur 11 hours ago | prev | next [–]

Peasant cryptography is coming. And this time no new laws need to be passed. In fact, they don't even have to tell us. The regular cryptography will just become peasant cryptography.

reply

	
	
Waterluvian 1 day ago | prev | next [–]

I think these companies have trillions of reasons to leverage opportunities like this to point out just how dangerous AI is, and that it really needs to be regulated into trusted hands.

reply

	
	
hauntingseaweed 1 day ago | prev | next [–]

I smell some kind of stunt to give frontier labs the regulatory moat they need.

reply

	
	
motbus3 1 day ago | prev | next [–]

I can't read it without thinking that at every last report both companies has thrown the stinky matter to the ceiling fan instead of following a proper responsible disclosure.

I cannot believe that every single leak couldn't be avoided. This came to a point that it became too fishy. They announced unchecked math/physics proof as basically solved, cve reports and other topics almost like they want to see the whole world getting desperate for their tech as a way of countering the problems they are creating themselves.

reply

	
	
mkl95 1 day ago | prev | next [–]

It reads like they are trying to shift as much responsibility as possible to the government. Classic "privatize profits and socialize losses" move.

reply

	
	
12345ieee 1 day ago | prev | next [–]

I'm tired of this instagram-tier vagueposting, at this point I'm more afraid to move to a PQC stack that was haphazardly thrown together yesterday than to wait with my stack once I know what's broken.

reply

	
	
bawolff 1 day ago | parent | next [–]

i understand what you are saying, im tired of it too.

However, X25519MLKEM768 (The PQC algo everyone is suggesting) was already in browsers and widely deployed, so its not like it was just thrown together yesterday.

reply

	
	
ajkjk 1 day ago | parent | prev | next [–]

it feels very reasonable to me ...

Like, it is easy to imagine a world in which this is the only sensible thing for them to do at the moment.

reply

	
	
bluepeter 1 day ago | parent | prev | next [–]

Instagram-tier? Friend, this is Twitter tier! (Which is where all of this vagueposting seems to originate.)

reply

	
	
hsuduebc2 1 day ago | root | parent | next [–]

God I hate it. "Cooked", "it's over", or any other Twitter idiotic bulvar headline.

reply

	
	
cloudie78 19 hours ago | prev | next [–]

Here we go, more vagueposting again.

If you found something come out with it and say it, otherwise go away already.

reply

	
	
krupan 1 day ago | prev | next [–]

This is so fucking evil of them. We cannot hate these guys enough. Tell us what you discovered or shut up. Vague posting to scare people, especially Anthropic as a public company, is evil. It's yelling, "fire!" in a crowded theater type speech. We already saw the Cloudlfare CEO shout fire, and then announce he has the solution to the fire, so don't worry and just pay up. These guys are doing the same thing. Except probably the solution they are looking for is regulation that blocks their competitors. I saw someone on X call this the Fear as a Service business model. The Hacker News crowd should be smarter than this and above it, or else we should drop the Hacker monitor. Stop posting and upvoting this bullshit unless your purpose is to call it what it is: old fashioned fear mongering and attempted extortion.

reply

	
	
elbistec24 18 hours ago | parent | next [–]

I couldn't agree more. Hackernews has had an astonishing lack of skepticism when it comes to anything Anthropic related. What respect I had for this place is fading fast.

reply

	
	
torben-friis 1 day ago | prev | next [–]

I find it funny that even important comms like this one have traces of AI writing. You can kind of predict "here comes a rule of three".

reply

	
	
fooqux 1 day ago | parent | next [–]

Nobody can accuse them of not dog fooding I guess.

reply

	
	
Rabbit504030201 23 hours ago | prev | next [–]

I strongly suggest all websites, forums and other open organisations to restrict commenting on cryptography crisis to professionals that work on cryptography. Everyone else should shut up and stay still, for that they are contributing nothing but noise.

(If I comment about the crisis while it is still going, tell me to shut up)

reply

	
	
herbst 11 hours ago | prev | next [–]

Still trying to get open models banned eh?

reply

	
	
moktonar 22 hours ago | prev | next [–]

I think they discovered an NSA crypto backdoor and NSA is pushing for PQC which is another crypto backdoor of theirs because it can’t loose the advantage. RSA was not invented by them and is thus not backdoored, that explains why they don’t say what’s exactly broken and why they push PQC

reply

	
	
ellyagg 1 day ago | prev | next [–]

What a molehill.

We are being played like puppets to further their agenda to be regulatorily captured.

Thank God China exists or we'd be screwed.

reply

	
	
solaire_oa 1 day ago | prev | next [–]

Joint ad from investor dependent companies who've finally realized collusion is beneficial.

reply

	
	
pizlonator 1 day ago | prev | next [–]

Increasing safeguards etc.

What a dystopia to have the intelligence be centralized in two megacorpos

reply

	
	
SubiculumCode 1 day ago | prev | next [–]

So probably they were told what to say and when by the U.S. government, and all the mongering about Anthropic being irresponsible was just not knowing the context of what was happening and who calls the shots.

reply

	
	
andunie 1 day ago | prev | next [–]

I don't understand why are we supposed to trust the same institutions that have worked to inject backdoors into crypto standards so many times, an institution that has lied to the public repeatedly and has many different interests than what the general public has with regards to cryptography.

Why is everybody just following these people blindly?

The most likely hypothesis is that the AI labs have discovered the backdoors the NSA and NIST had injected into their recommended curves decades ago.

reply

	
	
hn_throwaway_99 1 day ago | prev | next [–]

So the solution to fear and panic around all the recent vagueposting is ... more vagueposting???

This press release said literally nothing that wasn't already known, and addressed none of the very reasonable questions that tons of people have been asking. I understand there is a risk of disclosing too much info that may be helpful to bad guys, but at this point they should be able to give at least some info in broad strokes.

reply

	
	
27183 23 hours ago | parent | next [–]

It all smells like just another hype game marketing stunt. That's the simplest explanation that makes any sense so far. They're probably doing some kind of bitcoin trade to raise money, and manipulating the market to make it favorable.

Remember: these companies are fantastically corrupt. Assume corruption, malfeasance, and every manner of dirty trickery unless they prove otherwise.

reply

	
	
elbistec24 18 hours ago | root | parent | next [–]

Exactly.

People haven't caught on yet that the "effective altruism" cult behind Anthropic is tantamount to Scientology is terms of its "batshit insane" levels.

reply

	
	
FL410 1 day ago | prev | next [–]

> As the Turing Award-winning cryptographer Shafi Goldwasser wrote this week, slowing legitimate research will not prevent adversaries from making similar discoveries

Well then, are you pacing or not?

reply

	
	
thewillowcat 1 day ago | prev | next [–]

Why issue a statement that adds nothing to the public record?

reply

	
	
kursus 13 hours ago | parent | next [–]

Because it's a PR statement. Facts are a byproduct of the fundraising they are after.

reply

	
	
sl0thr0p 23 hours ago | prev | next [–]

With how poorly these companies have handled this information, it has to be assumed that other nation states such as China already are privy to the specifics of this break. Isn't it a fact that China will compel its ex-pat citizens to act as spies by threatening their relatives? OpenAI and Anthropic employee plenty of foreign nationals that could be coerced...

reply

	
	
irishgeoffrey12 11 hours ago | prev | next [–]

AnSlopic. Sorry we goofed, we are only human :)

reply

	
	
fguerraz 1 day ago | prev | next [–]

Show us the evidence! Until you do it’s just marketing

reply

	
	
munnin 20 hours ago | prev | next [–]

Why do I get the feeling that the NSA probably already knew about this vulnerability for a while?

reply

	
	
gok 4 hours ago | prev | next [–]

> slowing legitimate research will not prevent adversaries from making similar discoveries

Fucking ballsy given "we must pace the frontier"

reply

	
	
seydor 23 hours ago | prev | next [–]

Isn't their AI good enough to design a flawless crypto algorithm?

reply

	
	
seydor 1 day ago | prev | next [–]

That's a great heads up to STORE EVERYTHING NOW, DECRYPT SOON. Thanks, i guess?

reply

	
	
OneManHorde 23 hours ago | prev | next [–]

It is impressive how little new information this announcement conveys.

reply

	
	
fhdjcndjsjxj 1 day ago | prev | next [–]

The timing is certainly very peculiar, while these labs run into a funding crunch, Nvidia faces a major scandal, and Donald Trump pulls strings behind the scenes to keep the AI money flowing. I hope Congress can provide oversight regarding the NSA's decision to accelerate the post-quantum algo rollout, since it sounds like the public won't be allowed to see why these choices are being made.

reply

	
	
MallocVoidstar 1 day ago | parent | next [–]

Both labs want to generate findings to get press to get funding. They've both obviously been throwing shit at the wall to see what sticks. I suspect they did not think ahead for "what if our models successfully break major encryption", they just stuck a swarm on it to see what it would find.

reply

	
	
Aboutplants 1 day ago | parent | prev | next [–]

“Just trust us!”

Been here before

reply

	
	
otabdeveloper4 1 day ago | parent | prev | next [–]

Bagholders are still MIA.

The good news is that a good chunk of the populace will believe literal Twitter shitposts, as long as they're laundered through a vague hint of "AI".

reply

	
	
chinathrow 1 day ago | prev | next [–]

At what point in time is ANT swallowing OpenAI? Any bets?

reply

	
	
elbistec24 18 hours ago | parent | next [–]

It crossed my mind today that the two companies might merge at some point if they get desperate enough.

reply

	
	
extraextra 1 day ago | prev | next [–]

TL;DR

Same announcement as before from Anthropic and OpenAi.

Security risks found. Won’t be fixed for at least months and that is just for OpenAI and Anthropic to become secure.

Everyone has seen how disorganized both companies are. There’s a lot of risk in letting them try to handle this without leaks.

reply

	
	
baalimago 1 day ago | prev | next [–]

> These findings do not affect NIST’s post-quantum standards and they aren’t an immediate threat to the public.

OK, so no great breakthrough has been found. It's just another fearmongering play at a different area.

The AI companies keeps doing what they do best: marketing.

reply

	
	
quaffcode 11 hours ago | prev | next [–]

Anthropic: Hey NIST, NSA, we broke some crypto algos, better warn people

NSA: Shit! Those were supposed to be our cracks only!

NIST: Not to worry, we'll promote the next gen of backdoored algorithms for you

reply

	
	
larodi 1 day ago | prev | next [–]

So it's kind a cartel now?

reply

	
	
fireflysentinel 1 day ago | prev | next [–]

interesting how they removed Google, Amazon and Microsoft compared to the first statement

reply

	
	
Computer0 23 hours ago | prev | next [–]

At this point I don’t even care what happens to these people their lives are a net negative on the world.

reply

	
	
dmitrygr 1 day ago | prev | next [–]

Good old RSA remains completely safe. Score +Inf for "just keep doing what works instead of chasing the new shiny"

reply

	
	
podgorniy 1 day ago | prev | next [–]

We're at the step where keeping secrets on weaknesses of cryptography is in the interests of the humanity

What to expect next? Ban on open models?

reply

	
	
zb3 1 day ago | prev | next [–]

> Both companies are also increasing safeguards around our commercial and internal models to prevent them from helping to develop new attacks on widely used cryptography.

Yeah, even more safeguards.. they'll keep adding them for everything valuable. Screw this cartel..

reply

	
	
123h54q 1 day ago | prev | next [–]

"they aren’t an immediate threat to the public."

Galactic, useless algorithm incoming. They tricked us again like with the Anthropic PQC paper.

Maybe Trump Jr. gets in at the (to be determined) bottom, just before they release their useless algorithm.

reply

	
	
bix6 1 day ago | prev | next [–]

1. What’s with the constant joint statements? Are these 2 companies or 1?

2. So a bunch of hoopla but nobody should worry and they still won’t tell us how bad it is. Yawn. Marketing. Exhausting.

Edit: and of course they drop this on a Saturday when nobody is paying attention lol. Pump up the jam!

reply

	
	
mannanj 1 day ago | parent | next [–]

Yes it's in their best interest if either is to existentially die out, to join together and capture together. Then they can compete and fight each other once they ensure their collective survival.

Either way, in game theory, we don't matter for them because their interests are not aligned with the general public.

reply

	
	
unitedfirmware 1 day ago | parent | prev | next [–]

Collusion in their attempt at regulatory capture.

reply

	
	
e79 1 day ago | prev | next [–]

So uh, if I want to participate in cryptography research or SOTA vulnerability research, I have to work at a frontier lab in one of their small NSA-approved research groups?

reply

	
	
lvl256 1 day ago | prev | next [–]

I don’t trust these two companies to do the right things. I really don’t like the fact that Dario has positioned himself to be a balance weight to Sam Altman. They’re effectively the same except Dario and his team left on some made up “holier than thou” altruistic narrative to end up in EXACTLY the same spot as OAI.

Then you got these clowns in China who’s basically focused on IP theft instead of adding to the effort at large.

As far as I am concerned, all of these AI companies effectively stole IP from all of humanity to make money. If you came to power and money being a pirate, then don’t act like you’re not a pirate. It’s like watching a bunch of Scottish pirates from the Caribbean lecturing the world about maritime laws and order.

reply

	
	
qwerh1544 1 day ago | parent | next [–]

Does Sam have Anthropic stock? I would not be surprised.

reply

	
	
esafak 1 day ago | prev | next [–]

It would be nice if they showed half as much attention to alignment as they did to cryptography.

reply

	
	
AtNightWeCode 1 day ago | prev | next [–]

I have zero trust in the US gov and NSA. I am not interested in that sewing joint. If this is real. Give us the numbers so we can manage the risk and hold you accountable later if this is just another stunt.

reply

	
	
medellin 1 day ago | prev | next [–]

If it’s not an immediate threat the public they didn’t find a break… i have a feeling they found a very real issue but if released publicly we would all go ok… guess we should move off that in the next few years and get on with life. Instead we just get more sensational news

reply

	
	
asrqtsx 1 day ago | prev | next [–]

In the spirit of vague-posting, Trump media got a margin call over the falling Bitcoin price:

https://finance.yahoo.com/markets/crypto/articles/trump-medi...

After these statements were posted, the Bitcoin price recovered today.

reply

	
	
hackmack10 1 day ago | parent | next [–]

Bitcoin still down

reply

	
	
p-o 1 day ago | prev | next [–]

At this stage, I'm convinced this is all to manufacture FUD based on some post apocalyptic dystopian cyberpunk future. The vague posting is getting just ridiculously out of hand and it's blatantly manipulating the stock market.

AI has nowhere to run and frankly, all the promises have yet to be fulfilled. Every two weeks, it's a new crisis, it's a new paradigm change, it will change the world.

And yet, we're all on the same Macbook Pros, running the same linux, driving the same cars (lvl 5 self driving am I right?), etc.

Sure the tech bros thinks it's 6 months away, but it's been that way for the last 3 years, and it will be that way for the foreseeable future.

It could have been properly disclosed, they had plenty of time to do so, there was no urgency. But between being responsible and pushing their stupid AI agenda, it's now clear what they will choose, every. single. time.

reply

	
	
yubblegum 1 day ago | parent | next [–]

There is a war going on as well. I wonder if this is possibly a part of conflict information warfare.

reply

	
	
orangecat 1 day ago | parent | prev | next [–]

AI has nowhere to run and frankly, all the promises have yet to be fulfilled

This is just wild to see a few weeks after the Riemann Hypothesis proof.

And yet, we're all on the same Macbook Pros, running the same linux

Amusing example; my M4 Pro Mac is now running Linux thanks to LLM-assisted development.

It could have been properly disclosed

What would that look like exactly?

reply

	
	
daveguy 1 day ago | prev | next [–]

So, literally no details. More "trust me, bro" announcements that include "no immediate threat".

reply

	
	
charcircuit 17 hours ago | prev | next [–]

Enough with the market manipulating vagueposting.

Share the result!

reply

	
	
feverzsj 1 day ago | prev | next [–]

That doesn't make any sense. It would be more believable if Trump asked NSA to give them the backdoor to boost their market value.

reply

	
	
MallocVoidstar 1 day ago | prev | next [–]

>We promptly reported these weaknesses to the US government and have been working closely with them since then, including close consultation on what to disclose and when,

Can somebody please convince everyone involved that the answer is "more and faster"?

reply

	
	
abujazar 1 day ago | parent | next [–]

It'd be kind of bad if it was North Korea that first made these discoveries with the help of their friends in China.

reply

	
	
margalabargala 1 day ago | parent | prev | next [–]

The existence of the vuln, or the vuln itself?

There's a good reason for an org with a vested interest in social stability to not publicly release crypto breaks as soon as they are discovered.

reply

	
	
qup 1 day ago | root | parent | next [–]

They can tell us what's broken.

The cloudfare CEO's posts, for instance, were ridiculous.

reply

	
	
cowlevel 1 day ago | root | parent | next [–]

It's almost like absolutely nobody knows what's broken. Possibly not even the "discoverers", since their chatbox simply told them something was broken.

reply

	
	
takeda 11 hours ago | root | parent | next [–]

We will be told enough to influence the market but won't be told what exactly it is because of "national security".

It sucks because we no longer can trust our government to not be involved in stock manipulation and there is an enormous incentive when AI related stocks were starting to tank.

reply

	
	
martijnvds 1 day ago | parent | prev | next [–]

AI company

Prompt-ly

heh

reply

	
	
jrm4 1 day ago | prev | next [–]

Lol. Joint statement from the two big-ass companies who are most threatened by open source(ish) AI.

Nice try, guys.

reply

	
	
green-salt 1 day ago | prev | next [–]

So far, all of this has been "Trust me bro" and nothing of content.

reply

	
	
EGreg 21 hours ago | prev | next [–]

This is a nothingburger if you reduce the amount of value in each account, on EVM, BTC, or whatever. In this case to under $100M :)

reply

	
	
globular-toast 1 day ago | prev | next [–]

Sigh... I don't trust these labs. We live in interesting times.

reply

	
	
lostmsu 1 day ago | prev | next [–]

Flag this empty statement that does not share any new information and move along. We should not be tolerating this bs.

reply

	
	
nozzlegear 1 day ago | prev | next [–]

I fucking sleep dude. Miss me with this ceaseless vague posting.

reply

	
	
tadasv 1 day ago | prev | next [–]

fearmongering

reply

	
	
LMAOniceidea 1 day ago | prev | next [–]

TLDR: Our models are so dangerous, very dangerous, the most dangerous models ever existed in the history of the universe. Trust me bro pls, we cracked RSA, it's very intelligent RSI SI pls, give us more money pls.

I'm kinda getting sick of these beggars.

reply

	
	
nullbio 1 day ago | prev [–]

Cute psyop.

reply

	
	
pyronite 1 day ago | parent [–]

Is this the new version of “AI is just a stochastic parrot”?

reply

	
	
fhdjcndjsjxj 1 day ago | root | parent | next [–]

Personally, I would like to see some evidence that Trump isn't doing another market intervention via his executive authority over the NSA. The timing is extremely coincidental, considering how his AI investments have been struggling lately. I would even settle for an official acknowledgement of what kind of a cryptographic vulnerability there is, even if the specific details remain redacted.

reply

	
	
nullbio 20 hours ago | root | parent | next [–]

Indeed. Wonder how much money was made during Jensen's sacking too. Making billions or trillions has never been easier. Plus Anthropic sure does love to create FUD, and not once have they ever demonstrated that they can be trusted, nor have they ever been honest.

reply

	
	
nullbio 20 hours ago | root | parent | prev [–]

If you haven't learned that Anthropic has not said a single honest thing since its inception then you are not paying attention.

reply

Guidelines | FAQ | Lists | API | Security | Legal | Apply to YC | Contact

Search:
