# Gmail "Send as" ends January 2027 | Hacker News

Hacker Newsnew | past | comments | ask | show | jobs | submit	login

	
	Gmail "Send as" ends January 2027 (emailfa.st)
	565 points by tombakerbuilds 1 day ago | past | favorite | 303 comments
	

	
 help

	
	
ande-mnoc 1 day ago | next [–]

If you don't want to read this LLM generated prose, this is the official announcement post: https://support.google.com/mail/answer/17101213.

> Starting January 2027: Send emails from third-party email address support ends: The “Send as” feature allows you to send emails from a different address you own, such as work aliases or non-Gmail accounts. You will no longer be able to send mail from third-party email accounts in Gmail on the web or in the Gmail mobile apps. Gmail-to-Gmail aliases and Google Workspace “Send as” functionality is not affected.

reply

	
	
AntiqueFig 1 day ago | parent | next [–]

> Check mail from other accounts: Gmail will no longer fetch emails from third-party accounts into your Gmail account with POP.

Oh wow apparently it's not only the send as functionality, but also fetching emails from other addresses won't work anymore :/

reply

	
	
ento 16 hours ago | root | parent | next [–]

I'm right in the process of setting up mbsync + notmuch to move away from using Gmail as my email client. Talk about timing!

mbsync: https://isync.sourceforge.io/mbsync.html

notmuch: https://notmuchmail.org/

reply

	
	
deadbunny 1 day ago | root | parent | prev | next [–]

You can still fetch over IMAP

reply

	
	
ritzaco 1 day ago | root | parent | next [–]

you can fetch mail to sent to your @gmail.com address over IMAP, e.g. to see it in a local thunderbird or outlook client

I don't think you can fetch your @example.com email *into your Gmail* inbox over IMAP, which is something many people including me were doing

reply

	
	
riobard 4 hours ago | root | parent | prev | next [–]

Gmail web never supported anything other than POP to fetch mails from 3rd-party accounts.

reply

	
	
jeffbee 1 day ago | root | parent | prev | next [–]

Are you sure? I thought that was never even launched to the public, or it was un-launched a long time ago. The current UI only offers POP and their help docs for this change say: The option to "Check mail from other accounts" will no longer be available.

That is an expansive statement, not specific to POP vs. IMAP.

reply

	
	
deadbunny 1 day ago | root | parent | next [–]

Yes, only POP is mentioned.

https://support.google.com/mail/answer/16604719?hl=en

And explicitly states IMAP will still work:

> Add your account in the Gmail app (mobile): You can continue to read and send emails from your other account in the Gmail app for Android, iPhone, and iPad, which uses a standard IMAP connection.

reply

	
	
mjg59 23 hours ago | root | parent | next [–]

The gmail app can still access other accounts over IMAP, but that mail won't be imported into your gmail account or available via the web UI. The functionality that's going away is gmail itself connecting to another account via POP, downloading the mail, and importing it directly into your gmail inbox where it's then visible via the web or via any other app as well.

reply

	
	
jeffbee 23 hours ago | root | parent | next [–]

Because Gmail presents an IMAP interface, the easiest way to put mail from one account to another is with any IMAP sync tool. I don't see why Gmail itself needs to be that tool.

reply

	
	
mcspiff 23 hours ago | root | parent | next [–]

POP import basically gave me a nice, single unified search index across both accounts _and_ machines. It's not the end of the world, and I'll probably replicate it myself with another tool but it did work great for the "I can search all my emails ever from anywhere I have Gmail" functionality

reply

	
	
load-bearing 13 hours ago | root | parent | next [–]

You can still do that by syncing email with something like mbsync, which is what gp explained. IMAP has all the necessary functionally and can download email from one account and upload it into another. Stick mbsync or one of its friends onto a tiny VPS, set it to sync every few minutes, and you'll get basically the same thing. mbsync can also maintain an additional offline copy in a local mailbox, or in another email account (or several of them), so you're actually upgrading from Google's crap.

reply

	
	
mubumbe2 9 hours ago | root | parent | prev | next [–]

No

reply

	
	
mey 1 day ago | root | parent | prev | next [–]

So essentially you can't use "Gmail" as a general email client. Which makes Googlebook(s) (not Google Books) even more useless since they don't really have a built in option for non-Gmail backed email.

reply

	
	
StilesCrisis 1 day ago | root | parent | next [–]

They work fine with any email host that has a web interface. Gmail isn't privileged, in fact (AFAIK), it's just a web interface there too.

reply

	
	
vel0city 1 day ago | root | parent | next [–]

Googlebooks are closer to Android than Chromebooks were. I think they've got a full Google Mail app, like you might get on an Android phone.

reply

	
	
jeroenhd 9 hours ago | root | parent | next [–]

Do they not reuse the normal Android app? Because that supports IMAP/POP3/ActiveSync just fine.

reply

	
	
my123 8 hours ago | root | parent | next [–]

They don’t. Gmail and Google Docs apps are essentially blocked and redirect to the web version

reply

	
	
brewdad 23 hours ago | root | parent | prev | next [–]

Right but you can still use a browser. Most email providers at least offer a roundcube instance that can be accessed from Chrome.

reply

	
	
vel0city 22 hours ago | root | parent | next [–]

I totally agree with that and think the argument Googlebooks are somehow useless because they don't ship with a general email client to be an overly extreme take.

It's still generally true that they don't by default ship with an email client. Whether most users really care or not is another question entirely.

reply

	
	
hamonrxe 12 hours ago | root | parent | next [–]

Cloudflare 1.1.1.1

reply

	
	
unsloppable 9 hours ago | root | parent | prev | next [–]

Are we just going to ignore this massive cope?

reply

	
	
makeitdouble 21 hours ago | root | parent | prev | next [–]

Does anything stop you from installing an email client on a Googlebook ?

reply

	
	
ie6rulez 14 hours ago | root | parent | next [–]

To not be able to use the bundled email client stops a lot of people, yes.

It has even been determined that bundling some apps with the os is ILLEGAL.

reply

	
	
makeitdouble 5 hours ago | root | parent | next [–]

We're talking about people relying on the "send as" feature and potentially routing external emails through gmail. Those are not the people freaking at touching the default settings or afraid of configuring an email client.

reply

	
	
ivanmontillam 1 day ago | root | parent | prev | next [–]

I assume Googlebooks can have other OSes like other Linux distros, right? I might be wrong, never owned a Googlebook or Chromebook.

reply

	
	
pjmlp 1 day ago | root | parent | next [–]

The Linux distro only as the Android version of WSL.

https://support.google.com/googlebook/answer/18119222?hl=en

Anything else, is hardly any different from trying to put Linux distro into a PC bought with Windows.

reply

	
	
gambiting 1 day ago | root | parent | prev | next [–]

They are like phones in that they have a locked bootloader and you can't install Linux on them easily. And most of them can't have it unlocked so no, you can't put any other operating system on them.

reply

	
	
solyin 22 hours ago | root | parent | next [–]

With the rise of AI though, you can customize Depthcharge and then install, like, Debian Linux on one with some amount of fussing. Not for everyone, but less out of reach than it used to be.

reply

	
	
alpaca128 9 hours ago | root | parent | next [–]

It might be possible but is still unacceptable at the price range of at least the Googlebooks I've seen. At that point I might as well just buy a Macbook Air or Windows laptop.

reply

	
	
gambiting 9 hours ago | root | parent | next [–]

>>I might as well just buy a Macbook Air

Just fyi - on the M series MacBooks installing Linux is also a pain in the ass with some hardware features still not working fully. So it's not exactly an improvement over a Googlebook _in that respect_

reply

	
	
drnick1 21 hours ago | root | parent | prev | next [–]

Android is Linux, so in principle it can be adapted to run any Linux program. The main issue is that the userspace is quite different. Nevertheless with enough effort/tokens, you can get ordinary Linux programs compiled against glibc to run using proot and other compositor hacks.

reply

	
	
fluidcruft 18 hours ago | root | parent | prev | next [–]

Googlebooks are stillborn anyway. Nobody cares.

reply

	
	
LambdaComplex 23 hours ago | root | parent | prev | next [–]

I wasn't familiar with "Googlebooks," so I Googled it. The first thing I see:

>The first laptop designed for Gemini Intelligence

Sounds pretty useless already.

reply

	
	
antod 20 hours ago | root | parent | next [–]

I hadn't heard of them either and read it as Gobblegook as I was skimming down the page.

reply

	
	
esskay 4 hours ago | root | parent | prev | next [–]

Who on earth is buying a Google book? (sidenote: awful name, had never even heard of them, and googling it took me to the google books search, even their own damn search engine didnt surface them until position 9)

reply

	
	
solyin 1 day ago | root | parent | prev | next [–]

They want you to pay for Google Workspace instead.

reply

	
	
varispeed 1 day ago | root | parent | next [–]

Isn't Google Workspace crippled? Like you cannot use many Google features with it - it doesn't even let you pay for them?

reply

	
	
caturopath 20 hours ago | root | parent | next [–]

A lot of these have been fixed over the years. If you're still seeing them locked out, there's a chance it's your deployment's settings.

reply

	
	
motionlessveloc 1 day ago | root | parent | prev | next [–]

What are you referring to?

Workspace is just Google's office suite (Docs, Sheets, etc). The main premium feature you need to pay for is using your own domain, so you can do user management etc.

reply

	
	
Shish2k 2 hours ago | root | parent | next [–]

I bought workspace to give my family email accounts with a custom domain, and now none of us can use fitbits since they deprecated Fitbit accounts, and only vanilla personal Google accounts can use Google health...

reply

	
	
jeromegv 23 hours ago | root | parent | prev | next [–]

Lots of feature to workspace are gatekeeped out.

reply

	
	
vel0city 1 day ago | root | parent | prev | next [–]

There's lots of little things here and there which are often delayed to Workspace. It's not entirely uncommon to stub your toe trying to use the regular commerical features of Google and have something just not work as expected.

reply

	
	
varispeed 1 day ago | root | parent | prev | next [–]

Wanted to play with Neon and it tells me to use Personal account.

reply

	
	
josteink 23 hours ago | root | parent | prev | next [–]

Family sharing is one thing they simply don’t allow.

Setting up a workspace for my family seemed obvious to me, but I guess to Google it does not.

reply

	
	
ssl-3 23 hours ago | root | parent | prev | next [–]

It looks like it hits Google Workspace users in about the same way as it relates to email addresses that are hosted elsewhere:

> You can continue to use "Send as" for any Google-hosted identities, including other Gmail addresses or aliases associated with your Google Workspace account. The discontinuation will not impact these addresses, which only applies to third-party, non-Google email accounts.

(As a user of Google Workspace (and every preceding name it has ever had) since 2006, I am not surprised.)

reply

	
	
ajross 19 hours ago | root | parent | prev | next [–]

> So essentially you can't use "Gmail" as a general email client.

That's exactly right. GMail is a service, not a "client". It's not like Thunderbird where a foundation hands you software you can run on your own machines. Maintaining GMail costs money to run and Google isn't interested in supporting people who want the free hosting and backups and SRE engineering who aren't themselves part of the ecosystem. The biggest reason being that this demographic is exactly what the (paid) Google Workspace product is aimed at.

It's not like users who want this don't have a solution. People are mad because they can't get it for free anymore.

> Which makes Googlebook(s) (not Google Books) even more useless since they don't really have a built in option for non-Gmail backed email.

I don't follow this bit? Every cloud email service works in a browser as a first class UI, and even the weirdest use cases have an Android app available already.

reply

	
	
jsnell 18 hours ago | root | parent | next [–]

> who aren't themselves part of the ecosystem

The features being removed have very little to do with how much you engage with the ecosystem. There's literally no value to Google from me using a @gmail.com address instead of the @example.com address in outgoing emails. But there is hundreds of dollars each year in direct revenue from having me continue using their services. (I pay for consumer subscriptions, buy Pixels, buy some of their smart home stuff, buy both apps and books from Play).

Obviously I won't stop paying for YouTube Premium due to this, or immediately switch to an iPhone. But if I end up migrating from Gmail due to this, it will make their ecosystem as a whole less useful and less sticky, and affect decisions in the future.

> It's not like users who want this don't have a solution. People are mad because they can't get it for free anymore.

You mean Workspace? It's not the same thing at all. You need to own the entire domain, for one. There also isn't a consumer Google account -> Workspace account migration path at all. If you create a Workspace domain while there are consumer Gaia accounts for that same name around, those consumer accounts will turn into shadow accounts and you'll have to create new accounts of the same name with none of the data.

If the problem was money, they could have tied this to a Google One subscription. (And yes, the amount of incremental revenue from those subs would not move the needle, but that just demonstrates why this isn't about Google wanting to get paid and kicking out the freeloaders.)

reply

	
	
ajross 18 hours ago | root | parent | next [–]

> There's literally no value to Google from me using a @gmail.com address instead of the @example.com address in outgoing emails.

Uh, yes there is. You aren't incentivized to pay them $7 a month for a Workspace domain. You say it's "not the same", but obviously it's close enough to be in very clear competition.

Your specific complaints[1] seem valid enough, but again the fact that there's no product match for your particular use case is a very poor argument that Google should be obligated to provide it to you for free. Again, running GMail costs money, it's not like Thunderbird.

[1] Yet more evidence that you very clearly see real value in this service and should probably be willing to pay for it and not try to claim there is "no value to Google" in it.

reply

	
	
jsnell 17 hours ago | root | parent | next [–]

I did not say that Google should provide this for free. I said the opposite, in fact.

> > If the problem was money, they could have tied this to a Google One subscription.

I would totally pay for Google One if they added this as part of the package. I won't pay for Workspace, because it doesn't solve the same problems.

They won't tie this to Google One, because this has nothing to do with them wanting the tiny amount of revenue from turning these users into subscribers for anything. Doesn't really matter if it's Workspace or Google One. That you think so makes it clear you understand nothing about decision making or systems at Google.

Google did actually have a special account type for exactly this: converting a consumer account to a single-user workspace accounts with no admin. It's a pretty deep cut (so don't feel too bad that you didn't know about this), and all around miserable. Tiny usage numbers, obviously tiny revenue, but causing no end of maintenance headaches since a core assumption for Workspace accounts was that an admin could always fix things, and that no longer held. I assure you, Google does not care about this revenue.

> not try to claim there is "no value to Google" in it.

That was in response to your original argument that this was about the users being "part of the ecosystem". The email address part really has no value to Google. The ecosystem value is elsewhere, and vast. (I say original argument, because it looks like you've now pivoted to it being about $7/month for Workspace.)

reply

	
	
ajross 17 hours ago | root | parent | next [–]

> I would totally pay for Google One if they added this as part of the package. I won't pay for Workspace,

And I can only repeat: if your only complaint is one of product fit, well... don't expect many of us to care? I mean, you're weird and have weird requirements. And that's fine! I do too (though I pay for Workspace after decades of hosting my own domain, FWIW). But people with weird requirements have to make tradeoffs because we can't find vendors to sell them the oddball stuff we want.

reply

	
	
jsnell 16 hours ago | root | parent | next [–]

I think you're missing my point. I'm not posting to demand that Google do something different, or trying to rouse up a mob (I'll bring the torches but somebody else has to bring the pitchforks). These replies are purely because somebody is wrong on the Internet.

You made two claims: first that Google was doing this due to freeloading users who are "not part of the ecosystem" and later that it was about getting $7/month from migrating these users to Workspace. You're wrong about both of those, and strangely unwilling to engage with that discussion but rather accusing me of demanding free stuff and being weird.

Now, if you've abandoned both of those claims and pivoted to something more like "Google doesn't have to sell you this product", there's not any disagreement left.

reply

	
	
dotancohen 23 hours ago | parent | prev | next [–]

I use Gmail with a custom domain, and receive mail to thousands of @mydomain.com addresses via catchall. I send mail via AWS SES over SMTP to send FROM these addresses, as the Gmail SMTP server won't allow FROM to be anything other than the main account name.

This may be an option for some people. SES, and AWS in general, have been very good to me and quite inexpensive.

reply

	
	
saimiam 22 hours ago | root | parent | next [–]

what SMTP client do you use to send emails via SES? I currently use the same setup as you to receive emails but use Gmail to compose and dispatch emails to SES. Guessing this won't work after January.

reply

	
	
dotancohen 16 hours ago | root | parent | next [–]

I use Thunderbird. IMAP to Gmail, SMTP to SES.

reply

	
	
relistan 12 hours ago | root | parent | prev | next [–]

Doesn’t this rely on part of the “Send mail as” feature? I understood from the announcement that this support is going away.

reply

	
	
dotancohen 8 hours ago | root | parent | next [–]

Google servers aren't the ones sending the mail.

But if I'm wrong in my interpretation of the range of this change, I'd love to be corrected now.

reply

	
	
binsquare 16 hours ago | parent | prev | next [–]

Pretty interesting that the llm prose is so persistent despite it being the primary complaints throughout the rise of ai

reply

	
	
sva_ 22 hours ago | parent | prev | next [–]

Discussion: https://news.ycombinator.com/item?id=49565693

reply

	
	
LtWorf 20 hours ago | parent | prev | next [–]

It's already broken so might as well remove the UI for it. If you use it to send something to another gmail address, gmail will reject it.

reply

	
	
penr0se 1 day ago | parent | prev | next [–]

Thanks

reply

	
	
Onavo 1 day ago | parent | prev | next [–]

So they are basically trying to push more people to upgrade to Google Workspace? More people would if they made it cheaper like $1 per month similar to the lowest iCloud tier.

reply

	
	
blfr 1 day ago | root | parent | next [–]

Maybe but Google Workspace accounts also lose these features, in particular POP3 pulling. So it's more that they stop being an email client.

reply

	
	
londons_explore 1 day ago | root | parent | next [–]

My guess is security+maintainability is the reason.

POP has never been properly secure (even the secure version didn't usually check certificates), is vulnerable to credential stuffing since it doesn't support 2FA.

"Send as" is also a spam vector in a bunch of ways

And finally the codebase for that feature has to be 10+ years old, and probably nobody dares touch it anymore.

Since it talks bare TCP over the internet, there is a potential exploit route (malicious server sends back malformed responses), and TCP generally is a bit of a pain from distributed web services - you probably want your own app servers specifically for this, plus outbound loadbalancers, NAT, etc in n+2 availability zones.

reply

	
	
Lamprey 17 hours ago | root | parent | next [–]

IMAP doesn't support 2FA either. Neither does SMTP. Many email services claim to offer 2FA, but the second factor is only required for login to their webmail service. To successfully send or receive email from a client, 2FA has to be bypassed with an app-specific password. The app-specific password is single factor, and anyone who obtains it (or a device that is already logged in to your email) has access to your email account.

There's no true 2FA available for email currently unless IMAP, POP, and SMTP are completely disabled for the email account.

(Anyway, if Google cared about spam vectors, you'd think they'd do something about the firebase spam problem.)

reply

	
	
Kaliboy 11 hours ago | root | parent | next [–]

Do you happen to know if JMAP supports 2FA?

reply

	
	
londons_explore 11 hours ago | root | parent | next [–]

It does not

reply

	
	
zappb 21 hours ago | root | parent | prev | next [–]

Maintainability is an invalid excuse in the days of agentic coding.

reply

	
	
Onavo 21 hours ago | root | parent | prev | next [–]

Do they still support IMAP? POP removal is less of an issue if they keep IMAP or even JMAP.

reply

	
	
ritzaco 1 day ago | root | parent | prev | next [–]

A lot (some?) people use free gmail with a custom domain like me@exmaple.com. Gmail the web app is the client, but from clients perspective they are communicating with a professional company with a custom domain.

I think it is partly true that Google would prefer that these one-man businesses pay $7/month for workspace rather but I doubt that this really their motivation here. Probably more like that this bit of free gmail has substantially higher maintenance costs than the rest a few people paying a few dollars a month for extra storage just because of this feature doesn't justify the IT time to keep it running

reply

	
	
partiallypro 1 day ago | root | parent | prev | next [–]

Also you can't apply your personal account which may have been there for 20+ years to the Google Workspace. You have to do a full migration. So everything connected to it. My personal Gmail and private domain were the same inbox, now that's basically impossible on Gmail.

Google of course didn't think about any of this, because they never do. They also only gave 1 month to figure it out.

reply

	
	
losvedir 7 hours ago | root | parent | next [–]

I think Workspace still works here, if you use it in the same way you're using whatever you're doing now, since there's a workspace exception on the "send as" depreciation notice.

That is, don't migrate into workspace, just set up a workspace account and forward its email into personal Gmail, and "send as" it.

reply

	
	
losvedir 3 hours ago | root | parent | next [–]

I just finished setting it up like this for myself. It seems to work: I'm receiving emails to the workspace and forwarding them to my personal account, and "sending as" the custom domain from within my personal.

I believe this should keep working past Jan 1, but I guess we'll see.

reply

	
	
fpoling 23 hours ago | root | parent | prev | next [–]

It is like 5 months as Google updated their support pages with that in July and it was reported elsewhere.

reply

	
	
conradfr 13 hours ago | root | parent | next [–]

Given that Google knows which accounts use the feature, why not notify people directly?

reply

	
	
partiallypro 2 hours ago | root | parent | prev | next [–]

I've been doing it for 20 years and this is the first time I've read about it, and I read tech news every day. What does that tell you about Google? They could literally see in the accounts which are connected to external POP/IMAP/SMTP with a custom domain and they have never sent anything.

reply

	
	
arccy 12 hours ago | root | parent | prev | next [–]

Apparently there's a Google Workspace Individual now where the custom domain is optional

reply

	
	
apples_oranges 1 day ago | parent | prev | next [–]

* summarise

reply

	
	
Jach 21 hours ago | prev | next [–]

From my welcome email over 20 years ago: "So go ahead and give it a try. In the meantime, we'll keep working on making Gmail the best email service around. Thanks for joining us for the ride. We hope you'll enjoy Google's approach to email."

How the mighty have fallen... I was hoping they'd walk back from this change but alas. I can't believe I'll finally be setting up Thunderbird and using a non-web-mail client for the first time in decades. At least I don't need the send-as feature often; my setup is like others where I have catch-alls on domains and only occasionally need to reply from one of those aliases and that goes through an AWS SES SMTP server.

reply

	
	
Fordec 14 hours ago | parent | next [–]

Gmail is falling. Search is consuming itself. Youtube is now primarily for the children of parents with a subscription while the cultural center has gone to TikTok. What is Androids killer feature over Iphone these days anymore? All the ink has already been spilled about Reader. They're even a runner up AI company where the killer feature this week is that Neon can be used as an auditor against the more successful models that can abuse their market position due to their strength.

Google are this decades IBM, holding on by sheer momentum. They do TPUs well, but if that's it they're what, a Neocloud? I know I'm being a tad hyperbolic here, but it is very very hard to find anything at all I'm excited about under the Google brand any more. I'm not even angry at them anymore, because anger would mean I care about them steering out of this spiral.

reply

	
	
hobo123 10 hours ago | root | parent | next [–]

Not sure what you mean with Tiktok "cultural center". Maybe the young crowd posts their meaningless half minute video clips elsewhere now, but there are tons of great channels about everything on YouTube. It's an absolute treasure. It also has great clients available, like Newpipe or Pipepipe on Android.

reply

	
	
whatisthiseven 9 hours ago | root | parent | next [–]

I pay for YouTube and have many creators I follow that I check for new content daily. Lots of long video essays, short entertainment content, etc.

I also watch TikTok each day.

Tiktok is very definitely the cultural center. So much of what happens on TikTok makes it to other platforms and the news. Kids can more easily upload and edit on TikTok in a way that is just not as easy on YouTube.

So many memes, phrases, and music gets its start or meteoric rise on TikTok. Young people just don't watch YouTube like we used to 10 years ago. Their preferred platform is TikTok. YouTube still earns credit for a large center of culture, just not the center.

And a lot of the zeitgeist of the day is going to be where the young are.

reply

	
	
paganel 9 hours ago | root | parent | prev | next [–]

> Maybe the young crowd posts

That "young crowd" forms the center of cultural relevancy, it has been the case since the 1960s.

> but there are tons of great channels about everything on YouTube.

Stuff that might only be of interest to boomers or X-ers (I'm an X-er myself), the very antithesis of cultural relevance nowadays.

reply

	
	
ItsYan 11 hours ago | root | parent | prev | next [–]

>What is Androids killer feature over Iphone these days anymore?

I can buy a useful Android for 100 Euro.

reply

	
	
hobo123 10 hours ago | root | parent | next [–]

Yeah, and a used high end Android is likely a lot better and more fun than a new cheapo one (I bet a Galaxy S10 would be in that price range by now). You can also get a used iPhone for $100 if you need to, and they're still good devices.

reply

	
	
yomismoaqui 10 hours ago | root | parent | prev | next [–]

And a nice one for 500.

reply

	
	
Centigonal 5 hours ago | root | parent | prev | next [–]

> What is Androids killer feature over Iphone these days anymore?

I'm considering switching from android to iPhone, and I'm finding that Google Assistant and GBoard are features I'd have a very hard time doing without.

reply

	
	
jeduardo 22 minutes ago | root | parent | next [–]

Gboard is available on iOS and works decent enough. Some restrictions on the amount of concurrent languages that can be enabled (2), placement of the comma key (not visible by default, even on other keyboards like Gboard and SwiftKey), and the fact that apple doesn’t let custom keyboards be used for credential input can be annoying.

However, I made the switch some time ago, people told me I’d get used to using the Apple keyboard, and that I did. Nowadays I barely notice and even find the local completion helpful enough (I think it comes with Apple Intelligence).

Can’t say much about Google Assistant as I never used it much. There’s Siri AI now but I can’t get myself talking to my phone.

Is there any specific reason why you’re considering changing? In my case it was the fact that my high end Pixel started having a random hardware problem that made it unusable. Don’t wanna go through that again and as much as I wanted to go full GrapheneOS, too many things require you to joint either walled garden. And garden by garden, Apple looks like they’re less interested to farm my info for money than Google.

reply

	
	
abustamam 4 hours ago | root | parent | prev | next [–]

As an android user (galaxy) what do you like about GA and Gboard? I don't personally use them

reply

	
	
tester756 5 hours ago | root | parent | prev | next [–]

Maps are great, Gmail is good, Docs are good

reply

	
	
broodbucket 10 hours ago | root | parent | prev | next [–]

>What is Androids killer feature over Iphone these days anymore

Being the most used mobile operating system worldwide by a huge factor?

reply

	
	
bonoboTP 9 hours ago | root | parent | prev | next [–]

What are they? What they've always been: an advertisement broker. That has always been the biggest proportion of their revenue.

reply

	
	
aceazzameen 16 hours ago | parent | prev | next [–]

It sucks seeing this happen to every tech company lately. But this decision will hurt Google more than it will hurt me. I've never used my Gmail address for anything and only ever used it as a convenient client. Google's going to miss out on all that free data I gave them these past 20 years. Thanks for finally pushing me in the right direction? No more ads or Gemini nonsense will be nice. To Thunderbird I go!

reply

	
	
mwt 15 hours ago | root | parent | next [–]

> I've never used my Gmail address for anything

Safe to say you're in a tiny minority of the market

reply

	
	
troyvit 5 hours ago | parent | prev | next [–]

Don't leave! You can still burn a few grams of coal by asking it to help you choose between 'toward' and 'towards' in your next email. Isn't that more what you wanted anyway?

reply

	
	
jsnell 23 hours ago | prev | next [–]

The third-party account support must have been a huge pain, but what's strange here is the timing.

Making and maintaining software has never been cheaper. Keeping users in your ecosystem has never been more valuable. So why do something that will make tens of millions of users consider switching ecosystems now of all times?

I thought nothing could move me off Gmail at this point, but having to send mail from the Gmail address is untenable. A workspace domain isn't an option either.

Like, is delivery sans-DKIM about to become impossible or something?

reply

	
	
pavon 9 hours ago | parent | next [–]

Is DKIM applicable here? I thought the "Send as" feature was essentially Gmail acting as a normal email client. For example, if sending as alice@example.com to bob@example.net it would post the email to example.com via SMTP authenticating using alice's password at example.com. Then example.com would add DMARC/DKIM/SPDF headers and send it to bob@example.net.

reply

	
	
e12e 8 hours ago | root | parent | next [–]

No, you have had to add Gmail to your dkim - and send via Gmail SMTP (obviously - the Gmail web client can't connect over SMTP).

reply

	
	
tempestn 2 hours ago | root | parent | next [–]

No you don't. You can/could add your own SMTP server to send as.

reply

	
	
bawolff 22 hours ago | parent | prev | next [–]

> Like, is delivery sans-DKIM about to become impossible or something?

I think its been practically impossible for quite a while now.

reply

	
	
jsnell 22 hours ago | root | parent | next [–]

I mean, that's the thing. It hasn't been impossible for Gmail even to this point. At least I haven't had any issues with email delivery from Gmail with a third-party address.

reply

	
	
cocoafleck 19 hours ago | root | parent | next [–]

I was starting to see mail delivery issues for a relative (who I originally helped set up with this feature) to their contacts. I therefore turned it off for them recently.

reply

	
	
bawolff 18 hours ago | root | parent | prev | next [–]

Probably depends on how the third party address is configured. e.g. is google in its spf records.

reply

	
	
yawnxyz 23 hours ago | parent | prev | next [–]

could be because of rising spam and cybersecurity pains

reply

	
	
devin 23 hours ago | root | parent | next [–]

This was my initial thought. I suspect it’s part of the decision.

reply

	
	
xyst 22 hours ago | root | parent | prev | next [–]

translation from corporate-ese: we laid off most of the team managing this service so we are now using our massive influence over email to start pulling features.

reply

	
	
vlovich123 22 hours ago | parent | prev | next [–]

I suspect the issue is less support and more that people could use an emulated version of Gmail workspaces by combining with cloudflare’s email service.

reply

	
	
F7F7F7 19 hours ago | root | parent | next [–]

This has little to do with support or emulation and much more to do with consolidation.

reply

	
	
dataflow 20 hours ago | parent | prev | next [–]

> why do something that will make tens of millions of users consider switching

If I had to guess, it's because either that number is lower, or the number of users who would actually switch is too small to matter.

reply

	
	
redml 12 hours ago | parent | prev | next [–]

to me it says they can't grow. they're riding off of momentum from products released decades ago, and they're degrading them since nothing they launch sticks, which is on them for poor support.

reply

	
	
cma 6 hours ago | parent | prev | next [–]

> Making and maintaining software has never been cheaper. Keeping users in your ecosystem has never been more valuable. So why do something that will make tens of millions of users consider switching ecosystems now of all times?

Because they want only their AI to be able to interact with Google properties to use their ecosystem to tip the scales in the competition. Same reason Meta wants to open a commerce network within a Muse walled garden only, and why reddit and x more heavily locked down browsing without an account after chatgpt. In reddit's case they don't have an AI product but are hoping to sell to those that do.

reply

	
	
BatchJob 23 hours ago | parent | prev | next [–]

THats a good question, but also, the 3rd party support was pretty ugly and weak. It never was a serious feature, why anyone would use it these days is really a question of perhaps their lack of knowledge.

But I think we are entering into an age of distrust of everything and I could see that feature being abused. Maybe google just wants serious email users ot pack up and do it right somewhere its actually supported correctly.

reply

	
	
timwis 9 hours ago | prev | next [–]

For what it's worth, I switched from Gmail to Fastmail years ago and Fastmail has been great. Nice web interface, all the features you'd want, easy to integrate with modern standards. The only thing I miss is Gmail's sorting into 'promotions'/'updates'/'forums' etc. But the independence has been worth it.

reply

	
	
davidee 4 hours ago | parent | next [–]

Another vote for fastmail; I was at rackspace, went to proton mail (lasted less than a year because of the way they handle aliases - very much related to this thread - more below) and ended up at Fastmail.

Very happy with it. So much so - we’re slowly moving our business email there.

On proton mail: a wild decision that if you disable an alias (you can only send from x number of aliases for your own domain) that alias is BLOCKED from receiving.

Even if you have a catchall domain setup.

What a wild decision.

Why so many aliases? I often sign up as the tool/product/site that wants an email address: hackernews@mydomain.xyz. Occasionally I need to interact with someone or something using those email addresses. But limiting me to 10 is insane. Blocking them when I disable the alias as a send-from is just stupid.

Thankfully Fastmail has no such nonsense.

reply

	
	
wry_xy 1 day ago | prev | next [–]

Has anyone else like me been pairing free Cloudflare email forwarding with Gmail's "send as"? I'm still not settled on what I'm moving to. Curious to hear everyone else's choice.

Edit: Free options only. If I'm paying, I'll just self-host again.

reply

	
	
rao-v 15 hours ago | parent | next [–]

+1 This was great to maintain tiny low traffic hobbyist domains from your main gmail and it absolutely sucks that they are breaking this.

Would love to see Cloudflare come up with a simple solution for folks like us.

reply

	
	
anthonyIPH 23 hours ago | parent | prev | next [–]

Yes, I've been doing that paired with Brevo to "send as" my custom domains from Gmail. Looks like I will be seeking another solution as well.

reply

	
	
BSTRhino 18 hours ago | parent | prev | next [–]

I'm using the exact same setup, receiving through Cloudflare and sending via ZeptoMail. ZeptoMail is really cost-efficient because I'm already paying for it for all the other transactional emails that my server sends. I understand that people often have trouble self-hosting mail because they don't get trusted, so if there is a way to just self-host the mail storage part, while delegating the receiving/sending to Cloudflare/ZeptoMail, I would like to do that. Looks like the date is coming sooner than I would like, so I'll have to look into a solution soon.

reply

	
	
hackernud3s 23 hours ago | parent | prev | next [–]

Resend free tier is 100 per day, that's enough for me. Note that you can probably send through cloudflare's beta offering but I don't want to risk getting flagged by them.

reply

	
	
ashish-so 12 hours ago | parent | prev | next [–]

I've been working on exactly this problem; it's one of the reasons I started building imado (www.imado.cloud)

Free tier: 3 custom domains, 25 addresses per domain, 1 GB of storage, and up to 100 sent messages a day. There are no per-message costs; you only pay if you need more storage or domains ($10/year per pack). It replaces the Cloudflare forwarding + Gmail Send-as combo with a real mailbox on your domain, so sending is properly signed (DKIM) and doesn't show "on behalf of".

Happy to answer questions.

reply

	
	
codazoda 7 hours ago | root | parent | next [–]

I'm not sure I want to change my main domain to try this. Does it have an imado.cloud email address?

reply

	
	
ashish-so 6 hours ago | root | parent | next [–]

no, we only provide the emails on custom domains.

you can try it for your side projects. we also have email forwarding and web-hooks so you can forward emails to other sources, initially to try

reply

	
	
maratc 8 hours ago | parent | prev | next [–]

I'm already paying for iCloud so will probably move my domain there, dropping Gmail and Cloudflare.

reply

	
	
occz 23 hours ago | parent | prev | next [–]

I was on this setup, I went with making better use of the Proton subscription I already had. Migration was easy and it works well.

You can of course try self-hosting, but as I understand it, it's kind of a hassle.

reply

	
	
andai 20 hours ago | root | parent | next [–]

Self hosting email is not really practical these days from what I've been hearing. There was a post here a while back, the guy said people didn't get his emails half the time, they just kept getting blackholed.

https://news.ycombinator.com/item?id=32715437

This post gets into more practical details about what the options are:

https://vadosware.io/post/its-never-been-easier-or-harder-to...

reply

	
	
wry_xy 20 hours ago | root | parent | next [–]

I'll have to do more research to see what's changed in the past 7 years, but I used to host a public email alias service.

The issues I ran into with deliverability were the same you'd run into with any transactional email service. New domain; new or shared IP? You're gonna have a bad time.

I actually started with MailGun and then SendGrid and had deliverability improve when I switched to my own servers.

The main limitation was that cloud hosts block SMTP ports unless you request approval, but I never got rejections from any of my (4?) hosts.

reply

	
	
randallsquared 16 hours ago | root | parent | next [–]

Years ago, when I still ran my own mail server, lots of relatively big hosters wouldn't accept email from, in my case, DigitalOcean servers (Outlook was one that I couldn't send mail to, e.g.).

Five or seven years ago, I gave up on hosting a server myself and switched to AWS Workmail. That worked perfectly, but it's being taken offline in March. Now looking at Fastmail or Kagimail, since I already pay Kagi for search.

reply

	
	
microtonal 9 hours ago | root | parent | next [–]

I can wholeheartedly recommend Fastmail. I have used them for over 10 years no. Super-reliable, great webmail, standards support (IMAP, JMAP). The contribute to open source (Cyrus IMAP) and open standards (JMAP). The few times I corresponded with support (but that was ~10 years ago when whey introduced their new webmail interface), they responded very quickly.

My only minor criticism is that they are not a EU company (Australia, so five eyes). But yeah, e-mail is not really private anyway, so not a huge issue.

reply

	
	
wry_xy 15 hours ago | root | parent | prev | next [–]

Oh yeah Outlook was a black hole. But that's the same even with trustworthy transactional providers on established domains and dedicated IPs in my experience. It seems to be happy as a closed Microsoft ecosystem.

reply

	
	
JoshTriplett 12 hours ago | root | parent | prev | next [–]

Can highly recommend Fastmail. Has never given me the slightest trouble, using both mutt and their webmail client.

reply

	
	
stavros 1 day ago | parent | prev | next [–]

Fastmail handles all this amazingly and is faster, more featureful, and less icky than Gmail.

reply

	
	
mhandley 23 hours ago | root | parent | next [–]

Agreed - I've been a Fastmail customer with domains hosted there for maybe 15 years, and have only good things to say about them.

reply

	
	
wredcoll 21 hours ago | root | parent | next [–]

Lazy question, but when you add a custom domain to fastmail and then send email from it, how is your email accepted by other providers? Is it perceived as "legitimate" because a fastmail ip is actually doing the sending or what?

reply

	
	
TehShrike 20 hours ago | root | parent | next [–]

As part of the setup you'll set up MX and CNAME DNS records pointing at the appropriate Fastmail servers.

reply

	
	
VanTheBrand 20 hours ago | root | parent | prev | next [–]

Short answer, yes.

reply

	
	
fer 1 day ago | root | parent | prev | next [–]

Same, have a few domains there, redirects, send as Gmail included. Probably 15 years now. Once I raised a deliverability issue and had an actual human root cause it (and it was the other e-mail provider's fault).

reply

	
	
varispeed 1 day ago | root | parent | prev | next [–]

But their phishing and spam detection is weak. Though no complaints otherwise.

reply

	
	
stavros 23 hours ago | root | parent | next [–]

Yeah, that is true, unfortunately.

reply

	
	
tannertech 10 hours ago | parent | prev | next [–]

My plan b is to use cloudflare to forward all my addresses to 1 free address (proton up until recently) and something like smtp2go for outbound.

reply

	
	
Namidairo 19 hours ago | parent | prev | next [–]

Yes, but I was using smtp2go's free tier as outgoing as opposed to Google, as that would add the "on behalf of" to recipients.

I suppose I'll just have to switch to Thunderbird when composing email.

reply

	
	
yedapav 1 day ago | parent | prev | next [–]

take a look at purely mail, it's a paid service but extremely affordable

reply

	
	
ngruhn 1 day ago | root | parent | next [–]

I tried it but the first test email I sent landed in the spam folder.

reply

	
	
smithbob 20 hours ago | root | parent | next [–]

they recently bought an entire IP block, so once they roll that out and warm it up, it should be a lot better

reply

	
	
smithbob 20 hours ago | prev | next [–]

The "send as" feature didn't always work how people thought. The email is still sent/signed by your gmail. So outlook desktop app will say "name@example via bobsmith@gmail.com", leaking your gmail while you think it was never visible.

reply

	
	
dataflow 20 hours ago | parent | next [–]

I think that was only the case when the other account was Google's too (which I understand is what's not getting discontinued), not when it was an SMTP login to a third-party server.

reply

	
	
dataflow 2 hours ago | root | parent | next [–]

And to clarify, I think this occurs when the other account is Gmail. I'm not sure it can happen when it's a Google Workspace account.

reply

	
	
rocho 14 hours ago | parent | prev | next [–]

Do you have a reference or an example of the headers where this happens? I just tested sending from my personal Gmail using “Send as” with a Google Workspace address. The received message contains no personal Gmail address or Sender header, and DKIM authenticates against the Workspace domain. Could this depend on how “Send as” is configured?

reply

	
	
broadsidepicnic 1 hour ago | prev | next [–]

okay, i've been kicking the can forward for years with my google accos.

I think its time, I think I'm going to buy cheapest m365 and have my own tenant there, and move all my domains for emails to m365. While i hate MS, i apparently loathe google nowadays more. Which is something to say, as I really bought into their vision early 2000s.

reply

	
	
esond 27 minutes ago | parent | next [–]

If you’re willing to pay, why not use something you don’t hate?

Fastmail is great.

reply

	
	
christpetron 21 hours ago | prev | next [–]

Yep, it sucks. However, I’m extremely stubborn and didn’t want to give up using Gmail with my custom domains, so I built mailbridge.app to be a drop-in replacement for “send as” and “check mail from other accounts”. I’ve been really surprised at how many people relied on these Google features and want to keep the status quo, and are willing to pay for indie software to solve it.

reply

	
	
p808 21 hours ago | parent | next [–]

This is great. Please add transparent pricing info - would be great to know if it's in budget before investing the time in setup.

reply

	
	
jtrn 4 hours ago | prev | next [–]

Also, agents are not allowed to interact with Gmail through the API after February 1. So If you liked the ability to tell an agent to "Send that mail for me", you are in violation of TOS soon.

reply

	
	
heikkilevanto 1 day ago | prev | next [–]

Glad I moved out of Gmail as part of my degoogling project. Happy user of Fastmail, with my own domain.

reply

	
	
0x6c6f6c 3 hours ago | prev | next [–]

"Gmail-to-Gmail aliases and Google Workspace “Send as” functionality is not affected."

Critical detail from the Google announcement for those who thought this was really going to break work/family shared email use cases.

reply

	
	
ndr 5 hours ago | prev | next [–]

Fastmail has been great for me. 5 bucks a month and I have all my domains there with all possibly infinite catch-all@mydomain and reply-as-whatever@mydomain

In fact I use ad-hoc addresses for anything I register to, like service@arbitrarystr.mydomain and can easily track who's leaking my email address when I receive random spam.

And the UI makes it easy to reply-from that address too.

Much more user friendly than gmail for these things.

reply

	
	
gertrunde 1 day ago | prev | next [–]

I thought sending out from gmail for custom domains has been problematic for while now?

I have family with custom domains that forwards into gmail that all broke some months ago, and had to route out via a separate SMTP service that would layer on dkim etc.

reply

	
	
mzajc 1 day ago | parent | next [–]

AFAIK this is a separate feature, which would make gmail.com act as a MUA. It only talked to MSAs (user-facing SMTP), but you'd still need to bring your own MTA (server-to-server SMTP), which would add DKIM and be configured for SPF.

reply

	
	
kolanos 1 day ago | parent | prev | next [–]

I think a lot of custom domains on Gmail are quietly broken. They just don't notice because Gmail-to-Gmail still works. SPF and DKIM is no longer optional. And Google doesn't even offer a practical DMARC option?

reply

	
	
Kaliboy 11 hours ago | root | parent | next [–]

Oh but I set "Send as" up with my own SMTP server, using improvmx.

So DKIM and SPF are handled on the improvmx side, Google connects, authenticates and delivers the mail to the SMTP server. They don't need to do more than that right?

reply

	
	
oh11q7alf 10 hours ago | prev | next [–]

The official announcement (https://support.google.com/mail/answer/17101213?hl=en) says "we occasionally have the difficult choice to discontinue features that require disproportionate maintenance resources. To that end, we are making changes to how Gmail handles third-party email accounts".

Shall we interpret this as another collateral damage of LLMs development?

reply

	
	
bonoboTP 9 hours ago | parent | next [–]

Maintaining anything is just culturally never rewarded at Google. To advance your career there, you must introduce new things or revamp existing ones. So the hot potato of maintaining this old code was dropped and everyone refused to pick it up. Probably the last one working on it left and everyone else knew it's a dead end to take it on as a burden, career-wise.

reply

	
	
ajaysolleti 6 hours ago | prev | next [–]

Many of us previously utilised this feature alongside Cloudflare's auto-forwarding capability to send or receive emails. Now that this is gone, what other options exist? I believe PorkBun also offered a similar feature.

reply

	
	
kalak 15 hours ago | prev | next [–]

This will be a problem. Google groups let you send email as them, and in fact to subscribe to a group's emails that you do not own, Google's own documentation directs one to send an email as the joining-group+subscribe@domain.com to the other group. I couldn't find another way to do it.

reply

	
	
opengrass 23 hours ago | prev | next [–]

This affects sending from other SMTP servers but NOT as your alias domain.

reply

	
	
commandersaki 17 hours ago | prev | next [–]

I am glad that I do not rely on gmail for anything.

Earlier in the week I tried to log into my firstname.lastname@gmail which I created during the invite only days in 2005 but have forwarded to my regular email address. It has been a year since I tried to login, and this time I plugged in all the right credentials and 2FA code, and it asked me to verify with my phone by sending an sms which I did, so they could verify its the same phone number on the account. Then suddenly they disabled the account saying that it might be a computer or bot account and that it was being used for abuse.

Anyways I have appealed, but it's looking pretty grim.

I don't really use the email address much anymore particularly because I get email from other people that share my name, but in 2005 I did for a little bit.

In my opinion, never use a provider supplied email and BYO domain.

reply

	
	
rhgraysonii 15 hours ago | parent | next [–]

Had this same issue. Ultimately escalation offered me an email to click a link and verify, but the email went to my original inbox, which now was full and could not forward it. So I was left with no access to almost 20 years of correspondence.

reply

	
	
commandersaki 15 hours ago | root | parent | next [–]

Is there an option to escalate after an appeal? It's been about 2 days and I still haven't received a response, but maybe it hasn't been 2 business days.

Edit: I looked online and found a youtube to get a human on the phone but it was through Google One support (no idea what Google One is) and they listened to my case but said they ultimately cannot help because their support is for Google One and not free tier pleb gmail.

reply

	
	
loloquwowndueo 1 day ago | prev | next [–]

Guys who can suggest a fastmail alternative that’s not hosted in the US? Is protonmail still recommended?

reply

	
	
ktosobcy 23 hours ago | parent | next [–]

I can holehearedly recommend infomaniak: hosted in Switzerland and it's absurdly cheap (1,5€/month for 5 users): https://www.infomaniak.com/en/ksuite/service-mail/prices.

Mail (IMAP/SMTP), CardDAV and CalDAV work perfectly with all apps I use (which was a make it or breake it condition for me)

reply

	
	
regexorcist 23 hours ago | parent | prev | next [–]

I went with mailbox.org and happy so far. I considered Tuta but their encryption is nonstandard and can't be used with regular email clients.

reply

	
	
njovin 1 day ago | parent | prev | next [–]

Any reason to avoid fastmail other than the US data residency?

reply

	
	
ornornor 23 hours ago | root | parent | next [–]

That’s the reason.

reply

	
	
rafram 1 day ago | parent | prev | next [–]

Fastmail lets you choose between US and EU data residency. Not good enough?

reply

	
	
robin_reala 1 day ago | root | parent | next [–]

That choice is in name only: https://www.fastmail.help/hc/en-us/articles/16796454162063-C...

If you choose the EU option for your data residency, the primary copy of your data will be stored on our Amsterdam servers. A resilient replica of your data will be stored on our US servers.

Backups, logs, and debug systems are all based in the US.

reply

	
	
rafram 1 day ago | root | parent | next [–]

Fair enough. I personally don't care about this at all, but if you really think you're vulnerable to being targeted by a nation-state actor, pick someone else. (You should probably be E2E encrypting your important emails anyway, and I don't mean something weak like Proton.)

reply

	
	
robin_reala 23 hours ago | root | parent | next [–]

The CLOUD Act compels Fastmail to give the FBI full access to any of their customers’ data if requested with just a warrant. I doubt I’m going to be targeted myself, but for the people that might be I want there to be viable options that aren’t subject to that requirement. That means that where reasonable I should be supporting those businesses over and above businesses that are.

reply

	
	
pembrook 10 hours ago | root | parent | next [–]

Hate to be a realist here, but CLOUD act or not, if the US government wants your emails they're going to get them, regardless of where they're hosted.

When you have the global currency and the biggest military and the most desirable market to sell into, you can bully other countries and do shitty things. This is not a political party thing (both US parties do it), its an absolute-power-gets-abused-absolutely thing.

Just look at FATCA for a case study in this (democrats abuse US power just as much as Trump). The US government forced a global financial reporting scheme on private citizens onto all banks outside its territory by threatening to block entire countries ability to conduct USD transactions. USD being the global currency means every country not on the OFAC sanctions list complies, the economic hit would be too big otherwise. To this day it makes financial life a nightmare for anyone who is a US citizen or green card holder outside the US.

reply

	
	
robin_reala 5 hours ago | root | parent | next [–]

You’re probably right, but you also shouldn’t accept a bad situation. Make them work for it rather than handing it to them on a platter.

reply

	
	
loloquwowndueo 23 hours ago | root | parent | prev | next [–]

No. It’s not about data residency. What makes you think it’s about data residency?

reply

	
	
rafram 23 hours ago | root | parent | next [–]

Considering you said "not hosted in the US," that?

Fastmail is based in Australia, so I'm not sure what else it could be about.

reply

	
	
tomwojcik 1 day ago | parent | prev | next [–]

I was using Tuta for about 3 years but had to quit due to terrible spam filters. And it was before the LLMs were a thing, so I can't image how it's like these days. Other than that, I recommend Tuta.

reply

	
	
hosteur 23 hours ago | parent | prev | next [–]

I am very happy with Migadu. They host in Switzerland.

reply

	
	
RobLach 21 hours ago | parent | prev | next [–]

Fastmail lets you choose between US and Netherlands.

reply

	
	
robin_reala 1 day ago | parent | prev | next [–]

The Proton CEO is off the tracks and careering down the hillside, but the alternative that usually comes up is Tuta. They’re hosted in Germany: https://tuta.com/support/security#server-location

Personally, I’m happy with Soverin but I only use them through IMAP so can’t talk about their webmail. They’re “located within Europe”: https://soverin.com/resources/faq

reply

	
	
andrewshadura 23 hours ago | root | parent | next [–]

"Located within Europe" does not mean anything on its own. Belarus is in Europe yet it's a brutal dictatorship you wouldn't want to trust your data.

reply

	
	
robin_reala 23 hours ago | root | parent | next [–]

They’re a Dutch company. Their privacy policy says:

8.2. Soverin only Processes Personal Data in countries within the European Union. At Your request, Soverin shall inform You of the country or countries concerned.

https://soverin.com/about/privacy

reply

	
	
trashcan_man 1 day ago | root | parent | prev | next [–]

Is "off the tracks and careering down the hillside" strictly in response to the fact that they want some semblance of AI literacy in their workforce?

Edit: I got my answers. Yeesh!

reply

	
	
malfist 1 day ago | root | parent | next [–]

"Some semblance of AI literacy" is hardly something characterized by these quotes from the CEO:

Declaring he will "ruthlessly smash everything that stands in the way of AI velocity" Declaring pen testing "That’s bullshit and loser thinking" and "Stop thinking always of how to be slower, and focus more on how to be faster." And responding to criticism about that with "only losers think like that."

Additional actions like forcing everyone to reinterview to keep their jobs.

Hardly the attitude as mild as "wanting some semblance"

reply

	
	
trashcan_man 23 hours ago | root | parent | next [–]

This is the answer to my question! All I saw was that they were changing their interviews to include AI topics a few months ago, so pardon my ignorance.

reply

	
	
malfist 20 hours ago | root | parent | next [–]

I apologize, I assumed your intent was to downplayed the CEO's actions, not a request for information. I'd edit my comment to be more kind if I was still possible

reply

	
	
ympb121 23 hours ago | root | parent | prev | next [–]

The CEO comments are cringe yes, though in theory I don't disagree with the sentiment.

Want your software to be protected against AI attackers? You need AI assisted development and testing, I don't think there's another way around that.

Unless there's evidence of Proton management going batshit I don't see any issue, though I'm happy to change my mind if there's anything more concrete.

reply

	
	
rafram 23 hours ago | root | parent | next [–]

You can read the 404 Media piece; I think it's fair to say that his staff considered what he said/did "batshit," enough that he had to apologize.

reply

	
	
rafram 1 day ago | root | parent | prev | next [–]

That's a very disingenuous way to describe what he has said/done [1], which was so ridiculous and abusive to his staff that he ended up having to apologize [2].

Even after his apology, the new focus on shipping as fast as possible remains! As does, seemingly, his pledge not to hire any engineers anymore. We'll see how that goes.

[1]: https://www.404media.co/manifestos-fear-and-loser-thinking-i...

[2]: https://www.404media.co/protons-ceo-cancels-ai-re-interviews...

reply

	
	
functionmouse 1 day ago | root | parent | prev | next [–]

no, it's in response to destructive antisocial SV lunacy. https://www.404media.co/manifestos-fear-and-loser-thinking-i...

reply

	
	
sspiff 1 day ago | parent | prev | next [–]

Tuta.com is decent and based out of Germany.

reply

	
	
BatchJob 23 hours ago | parent | prev | next [–]

I personally would like to switch to proton from fastmail, and every year I check in on the thought.

I always come back with these reasons I dont.

-> proton mail charges per domain, Im anti that as a feature, either support domains outright or dont support them.

-> even with a few domains its much more expensive than Fastmail.

-> Their email inbox flags things as "phishing" that are simple forum notifications and you cant unflag them. Its annoying.

-> BIG thing, their Dark mode themes are pretty awful and show they have not studied the existing web UI trends. They are also incomplete. On desktop they show glaring white email backgrounds in the middle of dark mode which will make you want to stab your eyes out. I have filed a bug on this more than once. They simply dont care.

Im sure if I actually switched I would find many more annoyances in the flow of using them daily but for the reasons above it will never happen. Their encryption pull is not strong enough to make my email life suck that bad.

reply

	
	
Doctor_Fegg 23 hours ago | parent | prev | next [–]

Runbox are great.

reply

	
	
anewhnaccount2 1 day ago | parent | prev | next [–]

tuta or mailbox

reply

	
	
mannycalavera42 1 day ago | parent | prev | next [–]

+1

reply

	
	
grzes 1 day ago | prev | next [–]

f*k, i used this feature quite extensively :(

reply

	
	
pteraspidomorph 1 day ago | parent | next [–]

Me too, it worked just fine for over 20 years.

I prepared for this in a timely fashion by moving everything to fastmail. If I have to pay, I'm not going to pay the company trying to extort me. Super friendly staff on fastmail too!

Some people I manage domains for chose to go with the google workspace route instead, and they said the move was relatively painless.

reply

	
	
montag 1 day ago | parent | prev | next [–]

Same, and worse, I set up other accounts with my friends and family to rely on it.

reply

	
	
dudus 6 hours ago | prev | next [–]

Google should offer a cheaper email only plan. I already have a paid Google account with drive and Gemini. I don't want a second Google account with all that. I just want custom emails.

reply

	
	
Skyfall106 7 hours ago | prev | next [–]

Is this just free gmail.com accounts or Workspace too?

reply

	
	
redsymbol 1 day ago | prev | next [–]

They originally planned to do this almost a year ago, turning off access on Jan 1st of this year. Just like now, they only announced it few months before. I think there was such a massive "you gotta be kidding me" response that they backed off and delayed it.

Don't know if they will follow through this time, or further push back the deadline. But I am surprised they waited to the last second to announce it again.

Regarding the removal of POP3: the strange thing is that gmail supports IMAP... but ONLY in the mobile phone client. So you can use imap, but can only receive and send those emails on your phone, and not in the desktop browser version of gmail.

I have no idea why they don't just extend the IMAP support the desktop browser client. Keeping it mobile only splits the client in the weirdest way.

reply

	
	
jsnell 23 hours ago | parent | next [–]

They didn't wait until the last second. This was announced a minimum of three months ago.

https://news.ycombinator.com/item?id=49565693

reply

	
	
tempestn 13 hours ago | root | parent | next [–]

Announced where/how? I use this setup in gmail, and there is no notification in the main interface, unless you dig into the send mail as settings. I also don't recall receiving an email about it. Didn't learn about it until seeing this post.

reply

	
	
tyre 1 day ago | parent | prev | next [–]

Is 5 weeks not enough notice to switch email clients? I understand that it’s inconvenient, but it isn’t like they are turning off an email service. People have to download another app. Or, with Mail, they probably have one already installed.

reply

	
	
tempestn 13 hours ago | root | parent | next [–]

For those of us with fairly involved setups it's definitely a hassle. Certainly doable in a month, but annoying.

reply

	
	
threadnomad 14 hours ago | prev | next [–]

For the contact mail for my spare time game I’ve been using Gmail send-as for the best part of 3 years (using a cheap domain that I bought when I first set up the game store page). Deliverability was pretty awful until I worked out to send the email via the domain’s SMTP relay (which at least signed the mail with DKIM). Before that a significant fraction of my emails (especially to press people) would end up in the spam folder. I’m guessing this change is mostly to do with email that fails DMARC alignment (since I can still send-as using a Google Workspace account)? Either way it’s bad news for hobbyist developers who don’t want to pay for a workspace account.

reply

	
	
rumblefrog 20 hours ago | prev | next [–]

If only they'd add custom domains to Google One/personal accounts, so I don't have to deal with Workspace accounts for one single user.

reply

	
	
pcpuser 1 day ago | prev | next [–]

I had this project generated earlier this feels relevant- https://github.com/ananthb/cutout

reply

	
	
basitanwer 14 hours ago | prev | next [–]

Damn, I used to use Gomailify to get emails from different domains to my personal address and have the ability to send as from those domains as well. I have sent an email to them because this is a bummer.

Lets see what they respond with

reply

	
	
risphere 12 hours ago | prev | next [–]

Google Workspace Email Aliases are still going to work though.

reply

	
	
rconti 21 hours ago | prev | next [–]

For reasons I've forgotten, I've _never_ been able to "Send as" from my personal domain. Near 20 years now I've been suffering the reply-to misery of people asking "which address?"

Finally I paid up for Google Apps 1 year ago, and I realize I made a huge mistake and should have just moved to something else entirely.

reply

	
	
dmitshur 21 hours ago | parent | next [–]

Is Google Apps another name for Google Workspace or something else? Why did it turn out to be a mistake for you?

reply

	
	
Conan_Kudo 21 hours ago | root | parent | next [–]

It's the old name for Google Workspace. Originally it was called "Google Apps For Your Domain".

reply

	
	
b800h 12 hours ago | prev | next [–]

Looks like I'm leaving Gmail. I'd been forwarding domains which I'd set up in Fastmail. No reason not to go back.

reply

	
	
kasey_junk 1 day ago | prev | next [–]

Woof. I and many of my domain users use a setup very similar with fastmail. I guess I’m going to have to figure out how to fix this.

reply

	
	
MatekCopatek 1 day ago | parent | next [–]

Wait, you're with Fastmail? Why would this apply then, am I misreading something? It's an announcement from Gmail.

reply

	
	
ivanmontillam 1 day ago | root | parent | next [–]

What he probably means is that the end sender and receiver is a Gmail account (making it effectively the main client), and uses Fastmail accounts as proxies.

He is probably avoiding Google Workspace costs with that.

reply

	
	
kasey_junk 1 day ago | root | parent | next [–]

This. The domains are pointing at fastmail servers. The users get their mail via forwards or pulls from fastmail into Gmail. They send as in Gmail to the fastmail domain.

It wasn’t a cost cutting concern originally as this setup predates domains, it’s that Gmail is a good place to centralize a bunch of accounts as a client.

reply

	
	
tempestn 13 hours ago | root | parent | next [–]

Is there a reason (besides just familiarity) that Fastmail wouldn't be an equally good place to centralize? (I ask because I use this same setup in gmail - though without fastmail - and am considering migrating to fastmail...)

reply

	
	
kasey_junk 7 hours ago | root | parent | next [–]

A few things. First, I’ll have to add more fastmail accounts. Basically I was using less fastmail accounts for my family than absolutely necessary by using forwarding rules. This has always made me uncomfortable so isn’t the worst change but it does cost money.

Second fastmail doesn’t offer as much storage. I have more historical email than I can fit on the basic accounts so I’m going to have to upgrade there too if I want unified search.

I use a mix of Gmail addresses and private domain addresses and Gmail allowed me to centralize those. Luckily most of those Gmail addresses are used for automated systems.

Finally, I have a bunch of workflow automation I’m going to have to figure out.

reply

	
	
linuxhansl 21 hours ago | prev | next [–]

Funny. I have an email forwarding service, and just today I had decided to finally change it and have it forward to my gmail address. Weird synchrony. I guess I won't do that then after all.

reply

	
	
adamsb6 22 hours ago | prev | next [–]

Am I reading this right that Send As still works on the mobile apps?

So I guess I can just claude up an extension to let me continue to send via my @me.com address in Gmail, and then also keep using the mobile apps?

reply

	
	
mikelward 8 hours ago | parent | next [–]

I think what they mean is you can still add your other accounts (Outlook, Hotmail, Yahoo, etc) in the Gmail app, and send that way.

I don't think it will work the same as Send As, for example the sent messages won't appear in your Gmail sent folder.

reply

	
	
isaachinman 21 hours ago | prev | next [–]

Forgive my ignorance, are we just talking about aliases?

Fully supported at https://marcoapp.io

As well as all other IMAP and SMTP features

reply

	
	
jgx0 22 hours ago | prev | next [–]

Some relevant discussion about alternatives: https://news.ycombinator.com/item?id=49956092

reply

	
	
monkey26 23 hours ago | prev | next [–]

What’s kept me from leaving Gmail is the keyboard shortcuts. Any alternatives have just as powerful keyboard shortcuts in their web app? This is what has kept me away from Proton in the past.

reply

	
	
alibrarydweller 23 hours ago | parent | next [–]

Fastmail has.

reply

	
	
ktosobcy 23 hours ago | prev | next [–]

I'm so glad I decided to get my own mail domain ~15 years ago... first hosted on Google Apps but then migratig off google was a no-issue as I stayed with the same address...

reply

	
	
gokhan 23 hours ago | parent | next [–]

Migrated to?

reply

	
	
ktosobcy 6 hours ago | root | parent | next [–]

First to mailbox.org, then (because mailbox.org had terrible carddav/caldval) to infomaniak:

https://news.ycombinator.com/item?id=50682723

reply

	
	
mococa 23 hours ago | prev | next [–]

Degoggled years ago, now I manage my mail domain - best thing ever.

reply

	
	
barnacs 23 hours ago | parent | next [–]

Thank you for using email responsibly.

reply

	
	
nunez 23 hours ago | prev | next [–]

Fastmail is great! As long as you own the domain, you can send from it! I've been happily Gmail free for three years now thanks to them!

reply

	
	
kart23 1 day ago | prev | next [–]

wow this sucks. i moved to apple for this a while ago and it’s been working well though. and the subscription is only a couple bucks a month

reply

	
	
DarkmSparks 1 day ago | prev | next [–]

well, I had been considering paying for Gmail stuff for the last few months. this rules out that plan.

probably going to have to set up an email server in the office.. Been a decade or 3 since that was needed.

Main outcome for me is going to be not sending mail from Gmail anymore.

reply

	
	
nukanse 23 hours ago | prev | next [–]

I'm glad I abandoned everything Google after it started demanding my phone number

reply

	
	
cute_boi 23 hours ago | parent | next [–]

They demand your face now and tell you to capture selfie

reply

	
	
shaunpud 11 hours ago | prev | next [–]

Already started my imapsync

reply

	
	
Reason077 23 hours ago | prev | next [–]

This is a bit annoying. But why are they doing this?

Is there some anti-spam justification? Or is it just to push more users into the more expensive “Google Workspace” product?

reply

	
	
kimos 23 hours ago | parent | next [–]

I could only speculate, but after being a user since ~2005 with a grandfathered in send-a domain, it’s making me leave them for good. So seems like not a great call?

reply

	
	
Yajirobe 23 hours ago | parent | prev | next [–]

scammers

reply

	
	
internet2000 1 day ago | prev | next [–]

Laughing at the blog post opening with "The short answer:"

At least try to pretend it's more than a straight AI answer copy paste!

reply

	
	
sdthjbvuiiijbb 18 hours ago | parent | next [–]

Yes, I thought we all agreed that we were just going to flag these slop submissions and move on. I certainly don't want to read slop anywhere, let alone on HN. The topic is worth discussing but the submission itself is not.

reply

	
	
tempestn 13 hours ago | root | parent | next [–]

Yeah, it'd almost be worth changing the submission link to point to the official google announcement.

reply

	
	
ramity 9 hours ago | prev | next [–]

This is really unfortunate to hear. My use case will break with this change, and I feel forced to move. This decision comes after other providers like microsoft already started silently dropping cold emails using the send-as forward approach.

Email is a glimmer of what it once was. It used to be about connecting, but it's eroded into just identity and has centralized heavily. Perhaps this will be enough to bring about some decentralization.

I'm skeptical of the "maintenence cost" claim. If Google wants to tighten their belt, that's fine, but reducing your user count on a service where they pay with data doesn't quite make sense to me. I think the reality is that too many people are using this feature, and they were never in a position to support full user adoption.

Back to self hosting ig.

reply

	
	
ctmlr 15 hours ago | prev | next [–]

Who even uses gmail anymore?

reply

	
	
maratc 7 hours ago | parent | next [–]

"Nobody goes there anymore. It's too crowded."

   -- Yogi Berra

reply

	
	
tempestn 13 hours ago | parent | prev | next [–]

Only around 2B people. A clear minority of humans. Practically a ghost town.

reply

	
	
ctmlr 9 hours ago | root | parent | next [–]

Bunch of ghost users probably.

reply

	
	
greatgib 1 day ago | prev | next [–]

That sucks so hard. Typically why you don't want to depend on Google products because there is always a day when they stab you in the back.

The worse is that you can understand with that, that they now consider themselves in a dominant monopoly on email. Before they had to fight to get you to use them exclusively instead of another provider, so that kind of features was important for the switch. No they don't have to fight and can just put a knife to your throat if you try to not use them exclusively.

reply

	
	
yedapav 1 day ago | prev | next [–]

nice, it was a stupid feature to lock you in the google ecosys. why not pay a few bucks for your email when you're already spending on a domain? incomplete auth standards just to save a few bucks is not worth it. in case, you're wondering, depending on google server's reputation + just spf was always a bad decision!

reply

	
	
matsemann 23 hours ago | parent | next [–]

Because various small domains I didn't need proper mailsetup for. Just a mail a month forwarded to my Gmail, replying from there. Avoiding new clients or logging in to various inboxes. Worked fine.

reply

	
	
spider-mario 11 hours ago | parent | prev | next [–]

> incomplete auth standards just to save a few bucks is not worth it. in case, you're wondering, depending on google server's reputation + just spf was always a bad decision!

That didn’t have to be the case. I used Mailgun to redirect to Gmail, and Gmail’s “send as” to send via Mailgun’s SMTP with proper DMARC/DKIM/SPF alignment. Now, I need to use a separate client just so I can send to Mailgun’s same SMTP server… (I could even still draft the e-mails in Gmail and just open and send the draft from the client.)

reply

	
	
tempestn 13 hours ago | parent | prev | next [–]

I'm not really sure what you're referring to. Send mail as allowed you to send using your own SMPT, which could be configured with spf/dkim/dmarc. Basically just allowed gmail to be used as a regular email client.

reply

	
	
repeekad 1 day ago | parent | prev | next [–]

A Google workspace account per domain you want to use on Google is much more than the yearly domain costs.

reply

	
	
lenwe_ 1 day ago | parent | prev | next [–]

> why not pay a few bucks Because I never did - missed the deadline for Google for Domains.

reply

	
	
broken-kebab 20 hours ago | parent | prev | next [–]

"Why wouldn't you pay for this if you already paying for that" is not a particularly revealing question. I mean, the answer is obvious.

reply

	
	
trentor 22 hours ago | prev | next [–]

Somewhere some long forgotten script will stop running and OPs will have no idea what to do.

reply

	
	
ornornor 23 hours ago | prev | next [–]

Anything motivating people to get off google is something I’ll get behind fully. Go gmail!

reply

	
	
mrweasel 3 hours ago | parent | next [–]

This probably won't affect a ton of users, only a minor segment of power users, but this does feel like they are working to make to product worse until people leave... Like Microsoft does with Windows.

reply

	
	
CosmicShadow 1 day ago | prev | next [–]

WTF! I never received any notice of this or saw anything about it! This would have completely fucked my business with no notice. Thanks again to Google for being the biggest piece of shit around.

They really are the worst.

reply

	
	
InsidiousWombat 19 hours ago | prev | next [–]

"no, really, pay for our service" update, pretty much

reply

	
	
leastangle 1 day ago | prev | next [–]

ugh... how inconvenient... I know there are some recommendations outlined in the article, but any other ideas? Is this the time to ultimately switch the provider?

reply

	
	
seydor 1 day ago | prev | next [–]

Quick, build a saas to fetch Pop and forward to Gmail

reply

	
	
solyin 1 day ago | parent | next [–]

Or just have AI build your own. I replaced Gmail with Cloudflare by having AI build me my own Gmail. With "add to home screen" I get notifications on my iPhone for new mails, even.

reply

	
	
ivanmontillam 1 day ago | parent | prev | next [–]

AFAIK, NGINX can be set up to be mail proxy. I bet a SaaS with that would be trivial to "hack together", no need to vibecode the core, just the code around it (scripts, etc).

reply

	
	
ezconnect 8 hours ago | prev | next [–]

This was the killer feature why I was using gmail 10 years ago. All the your email account in one web interface. Good thing I stop using it a few years ago. My workflow would have been greatly affected.

reply

	
	
nathias 4 hours ago | prev | next [–]

goodbye gmail

reply

	
	
saagarjha 1 day ago | prev | next [–]

Does this also affect the feature that lets you send email using an account that uses your address but Gmail’s servers?

reply

	
	
eastbound 1 day ago | prev | next [–]

That's very soon, and I thought it was a very frequently used feature of Gmail. It will require everyone who uses Gmail to send emails on all their domains, to subscribe to one Gmail for each domain.

reply

	
	
avantnova 1 day ago | parent | next [–]

In Workspace, you can add a domain alias, and each user will be assigned an email address on that domain. See the Google Workspace Admin Help: ‘Add a domain alias’.

reply

	
	
aiiotnoodle 1 day ago | parent | prev | next [–]

Agreed, basically a month or so to migrate, I don't even remember what I've connected to gmail at this point.

reply

	
	
enjoyyourlife 1 day ago | prev | next [–]

Already switched to Brevo

reply

	
	
nickstinemates 1 day ago | prev | next [–]

hey is looking more useful by the day, which is saying something.

reply

	
	
mark_l_watson 21 hours ago | prev | next [–]

This is annoying. I use sendAS via Apple Mail where I host my personal domain. I guess I need to toss the gmail app and read gmail (which is my scratch email address) directly from Apple a mail app.

A friend gave me a gmail account in 2001 and it is useful to keep active as a spare email.

reply

	
	
gregjw 20 hours ago | prev | next [–]

Frustrating

reply

	
	
einpoklum 21 hours ago | prev | next [–]

Stop letting Alphabet/Google (and the US government) read all of your email and target you with ads.

There are many email providers - and many free email providers, both webmail and IMAP/POP3 service. Just pick one and move to it.

reply

	
	
gxs 21 hours ago | prev | next [–]

I wonder if they’d ever go as far as stop email forwarding service

It’d be a shame, I’ve had my account since 2004 and it’d mean it gets relegated to my junk email box

reply

	
	
mark_l_watson 20 hours ago | parent | next [–]

Cancelling standard email forwarding would be awful! Fortunately that is not what the original article was about.

reply

	
	
benoror 1 day ago | prev | next [–]

purely mail... that's it

reply

	
	
benatkin 23 hours ago | prev | next [–]

Funny, I can't seem to find the part where it says they'll be charging less now that they're providing less funcionality. To Zoho I go.

reply

	
	
ChrisArchitect 1 day ago | prev | next [–]

Previously: https://news.ycombinator.com/item?id=49565693

reply

	
	
rvba 1 day ago | prev | next [–]

Why?

They dont even seem to offer option to charge money for this.

Incredible how google becomes worse and worse every time, but now they look like a company that outsources to the lowest bidder.

reply

	
	
pimlottc 1 day ago | parent | next [–]

They do, via Google Workspace

https://workspace.google.com/solutions/business-email/

reply

	
	
Aozora7 16 hours ago | root | parent | next [–]

This would have been fine if they didn't take the whole "business" thing too seriously. For example, now I have to keep two accounts because I can't use Google Health on a workspace account, and you also can't get Google One subscriptions on it. Besides the obvious huge inconvenience of having to move everything to another account. Would it be that hard to just let people configure custom domains on personal accounts?

reply

	
	
lima 5 hours ago | root | parent | next [–]

If your custom domain is on Workspace, "Send as" from your personal account should still work since it is Google-hosted.

reply

	
	
MatekCopatek 1 day ago | root | parent | prev | next [–]

You'd think that's the point, but I find it weird how switching to business isn't a straightforward path. When your photos exceed the free account quota, it's a seamless transition to a paid tier - they nag you, you begrudgingly enter your CC number, you get more space and go on with your life.

But (at least as far as I'm aware) going from a free Gmail account to a paid one doesn't let you "upgrade" your existing @gmail.com account with new features such as custom domain support and keep it in the process. You have to pretty much do a hard migration to a new Google Workspace account, which is a PITA if you've logged into a bunch of services with that account, got shared files on GDrive, shared albums on GPhotos etc.

reply

	
	
eertami 23 hours ago | root | parent | next [–]

The current solution (with Send as) allowed you to combine an existing gmail account with domain email addresses too. I think even if you switch to business it's not going to be possible to replicate this setup (one inbox for all incoming mail). This is annoying, especially as a "paid" gmail/Google user.

I'm unsure how to easily adapt to this. Switching to a different mail client across all devices isn't exactly an exciting proposition.

reply

	
	
sltkr 23 hours ago | prev | next [–]

Funny how Hacker News works. When I submitted this 76 days ago (linking to the actual announcement rather than generating an AI slop blog post) it got a grand total of one (1) upvotes.

reply

	
	
hackernud3s 23 hours ago | parent | next [–]

Work on your digital rizz I guess.

reply

	
	
sltkr 23 hours ago | root | parent | next [–]

Yeah I need to farm more aura.

reply

	
	
xshapedev 1 day ago | prev | next [–]

Ouch, no worries

reply

	
	
exe34 9 hours ago | prev | next [–]

I've now set my domain email as a second account on the gmail android app and on the laptop I've set up thunderbird with the Gmail and own domain email. I'll be phasing out the Gmail account over time.

reply

	
	
partiallypro 1 day ago | prev | next [–]

I've been relying on this service for nearly 20 years, total crap that it's ending. Might just leave Gmail entirely now, what's the point?

reply

	
	
rzz3 1 day ago | prev | next [–]

This is AI slop.

reply

	
	
xyst 22 hours ago | prev | next [–]

yet another reason to host your own mail server and get away from major ESPs. Doing a simple re-write of from address is stupid simple with solutions like postfix or the more modern email stack, stalwart.

reply

	
	
PinkSheep 19 hours ago | parent | next [–]

No need to rewrite addresses, when the email server is configured correctly. You'll simply write a different "from" e-mail address in the desktop client - aka "identity" in Thunderbird - and send it off.

reply

	
	
abhigyanbafna 4 hours ago | prev [–]

Damn, this makes things annoying. But on a desktop are there any good open source options or self hosted ones y'all use? Maybe its time to vibe code one. Cause even I have a ton of domains and Send as was useful.

I get where is google coming from though, pure business decision. Either shift away or shift to their ecosystem :(

reply

	
	
boplicity 3 hours ago | parent [–]

There's always Thunderbird for an email client, which is just OK, but works for most purposes. There are many options for setting up an email delivery/recieving server, but that's a more complicated topic. "Mail in a Box" is one option that I know about, as it at least has an easy to remember name.

I've run an email server for 20+ years, and its really not that intimidating if you're used to programming or managing simple servers.

reply

Guidelines | FAQ | Lists | API | Security | Legal | Apply to YC | Contact

Search:
