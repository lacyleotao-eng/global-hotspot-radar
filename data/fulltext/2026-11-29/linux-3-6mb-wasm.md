# Unkernel: Real Linux kernel, compiled to WebAssembly | Hacker News

Hacker Newsnew | past | comments | ask | show | jobs | submit	login

	
	Unkernel: Real Linux kernel, compiled to WebAssembly (unkernel.dev)
	562 points by nreece 19 hours ago | past | favorite | 154 comments
	

	
 help

	
	
reneberlin 18 hours ago | next [–]

This exciting one was new to me, too until yesterday: https://github.com/fzakaria/tabc

and

https://michidk.github.io/sidebyside/

And today: https://github.com/fzakaria/tabernetes

reply

	
	
reneberlin 14 hours ago | parent | next [–]

Also: https://github.com/gregbell/unlab

reply

	
	
codethief 12 hours ago | parent | prev | next [–]

> https://michidk.github.io/sidebyside/

Doesn't seem to work in Vanadium on GrapheneOS. :\

  this browser can't run the VM: WebAssembly.Suspending and WebAssembly.promising not defined (no JSPI)

reply

	
	
other8026 10 hours ago | root | parent | next [–]

It looks like you need to enable JavaScript JIT. To do that, go to the website, then tap the three dots in the top right corner, then "Site controls", permissions, then allow JS JIT.

reply

	
	
loufe 10 hours ago | root | parent | next [–]

Thank God for sane defaults. JIT is powerful but letting a stranger run unvetted code on your machine is already insane enough without throwing JIT into the mix.

reply

	
	
3abiton 13 hours ago | parent | prev | next [–]

I was briefly thinking about distributed linux tabs, then I saw what you shared. All of this is amazing!

reply

	
	
israrkhan 3 hours ago | parent | prev | next [–]

tabernetes uses unkernel

reply

	
	
red_hare 16 hours ago | prev | next [–]

Huh. This was, more or less, wholly predicted by Gary Bernhardt's 2014 Pycon talk: "The Birth and Death of JavaScript" (which is, if you haven't seen it, hilarious)

https://www.destroyallsoftware.com/talks/the-birth-and-death...

reply

	
	
akoumjian 8 minutes ago | parent | next [–]

That was exactly the talk that popped into my mind when I saw this. I specifically remember the interesting points about how you could potentially make it more efficient by removing some of the separations between userland and kernel.

reply

	
	
solyin 9 hours ago | parent | prev | next [–]

His talk "wat" is hilarious https://www.destroyallsoftware.com/talks/wat

reply

	
	
lproven 2 hours ago | parent | prev | next [–]

You should have read his previous blog post, which is explicitly about that, in depth.

https://fzakaria.com/2026/11/23/2035-came-early

reply

	
	
pjmlp 11 hours ago | parent | prev | next [–]

Once upon a time we had mostly mainframes running various bytecode formats, with interpreters running on microded CPUs, Burroughs and BESYS are two well known examples for how far back it goes.

reply

	
	
bmenrigh 13 hours ago | parent | prev | next [–]

This is great. Towards the last quarter it even pushes the same idea containers supposedly solve (bundling all the dependencies together into one thing you can push to a server) but framed in stupider JavaScript terms.

reply

	
	
pjmlp 11 hours ago | root | parent | next [–]

It is kind of hilarious to see containers folks, embracing WebAssembly, and then selling Kubernetes WebAssembly pods concept, to do exactly the same thing Java and .NET application servers were doing 25 years ago.

reply

	
	
twoodfin 5 hours ago | root | parent | next [–]

ISTM that when done right, the advantage of this kind of architecture over Java is a real capability security model.

So long as you trust the WASM sandbox, all and anything any code can do is explicit, not ambient.

This was not true of Java or .NET, witness the many critical deserialization vulnerabilities over the years.

reply

	
	
jbverschoor 11 hours ago | root | parent | prev | next [–]

“The network is the computer”

reply

	
	
pjmlp 11 hours ago | root | parent | next [–]

Yeah, that one as well. :)

reply

	
	
shooly 11 hours ago | root | parent | prev | next [–]

It is kind of hilarious to see car enthusiasts embracing modern cars - they do exactly the same thing cars were already doing more than 100 years ago! I mean, they both have spinning wheels after all!

reply

	
	
homarp 11 hours ago | root | parent | next [–]

except modern cars are usually better

reply

	
	
brazukadev 9 hours ago | root | parent | next [–]

Nobody is missing Java Applets.

reply

	
	
pmarreck 9 hours ago | root | parent | next [–]

Sodaplay!!

reply

	
	
hnlmorg 9 hours ago | root | parent | prev | next [–]

Define “better”.

Better for servicing it yourself. Definitely not because modern cars have all kinds of vendor lock-ins.

More reliable digital components? Nope. There’s a lot more that can go wrong in modern cars.

More reliable mechanical parts? Depends entirely on the car.

Fewer distractions when driving? Older cars with tactile controls will always be better than modern cars with touch screens

Don’t get me wrong, I do think there is a false economy in keeping older cars on the road. But generalisations like “better” don’t really work when it comes to a topic as broad as cars.

reply

	
	
alright2565 6 hours ago | root | parent | next [–]

You are blinded by nostalgia and bathtub curves.

Car warranties were 90d/4000mi in the 50s, 2y/30k in the 60s, chaos in the 70s-90s, 7y/70k in 00s, and stabilizing around 5y/60k now.

Cars these days also don't require much maintenance beyond oil and tire changes are are generally expected to last 200k.

reply

	
	
mpvjs 5 hours ago | root | parent | next [–]

around here the 3cyl turbo wet belt is not lasting 200k where k is 1000km

reply

	
	
hnlmorg 1 hour ago | root | parent | prev | next [–]

> You are blinded by nostalgia and bathtub curves.

I never said I preferred older cars. I said “better” is a meaningless generalisation.

And I would advice you against making assumptions. They usually end up being wrong. ;)

> Car warranties were 90d/4000mi in the 50s, 2y/30k in the 60s, chaos in the 70s-90s, 7y/70k in 00s, and stabilizing around 5y/60k now.

Which has exactly nothing to do with anything i posted.

> Cars these days also don't require much maintenance beyond oil and tire changes are are generally expected to last 200k.

That’s blatantly untrue. There are a plethora of consumables in a car that aren’t expected to last 200k such as lights, cam belt, clutch, breaks, engine coolant, land so on.

There are several countries (eg the UK) where the car wouldn’t be road legal if all you’ve changed after 200 thousand kilometres (or miles) is tyres and oil.

Edit: Unless you mean 200 kilometres, which would be a very dumb statement because you’re now in the realm of distance that humans walk over a few months.

reply

	
	
herbst 10 hours ago | root | parent | prev | next [–]

Better is a very vague saying

reply

	
	
satvikpendem 11 hours ago | root | parent | prev | next [–]

I rest my case.

reply

	
	
pjmlp 8 hours ago | root | parent | prev | next [–]

At least modern cars acknowledge the history that preadated them, and in which points they actually improved older designs.

They don't compare themselves to e.g. a Ford Modell T, while ignoring everything else.

reply

	
	
ece 12 hours ago | parent | prev | next [–]

Does this also mean the languages trying to target the DOM, GWT, ClojureScript, etc... ultimately won :)

reply

	
	
pjmlp 11 hours ago | root | parent | next [–]

Bytecode as the UNCOL (1958) vision ultimately won, given how many platforms use some form of intermediate language representation for portability.

Java, Android, IBM i, .NET, Clearcase MCP, BASIC Stamp, Parallax Spin, Python, Ruby, OCaml bytecode, LLVM IR, GCC Gimple,..., and naturally WebAssembly.

reply

	
	
gregbell 15 hours ago | prev | next [–]

Super fun and impressive project. I really love how fast it all starts up and the wayland compositor performance is crazy.

It got me excited enough to do this too https://news.ycombinator.com/item?id=50675517 (the hard part is all done by unkernel). Code at https://github.com/gregbell/unlab, running at https://unlab.run

reply

	
	
pmarreck 9 hours ago | parent | next [–]

WHOA. This also looks like the groundwork for a tutorial!

reply

	
	
relistan 12 hours ago | parent | prev | next [–]

Well done, that is super cool!

reply

	
	
anilgulecha 17 hours ago | prev | next [–]

if @fzakaria // pooya are taking requests - a good usecase would be to enable windows programs in the browser (connect webUSB are we're golden for a long tail of various devices software).

So essentially open browser - drop installer exe, and it saved on the local disk. and next time you open the tab, you continue the program with it's data.

(Last time I made a request, it was vibed in a day!)

reply

	
	
stevenhuang 11 hours ago | parent | next [–]

For USB passthrough checkout https://github.com/gbl08ma/waarm64

It was posted recently and is similar in idea to unkernel but it goes further in virtualizing the hardware (and thus can run unmodified Linux kernels). Raw CPU performance is better but it uses more resources.

For a very rough comparison I like to think of it as unkernel is more like docker (kernel doesn't matter, you just want to run an app) while waarm64 is more like a real VM.

It's just so cool seeing the different approaches made possible using wasm and LLMs.

reply

	
	
setheron 7 hours ago | parent | prev | next [–]

Send me an email.

reply

	
	
Imustaskforhelp 15 hours ago | parent | prev | next [–]

+1 for this if it can effectively work but I'd recommend 2 different things.

1.) Whether its through wine emulation where although there is some parity, one can say that there can be software which can detect that it's running in a wine.

2.) Somehow emulating it on a more deeper level. Like, my use case for this (especially with what you mention of webusb) is sort of that I had a redmi phone which I wanted to root but I genuinely couldn't because it required me to have windows and I tried so many things but it really really failed to work as within the vm's it didn't detect my phone for some reason.

I just didn't want to install windows on my main pc which btw is so time consuming to download and then setup only for this use case. I am far away from windows and I tried almost everything in some sense to make it work but I just straight up couldn't make it work.

All I wanted was a place where I can just root the phone because it was a bloated piece of software and I wanted something faster in my daily life.

And I imagine that something similar might be happening for printers and other devices where windows are still used as well.

Fzakaria has been on a grind lately, so lets hope he builds something which can fix this issue as well! Browser is also just the perfect target for sort of this ephemeral sandbox type of thing imo.

reply

	
	
jauntywundrkind 5 minutes ago | prev | next [–]

I both love it but I wish we'd seem more investment in actually bridging the web and "native" apps with wasm too. Emscripten has done wonders, but I feel like there's so much userland we could build out of wasm, that doesn't need a whole Linux kernel running under it.

The wland wayland compositor this project uses is a great example of exactly that sort of interop, that kind of glue. It's enriching the web without quite such a "Towards a Modern Web Stack" rip and replace of the web. Even if it is just a huge massive canvas.

reply

	
	
mareimorsy 15 hours ago | prev | next [–]

Education platforms are going to have a field day with this. Every student gets their own Linux environment right in the browser, with virtually zero server infrastructure costs. That's a game changer.

reply

	
	
geysersam 12 hours ago | parent | next [–]

While education platforms is one thing, I wish schools just used Linux in their school computers. Imagine how much better the average digital literacy would be if that had been the default since 2005 or something.

reply

	
	
pjmlp 11 hours ago | parent | prev | next [–]

Besides the VM approach, already in 1993 we had our UNIX environment right there on a Windows for Workgroup terminal session into the school server, where each student would get their own $HOME with enough quota for the assignments, and playing around, without messing stuff up.

reply

	
	
hbogert 14 hours ago | parent | prev | next [–]

VMs have been possible for free on average student laptops since 2008 on every mainstream OS

reply

	
	
nameless912 13 hours ago | root | parent | next [–]

But Virtualbox et. al. are a nightmare to get approved by school IT departments, ask me how I know. I used to teach an after school coding club and this would have been an absolute godsend, we were limited to code.org and such so we were never really able to do anything ambitious.

reply

	
	
fedupnow 14 hours ago | root | parent | prev | next [–]

Yes, but then you have to spend the first two hours explaining how to set it up.

reply

	
	
ithkuil 11 hours ago | root | parent | next [–]

Incidentally that's also easier now with llms

reply

	
	
leonidasrup 13 hours ago | prev | next [–]

JSLinux, starting in 2011

"Run Linux or other Operating Systems in your browser"

https://bellard.org/jslinux/

reply

	
	
rugsaw 13 hours ago | parent | next [–]

Actually, this tries to emulate the entire hardware along with the linux kernel unlike unkernel which compiles directly to wasm.

reply

	
	
gbraad 6 hours ago | root | parent | next [–]

It still runs an aarch64 emulator for the rootfs

reply

	
	
medler 7 hours ago | root | parent | prev | next [–]

Pardon my ignorance but what is the difference from the user’s perspective? Is emulating the hardware vs compiling to wasm just an implementation detail?

reply

	
	
lilbigdoot 6 hours ago | root | parent | next [–]

I think the WASM kernel is likely to have better performance, maybe more edge cases in compat. It's genuinely wild to me how responsive UI is on unkernel

reply

	
	
dqh 18 hours ago | prev | next [–]

Had some fun testing the concurrency. Was able to execute 4 concurrent md5sums with the same wall clock duration as a single process. Then tested installing Chromium and trying to run a nested Unkernel within that, which didn't work.

Amazing. What a strange era we are entering.

reply

	
	
pjmlp 11 hours ago | parent | next [–]

You mostly likely would have been able to do the same with IE CLR plugin, PNaCL or CrossBridge, 20 years ago.

reply

	
	
logicallee 17 hours ago | parent | prev | next [–]

You could try running one of the other ones people posted. You can also try it in Firefox. Since Unkernel provides a Linux kernel and supports aarch64, one of the browsers should be able to run one of those, maybe one of the simpler ones. Here is the other comment in this thread: https://news.ycombinator.com/item?id=50674542

another one they didn't mention: https://trynix.dev/

Since this thread is about Unkernel, you might be interested to know I got Doom running in it in realtime (with ascii graphics, but still):

https://news.ycombinator.com/item?id=50602937

Not saying that a modern browser is simpler than Doom, but still, I think you might be able to get one of those to load. Someone successfully ran Postgres, which is very large and complicated.

Edit: nested, I was able to get as far as starting the smallest package I could find on trynix.dev, I just put in nano and then loaded the earliest version I could find. Here are the steps:

1. on your own computer open a tab in Chrome or Firefox and go to unkernel.dev and wait for it to load.

2. in the shell inside unkernel type:

    chromium

This downloads and starts it within the Linux environment your tab is running! It is very fast.

3. In the nested Chromium tab (inside unkernel.dev), go to trynix.dev and look for a very small package, for example nano and scroll down to an early version, select it and click boot.

It will then boot, so now you're running unkernel within unkernel. I got this working on a 2026 Mac mini. (24 GB of RAM).

reply

	
	
mahboi 13 hours ago | root | parent | next [–]

Firefox didn't work at all for me, some error about not having an X11 display (M4 MacBook Pro)

reply

	
	
easterncalculus 1 hour ago | prev | next [–]

Uncaught TypeError: Failed to construct 'URL': Invalid URL

TypeError: Invalid URL at https://unkernel.dev/assets/keys-BgXzDC5a.js:3505:3065

reply

	
	
lproven 2 hours ago | prev | next [–]

There is 12 years of context and history to this that you folks are not getting and that's why it doesn't make much sense.

I tried to unpack and explain it all on El Reg:

https://www.theregister.com/software/2026/11/28/unkernel-and...

reply

	
	
laurencerowe 2 hours ago | parent | next [–]

Interesting article!

> Why bother with a hypervisor when you can just compile to Wasm and boot the identical binaries on anything

I’m not convinced hypervisors are going away because they present a far smaller attack surface than a JIT Wasm runtime.

One thing that’s unclear to me is what advantage compiling the Linux Kernel to Wasm provides when user land is still emulated over running the Linux kernel itself in the emulator.

reply

	
	
sidkshatriya 1 hour ago | root | parent | next [–]

> I’m not convinced hypervisors are going away because they present a far smaller attack surface than a JIT Wasm runtime.

The attack surface for VMs in the kernel is quite large - the whole KVM system and related qemu/other VMM functionality (user space drivers of all sorts etc).

Yes a JIT Wasm runtime is not ideal but wasm in general is very robust and safe. Before a module is added to the rest of the wasm/javascript code, it is validated by a wasm checker. If is is malformed in any way it will be rejected

reply

	
	
kkm 15 hours ago | prev | next [–]

Really cool. I haven’t quite grasped what’s running in the browser vs on the server?

When doing curl ip-api.com it seems show Zurich / Switzerland as the exit, should it not be showing the ip of the user if it’s running in the browser?

reply

	
	
dhon_ 15 hours ago | parent | next [–]

The browser sandbox probably prevents network access so I suspect it would go through a websocket to the server

reply

	
	
rzzzt 13 hours ago | root | parent | next [–]

Settings say its a Wisp proxy: https://github.com/MercuryWorkshop/wisp-protocol

reply

	
	
fedupnow 14 hours ago | root | parent | prev | next [–]

Free Proxy :think:

reply

	
	
localhostinger 9 hours ago | prev | next [–]

installed firefox, browsed to some random page only to see the clouflare gate for 3 minutes. good reminder how much worse the modern web must be for people with low-power "old" devices.

reply

	
	
lucamark 15 hours ago | prev | next [–]

Half of me thinks this is amazing, the other half is wondering what we'll end up running in browser tabs in five years

reply

	
	
lproven 2 hours ago | parent | next [–]

You need to read the author's earlier blog post, and watch the talk that he named it for and describes.

https://fzakaria.com/2026/11/23/2035-came-early

There's 12 years of history behind this project that all the comments here are missing.

reply

	
	
utopiah 3 hours ago | parent | prev | next [–]

What don't we already run in the browser?

You already have WebAssembly obviousy but also WebMIDI, WebGL, WebXR, WebCrypto, etc and some things like WebUSB or WebGPU only in some browsers. So many mobile and desktop "applications" are actually WebApps running in a hidden browser like Electron.

So... yeah, basically only few things aren't actually run in the browser nowadays, AAA video games and large distributed compute.

reply

	
	
ksec 3 hours ago | root | parent | next [–]

There are plenty of OS that runs inside a web browser. But are there any known hobby project where the entire OS from metal is just basically a web browser?

reply

	
	
crabwire-net 13 hours ago | parent | prev | next [–]

Web browsers are already capable of executing many things already.

reply

	
	
lucamark 13 hours ago | root | parent | next [–]

there's a difference between running apps and running the thing that runs the apps

reply

	
	
a012 16 hours ago | prev | next [–]

This requires iOS 27

> On iPhone and iPad every browser (Safari, Chrome, Firefox, …) uses the system WebKit, so JSPI depends on the iOS version: update to iOS/iPadOS 27 or later. This is Safari 18.

reply

	
	
QuantumNomad_ 12 hours ago | parent | next [–]

I was a little bit on the fence about iOS 27, and the whole Liquid Glass thing. But these days there are so many vulnerabilities and exploits found all the time by LLMs, it’s even more important now to stay up to date with security updates and quickly even though I was always taking it seriously and regularly installing security updates.

At the moment, iOS 18 is still also receiving security updates, so you don’t have to go iOS 27 quite yet. But I’m not sure for how long that will continue so I think it’s better to just install iOS 27 if your device supports it. Instead of suddenly being still on iOS 18 and not realizing that the security updates have stopped coming.

Liquid Glass isn’t all that bad. I don’t think it was much point in adding it, but I don’t think it’s doing any harm either really.

reply

	
	
teawhoyou 15 hours ago | prev | next [–]

What is the purpose of this? Does it solve an existing problem or open up new possibilities? I’m genuinely asking, with zero negativity intended.

Thanks!

reply

	
	
aktenlage 14 hours ago | parent | next [–]

I think this is huge, because it simplifies so many things. You can now distribute virtual machines running on the client seamlessly. E.g., one click on a link and you have your complete development setup running in a browser on someone else's machine.

reply

	
	
hbcdbff 13 hours ago | root | parent | next [–]

It’s too slow for that unfortunately

reply

	
	
lproven 2 hours ago | parent | prev | next [–]

Read the blog post, watch the talk.

https://fzakaria.com/2026/11/23/2035-came-early

reply

	
	
WheelsAtLarge 14 hours ago | parent | prev | next [–]

There does not have to be. It's the challenge and the show. Think of porting Doom to a camera. It solves nothing but it's fun to see.

reply

	
	
mahboi 13 hours ago | parent | prev | next [–]

Quickly trying something Linux-only on a non-Linux machine. Say you want to demo something or teach a CS class.

reply

	
	
utopiah 3 hours ago | root | parent | next [–]

https://distrosea.com has been since at least 2023, sure it's not exactly the same but from a user standpoint, especially newcomer, it pretty much is.

reply

	
	
rvz 12 hours ago | parent | prev | next [–]

Just reading around and the fact is, there isn’t a valid or serious use-case at all that would be economically useful.

It’s more or less just to create hype around techies that mention the frequently overdone “birth and death of javascript” talk.

That’s it. (Hilarious that it is not even Javascript.)

reply

	
	
utopiah 3 hours ago | prev | next [–]

I don't actually know how the kernel boots but isn't a lot of time dedicate to actually probe the actually physical hardware, so actual IO, and thus here the comparison in time is pretty much pointless?

reply

	
	
rfmoz 3 hours ago | prev | next [–]

Impressive project. It's amazing how responsive a real Linux kernel is inside webassembly nowadays.

reply

	
	
keyle 14 hours ago | prev | next [–]

That is so cool. I have nothing more to add. But I have questions... what can I do with this?

reply

	
	
aktenlage 14 hours ago | parent | next [–]

With trynix you can use it to run any nix package in your browser. E.g.: doom in the browser: https://trynix.dev/?pkg=gzdoom%404.14.2&pkg=freedoom%400.13....

reply

	
	
lproven 2 hours ago | parent | prev | next [–]

Read the blog post, watch the 2014 talk it describes.

https://fzakaria.com/2026/11/23/2035-came-early

reply

	
	
tsak 11 hours ago | parent | prev | next [–]

I'm trying to run an app I've been building targeting Linux, wondering if I could embed a preview of the actual app. I got it running, but I need v4l2/webcam support.

reply

	
	
drybjed 14 hours ago | parent | prev | next [–]

Install Firefox and run it inside Firefox...

reply

	
	
israrkhan 15 hours ago | prev | next [–]

Browser in the new OS. Everything that can be written on top of JS/WASM will be written in browser, that includes OS, and the browsers themselves.

Now run unkernel within a browser within unkernel .... and so on

reply

	
	
fedupnow 14 hours ago | parent | next [–]

I think that was always the intention for Chrome developers, unfortunately.

reply

	
	
crabwire-net 13 hours ago | parent | prev | next [–]

Is that not what ChromeOS stands for?

reply

	
	
mahboi 13 hours ago | root | parent | next [–]

ChromeOS is being replaced with something else btw

reply

	
	
rvz 14 hours ago | parent | prev | next [–]

> Browser in the new OS.

I hope you did not mean "Browser is the new OS" as that does not make any sense anyway.

> Everything that can be written on top of JS/WASM will be written in browser, that includes OS, and the browsers themselves.

But should it?

Why do we assume that there is some "guarantee" of running something like the Linux Kernel in the browser means that it is "isolated" or even "sandboxed" (which we know it isn't) when we are a couple of Pwn2Own CTFs + frontier AI agents away from finding that out?

We are not in the era of humans finding / writing exploits for bugs, which this might have been a high bar for humans, but it is certainly not for swarms of frontier agents.

JS is bad enough to being abused by attackers against the (memory unsafe) browser engines running it. So I cringe from a security standpoint at this when everyone is believing that the next shiny object (WASM) is going to give some guarantee of isolation when it is untested against abliterated AI agents.

reply

	
	
Haunt1000 12 hours ago | prev | next [–]

This is pretty amazing. I really like the AI integrations with fx and smaller models -- not necessarily useful but fun.

Note that the Qwen-3.5-0.8b model has issues with fx sending multiple messages a round to llama.cpp (which is behind Ollama), but you can substitute Pi agent quite easily and it works well.

reply

	
	
dangoodmanUT 9 hours ago | prev | next [–]

While this seems fancy, this has more memory and far more CPU overhead than firecracker.

It's really just a party trick to run in JS runtimes like the browser or Cloudflare workers.

reply

	
	
brap 9 hours ago | parent | next [–]

Plenty of operating systems can’t run Firecracker natively, this runs on any OS with a modern browser.

For instance the fact that I can just play with python/npm packages on my iPhone without requiring any backend… pretty cool.

reply

	
	
rvz 19 hours ago | prev | next [–]

This is a [dupe]. See previous larger technical discussion here (5 days ago): https://news.ycombinator.com/item?id=50533945

reply

	
	
pr0v0cat3ur 9 hours ago | prev | next [–]

Absolutely stunning. This is really great.

Could this be deployed locally to allow access to disks and LAN resources?

reply

	
	
kristopolous 15 hours ago | prev | next [–]

this was posted a few days ago right?

reply

	
	
rvz 14 hours ago | parent | next [–]

Yes it was, 5 days ago. [0]

There is an increase in upvote rings on HN posts these days, to game the algorithm and then post the same thing repeatedly with bots until it reaches the front page.

[0] https://news.ycombinator.com/item?id=50533945

reply

	
	
kristopolous 14 hours ago | root | parent | next [–]

I didn't know it was getting gamed. No wonder my stuff flops these days.

reply

	
	
peschu 8 hours ago | prev | next [–]

maybe i‘m getting old, but what is a use case for this? I mean it looks cool and is amazing that it is possible… Not trolling I seriously try to understand it.

reply

	
	
lproven 2 hours ago | parent | next [–]

Wow, I am getting tired of replying with this, but...

There is 12 years of context you are missing.

Read the blog post, and watch the 2014 talk.

https://fzakaria.com/2026/11/23/2035-came-early

reply

	
	
rvz 50 minutes ago | parent | prev | next [–]

Other than continuously mentioning "birth and death of javascript" and running toys in the browser, there isn't really a serious economic use case to this.

This does not matter to the 99.99% of the world.

reply

	
	
hugs 7 hours ago | parent | prev | next [–]

software testing, it's always software testing.

reply

	
	
dreambigwrkhard 16 hours ago | prev | next [–]

amazing work. i had an exact use case for this. (quickly running some very small backend scripts i made without having to spin up a vm) thank you!

reply

	
	
nine_k 15 hours ago | parent | next [–]

But this is spinning up a VM. Just in an environment you interact more often with.

reply

	
	
dreambigwrkhard 12 hours ago | root | parent | next [–]

haha good point. i mean finding a way to do this with very few clicks and wait time. instead of something that needs a credit card, password manager, and bunch of time.

reply

	
	
tsak 11 hours ago | prev | next [–]

Wow! Mind blown. Now I wonder if I could somehow get my webcam to connect as a V4L2 device.

reply

	
	
matthew-molloy 7 hours ago | prev | next [–]

Finally I can run a server in my browser. Always wanted to do that.

reply

	
	
MisterMunchkin 12 hours ago | prev | next [–]

I tried turning this into a practical tool but it just doesn’t work, the emulation is so slow that it struggles to do anything meaningful.

The desktop isn’t a real desktop, it’s a JavaScript webapp. The “smooth desktop” is just a website pretending to be an operating system. That’s why it “loads” so quickly on mobile. Behind it is the web assembly kernel that’s capped at 4GB and runs at least 20x slower than the hardware in my benchmarks.

reply

	
	
catdog 11 hours ago | parent | next [–]

You can also start a real desktop and it's not that slow. It's using aarch64 distros for the userspace, emulating that is likely what's so slow.

reply

	
	
tuomasj 9 hours ago | prev | next [–]

Finally, I can

    sudo rm -fR /

and see what happens, safely

reply

	
	
gbraad 6 hours ago | parent | next [–]

... unless you mount a host folder in (possible with the cli)

reply

	
	
AbuAssar 15 hours ago | prev | next [–]

I first thought this is just the kernel and a shell to it, then I was surprised to see there are whole GUI apps as well!

reply

	
	
tomcam 15 hours ago | prev | next [–]

Runs briskly on my A16 iPad with 128G RAM. wtf!

reply

	
	
asdfsa32 15 hours ago | parent | next [–]

As it should. 128G of ram is insane. A16 is a powerhouse of a computer.

What I am saying is that if consumer software was as robust as wasm and linux, we would be in much better place.

reply

	
	
jshmrsn 15 hours ago | root | parent | next [–]

Unless I’m very confused, A16 iPad has 6GB of RAM, and probably has a 128GB SSD?

reply

	
	
asdfsa32 10 hours ago | root | parent | next [–]

6GB is huge.

reply

	
	
Tepix 15 hours ago | parent | prev | next [–]

Did you get the extra RAM soldered in Shenzhen? ;-)

If not then you confused SSD and RAM…

reply

	
	
cuzezzzbbfofai 6 hours ago | prev | next [–]

What window manager is this using?

reply

	
	
chuckadams 6 hours ago | parent | next [–]

According to the docs, looks like wland: https://github.com/pithings/wland

reply

	
	
Rabbit504030201 7 hours ago | prev | next [–]

What is the purpose of it, anyway?

reply

	
	
blueicecream 9 hours ago | prev | next [–]

Coool but why

reply

	
	
simlevesque 14 hours ago | prev | next [–]

It looks awesome ! And now my phone is hot .

reply

	
	
lilbigdoot 6 hours ago | prev | next [–]

Unfiltered reaction for myself

"Oh, looks good. Oh, that's fast. Okay this is fucking impressive giggles"

The fact the UI feels genuinely responsive, is itself a big deal for a VM-like environment. Cool work!

reply

	
	
jedisct1 9 hours ago | prev | next [–]

Very fast WebAssembly code. Unsurprisingly, it was written in Zig.

reply

	
	
moneybunny 13 hours ago | prev | next [–]

how good is this to rawdog coding agents?

reply

	
	
shevy-java 14 hours ago | prev | next [–]

Boots much faster than systemd-linux!

The UI is a bit clunky though. It seems as if these ideas, as great as they are, often begin to fall down quickly after the demo-init stage.

Would be cool if someone could extend this and put down all interactive shells in it. Many years ago, _why (in ruby) put down the first irb on the web. I think we need this for all programming languages. Kind of make a universal terminal via the browser.

reply

	
	
DonHopkins 18 hours ago | prev | next [–]

https://news.ycombinator.com/item?id=50673082

Happy 60th Birthday to PDP-10, running ITS and Zork

https://hyperties.org/machine/games/zork/

Machine Room is a browser based emulator with a Korz based JIT. To celebrate the PDP-10's 60th birthday here's a PDP-10 running ITS with ZORK, MACSYMA, MACLISP, and lots of other software. Here's a demo of the PDP-10 emulator running ZORK on ITS, Apple ][ emulator running Little Computer People, and PDP-7 emulator running Unix.

Video demo of Zork on PDP-10 and Apple ][, including free Korz 6502 and PDP-7 JIT demos:

https://www.youtube.com/watch?v=dYYwzfPWJWE

reply

	
	
SubiculumCode 15 hours ago | prev | next [–]

As opposed to a fake Linux Kernel? What does real even mean here?

reply

	
	
nine_k 13 hours ago | parent | next [–]

Modified guest kernels are a thing: see WSL2. Emulation of kernel calls without a real kernel is also a thing: see Wine, Darling.

reply

	
	
mkl 14 hours ago | parent | prev | next [–]

Totally a real thing! E.g. WSL1 is a fake Linux kernel. https://en.wikipedia.org/wiki/Windows_Subsystem_for_Linux

reply

	
	
chneu 15 hours ago | parent | prev | next [–]

AI title.

reply

	
	
behnamoh 17 hours ago | prev | next [–]

CRAZY! What is this sorcery? I'm just baffled at how buttery smooth this is. You know what it tells me? macOS is so fucking bloated that a Linux on WebAssembly in a fucking browser with 2GB RAM runs better than the host macOS where the browser is running.

reply

	
	
solyin 15 hours ago | parent | next [–]

What are you running in this? What are you running in macOS to compare it to?

reply

	
14 hours ago | prev | next [2 more]

	
	
pmkary 13 hours ago | prev | next [–]

I really want to see the day where you can run WASM on the web and have complete access to the viewpoint and gpu, so no JS and dom and layout engine and html and css in front of you. Then the world could be amazing. I really really want to code in a sane environment that works everywhere. I hate the broken buggy web with all of its CSS nightmare, page not getting loaded completely, things breaking, everything being a hack... I want a clean boring language with little to no contradiction like Dart and Go where things almost always have around one way to be done. A simple system like Flutter, and the solidity of the normal UI kit where things don't fly, 1px means 1px, components are isolated by default... man I hate web...

reply

	
	
hahn-kev 13 hours ago | parent | next [–]

You'll loose any accessibility support that way (at least today). There's already js frameworks that do that via canvas and they have major problems with text. Even copy paste is a hack to support there.

reply

	
	
mahboi 12 hours ago | parent | prev | next [–]

I'm tempted to try setting up a Linux-based OS that grants WASM full access to the system, or a browser that grants userland access

reply

	
	
nasso_dev 12 hours ago | parent | prev | next [–]

nothing is stopping you from drawing everything onto a canvas in your favorite language compiled to WASM today. but i think you underestimate how difficult cross-platform, accessible, responsive GUI is to implement.

honestly its hard to beat web technologies for making GUIs nowadays. there is a reason why they're so popular, even outside of web browsers. sure its not for everyone, but CSS is getting really good nowadays. and there is a ridiculous number of frameworks available, you're sure to find one that fits what you want

HTML/CSS is an environment that works everywhere. your comment really feels like you're talking about the web circa 2015, things are much better nowadays

i dont know what you're referring to by "broken buggy web"? anyone can make buggy apps in any environment. remember the web has no review process, anyone can publish anything, unlike apps on app stores for example, which get thoroughly reviewed before being published

its okay to "hate the web", though, to each their own :3

reply

	
	
jonenst 13 hours ago | prev | next [–]

From first contact in the README, the LLM-speak is strong with this one. 25 uses of the cool kid "X, so Y" assertive idiom.

Obviously lots of other great things to say about this project, but I feel this kind of introduction is seriously off putting. It's a general problem but I hope that it can change in the future (or more realistically that I manage to get used to it...)

I was going to cite only the worst offenders but almost all of them are terrible so here's the almost full list (slightly edited to make the idiom stand out):

"The kernel is compiled code, so programs get Linux's behavior"

"unmodified aarch64 Linux binaries, so packages run as they are."

"ARMv8.0-A with FP, so distribution binaries run unchanged"

"aarch64 is a first-class port, so their package archives are available."

"The SDK is MIT-licensed, so you can ship it."

"The wallpaper is a random photo, so the page fetches one on every load" (in my mind this one is the worst)

"Browsers can't open raw TCP sockets, so the page reaches the internet through a Wisp proxy."

"kwemu walks the kernel's own page tables, so memory management is done by the real Linux code."

"Task switches use JSPI, so the kernel gets real stacks."

"Any object can carry the guest's TCP and DNS, so you can write your own backend."

"vm.connect(port) reaches a TCP server, so it needs no network"

"the host name only goes into the Host header, so vm.fetch("http://localhost/") reaches a dev server."

"/dev/shm exists once the guest's init has mounted it, so wait for the guest before create()"

"Node has no WebGL, so gl is ignored with a log line."

"Node has no WebGPU, so vk is ignored with a log line"

"There is no guest agent, so you drive the guest"

"stop() doesn't shut the guest down cleanly, so prefer poweroff"

"Types ship as .d.mts, so a Node-only TypeScript project needs skipLibCheck"

"The JavaScript SDK and page are MIT, so you can embed them anywhere."

"The npm package ships a Linux kernel (GPL-2.0) with a small base system, so it is MIT AND GPL-2.0-only"

reply

	
	
pipes 13 hours ago | parent | next [–]

Unfortunately more and more YouTube scripts seem to be written in the same AI style. It's really annoying and distracting.

reply

	
	
aktenlage 13 hours ago | parent | prev | next [–]

So what?

reply

	
	
jonenst 13 hours ago | root | parent | next [–]

Projects speak like this, so readers get annoyed. This generates a lot of frustration, so even good projects are rejected. Worst of all, the day to day experience is terrible, so people stop being curious and reading the explanations.

You get the idea...

reply

	
	
aktenlage 11 hours ago | root | parent | next [–]

You are annoyed that developers of a free (here GPL+MIT) software, despite whipping up a great project, didn't generate a pleasantly readable documentation. I find your sentiment totally understandable, and wish it was otherwise, too. On the other hand, posting such an elaborate complaint here, with a list of cites strikes me as entitled critique. With it, you place the burden on the developer. Meanwhile - if you are actually curious - you could use an LLM yourself, to rewrite it to whatever style you like without effort (except prompting it to use the style you want to have) to greatly reduce 95% of what you are complaining about.

reply

	
	
skydhash 10 hours ago | root | parent | next [–]

Because sharing a project is about sharing the idea of how it’s done. And when you want to learn that and you encounter the sloppiness, it felt like the dev is not interested in sharing knowledge and just want to show what has been built.

Also for me, great thing is shared in both form and information. If not, it’s merely a curiosity.

reply

	
	
aktenlage 9 hours ago | root | parent | next [–]

> sharing a project is about sharing the idea of how it’s done

That's one specific reason.

> The dev (...) just want to show what has been built.

That's another legitimate reason.

reply

	
	
skydhash 8 hours ago | root | parent | next [–]

They're both valid. And the latter one is usually how art pieces showcase are usually done and tech exposition. But if you go and share the code as well, be ready for critiques, especially when it's not fit for human consumption.

You can be a great painter, but you can't expect people to refrain commenting is your workplace (which you made open to visitors) is a wreck.

reply

	
	
aktenlage 4 hours ago | root | parent | next [–]

> You can be a great painter, but you can't expect people to refrain commenting is your workplace (which you made open to visitors) is a wreck

Fair enough, but if someone went into Jackson Pollocks workplace, because it's open house day, and loudly complains that they don't like how he generates the titles for his work, or that he doesn't provide explanations, I think "so what" is a fitting reaction from other visitors.

reply

	
	
skydhash 58 minutes ago | root | parent | next [–]

lack of documentation is never a problem with those projects. It’s the sloppiness of it that is difficult to endure.

reply

	
	
jonenst 5 hours ago | root | parent | prev | next [–]

I didn't mean to sound entitled sorry. Maybe the next generation of llms trained from scraping the internet will incorporate a part of my comment to improve their style ? However solving an llm problem by using more llms doesn't sound right.

reply

	
	
greggoB 13 hours ago | root | parent | prev | next [–]

If you have an issue with the parent comment, perhaps you'd consider expanding on what exactly it is, rather than just dumping a sarcastic dismissive?

They're obviously saying it is unnecessary and distracting. This is a widely cited contemporary sentiment. If you're bored at hearing so, that's the point.

reply

	
	
aktenlage 11 hours ago | root | parent | next [–]

Ok, fair enough. If you are interested, I've now answered without sarcasm to his answer to my comment.

reply

	
	
yieldcrv 16 hours ago | prev [–]

woah, taxiing on the tarmac and this just loaded in my phone browser in a couple hundred milliseconds

reply

	
	
rzzzt 13 hours ago | parent [–]

Who let a taxi drive on the tarmac? Watch out for planes.

reply

Guidelines | FAQ | Lists | API | Security | Legal | Apply to YC | Contact

Search:
