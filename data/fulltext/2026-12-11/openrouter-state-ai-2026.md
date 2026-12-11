# State of AI, 2026

Share
State of AI, 2026

What 3.1 quadrillion tokens say about how the world used AI this year.

View as deck
Copy for agent
By Peter Walker
Use the arrow keys to explore model authors. Press Escape to dismiss the details.

Each dot ≈ 1.4T tokens, gathered by model author’s October share

State of AI, 2026
Share
I  Introduction
II  The year in numbers
III  Agentic takeoff
IV  The model race
V  Price per million tokens
VI  Inference marketplace
VII  AI in organizations
VIII  Data and methodology

It's trite to say there are decades where nothing happens and weeks where decades happen.

But this past year was full of decades.

In the week of December 1, 2025, OpenRouter processed 5.4 trillion tokens, with Grok 4.1 Fast leading all models at 652 billion.

In the last full week of November 2026, 250 trillion tokens flowed through the platform. In fact, in every full week since September 28, OpenRouter has processed more tokens than in the entire year from December 2024 through November 2025.

This massive expansion in token usage came from a number of underlying factors, but the advent of truly autonomous agents is first among them. There were glimmers of this future at the end of last year as model deployment stretched beyond single-turn text completion into planning, tool calling, and interacting across extended contexts. But takeoff arrived in early 2026 as the total tokens used by humans on the platform were overtaken by agents. By November, agentic API keys were sending 79% of tokens, up from 19% in December 2025.

Agents use language models in starkly different fashion from someone typing into a chat window. They will often call a model many times to finish one task, employing a number of different tools along the way. In doing so, they end up re-reading their own work dozens or even hundreds of times. In October, the average agentic request carried 86,200 tokens, compared with about 3,500 for API keys we classify as human, a gap of about 24×.

At that scale, tiny differences in token prices add up fast. AI as an industry began to optimize around squeezing every drop of cost efficiency out of the gap between input, output, and cached tokens. Model makers and inference providers worked tirelessly to hold as much of that re-read context in the cache as possible. Compared with a cached input token, the average uncached input token costs the end user nearly 8× as much, and the average output token costs a staggering 28× as much.

Through January and February 2026, only a few model labs had models capable of performing well in this increasingly advanced autonomy. But as the year progressed, the second expansive factor took hold: open-weight models became performant.

Agentic use of open-weight models rewrote our token leaderboard. Open-weight models handled 73% of tokens in the week of November 9 (78% by the week of November 23), up from 31% in the week of December 1, 2025. But due to the cost difference between most open-weight and closed-weight models of note, the open-weight surge in tokens did not result in a similar flip in spend. Closed-weight models still take nearly three-quarters of every dollar spent on OpenRouter.

As agentic usage skyrocketed and open-weight labs became viable options, a question remained: would aggregate spending rise at the same furious pace as token usage? From early January to late November, paid tokens grew 52×, paid spend grew 8.4×, and the average price per token fell 84%. More impressive and cheaper intelligence has unlocked new use cases well beyond what was possible a year ago. But since early October, weekly spend has not kept pace with increased token usage. It's possible that developers and businesses began managing AI costs with more urgency as the appeal of tokenmaxxing faded.

We feel a responsibility to share what we see on OpenRouter as the still-nascent world of AI evolves. Through our single API, developers and companies can use models from dozens of labs, often with several providers competing to serve the same model. This report covers 3.13 quadrillion tokens and 209 billion requests from December 2025 through November 2026. While OpenRouter isn't the whole market, we see a broad, cross-model swath of AI usage.

In the report ahead, we'll cover the year in numbers, the rise of agents, which models customers choose and how quickly they're replaced, pricing within and among model families, the inference marketplace, and how customers decide and limit AI use.

To the numbers.

PART II
The year in numbers
25×
MORE TOKENS THAN THE YEAR BEFORE
FIG. II.1
25× the tokens, 9× the spend
Dec 2025–Nov 2026
Dec 2024–Nov 2025
TOKENS
3.1Q
127T → 3.1Q 24.6×
0
100T
200T
Dec
Feb
Apr
Jun
Aug
Oct
Nov
251T
6.3T
REQUESTS
209B
30.1B → 209B 6.9×
0
2.5B
5B
7.5B
10B
Dec
Feb
Apr
Jun
Aug
Oct
Nov
11.1B
1.3B
NEW MODELS LAUNCHED
579
326 → 579 1.8×
0
200
400
600
579
321
NEW ENDPOINTS ADDED
2,499
212 → 2,499 11.8×
0
1,000
2,000
2,499
207
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

Token usage exploded through two key mechanisms: customers sent more requests and those requests were much longer, on average. Total tokens rose 25×, from 127 trillion to 3.13 quadrillion.

These yearly totals understate how fast usage is growing. In the week of November 9, OpenRouter processed 182 trillion tokens, about 39 times as many as in the same week a year earlier. Nearly half of this year’s tokens arrived in the last eight full weeks.

About 1.8 new models went live on OpenRouter per day in 2026. Total inference providers expanded from 78 to 131 and many of these providers began serving new models which accounts for the rapid rise in endpoints (here defined as 1 combination of model and provider).

PART III
Agentic takeoff
79%
OF TOKENS CAME FROM AGENTIC API KEYS IN NOV
FIG. III.1
Agentic tokens passed human tokens in the week of February 2

Weekly tokens by API key activity type.

REPLAY
0
50T
100T
150T
200T
Jan
Apr
Jul
Oct
Agentic
Mixed
Human
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

February 6 may hold a special place in the history of AI: the first day agents used more tokens than humans.

That agent-to-human token gap grew steadily in the spring and then surged forward in the fall, reaching 8.3× in the week of November 23. But what counts as an agent in our data?

FIG. III.2
How the agentic classifier works

API keys by monthly agentic score, October.

Human
Mixed
Agentic
0
20K
40K
60K
0.00
0.25
0.50
0.75
1.00
← human < 0.25
agentic ≥ 0.5 →
	HUMAN	MIXED	AGENTIC
Keys	937,239	353,369	1,003,090
Requests with a tool call	1%	23%	80%
Avg turns per conversation	6	22	112
Median gap between requests	47.0s	10.5s	8.5s
Cache-hit rate	14%	41%	77%
SOURCE: OPENROUTER
SHARE

We give every API key with classified traffic a score from 0 to 1 across a weighted 7-signal classifier. These signals include tool-call rate, time gap between requests, turns per request, and average input tools. Keys that score 0.5 or higher are agentic, keys below 0.25 are human, and the rest are mixed. It's worth noting these labels describe how a key behaves, not specifically who or what is behind it. A person could be closely supervising an agentic key, for example.

Once classified, these keys act in very different ways. In October, agentic keys averaged 112 turns per conversation, compared with 6 for human keys. They used a tool in 80% of requests, compared with 1% for human keys. And the median gap between their requests was just 8.5 seconds, compared with 47 seconds for human keys.

FIG. III.3
Agents are becoming the dominant consumers of tokens, even though most generations come from non-agentic keys

Agentic share of traffic by tokens, spend, API keys, and generations.

Tokens
Spend
API keys
Generations
0%
20%
40%
60%
80%
100%
Jan
Apr
Jul
Oct
Tokens 79%
Spend 54%
API keys 42%
Generations 21%
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

In December 2025, agentic keys accounted for about a fifth of both tokens and spend. By November, they accounted for 79% of tokens and 54% of spend, all while making just 21% of request generations.

Pricing per token for human vs. agentic users went in the opposite direction. At blended effective rates, agentic keys paid more per million tokens than human keys in the week of January 5, at $1.00 to $0.82. By the week of November 9, agentic keys paid $0.12 to human keys' $0.41.

FIG. III.4
Agentic generations are 24× longer than human ones

API key activity type by month.

STRUCTURED-OUTPUT REQUESTS
4.6% VS 25%
AGENTIC VS HUMAN KEYS
TOKENS PER REQUEST
86.2K VS 3.5K
AGENTIC VS HUMAN KEYS
INVALID TOOL CALLS
1.9% VS 2.4%
AGENTIC VS HUMAN KEYS
SEARCH RESULTS PER 1K REQUESTS
8 VS 4
AGENTIC VS HUMAN KEYS
Human
Agentic
PROMPT TOKENS PER REQUEST
0
20K
40K
60K
80K
Jan
Apr
Jul
Oct
89.4K
3.3K
COMPLETION TOKENS PER REQUEST
0
200
400
600
800
Jan
Apr
Jul
Oct
887
341
REASONING SHARE OF COMPLETION TOKENS
0%
20%
40%
60%
80%
100%
Jan
Apr
Jul
Oct
62%
40%
SHARE OF REQUESTS WITH A TOOL CALL
0%
20%
40%
60%
80%
100%
Jan
Apr
Jul
Oct
79%
0.9%
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

Agentic requests started large and kept growing. In December, the average agentic request carried 11× as many tokens as the average human one. By October, it carried 24× as many.

Agents typically send earlier instructions, files, and tool results back to the model at each step, and as such input tokens made up 99% of agentic usage in October. But they're writing more, too. Output (or completion) tokens per agentic request doubled between December and October, with reasoning accounting for 59% of that output.

Human usage follows different patterns. In October, 25% of their requests asked for structured output (a set format that software can read), compared with 5% of agentic requests. It's possible that some of what we're labeling human is really software handling simpler tasks. If so, the agentic share of usage is even larger than the data above would suggest.

FIG. III.5
Agentic keys now read over 90% of input tokens from cache

Cached share of prompt tokens by key type.

Agentic
Mixed
Human
0%
20%
40%
60%
80%
100%
Jan
Apr
Jul
Oct
Agentic 93%
Mixed 70%
Human 28%
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

Agentic cache rates improved more than almost any other measure in this report.

That massive gap in cost has spurred the entire industry (both model makers and model providers) to optimize this across many different models. In the week of December 1, 2025, 55% of agentic input tokens were read from cache. By the week of November 9, 91% were. Over the same period, human keys went from just 20% to 27%.

Put another way, the uncached share of agentic input plunged from 45% to 9%. That represents millions of dollars not wasted on re-reading old text at new text prices.

FIG. III.6
Not every lab went agentic at the same time

Weekly share of tokens sent by agentic API keys, Anthropic vs. DeepSeek.

0%
10%
20%
30%
40%
50%
60%
70%
80%
90%
Sep 1
Sep 15
Sep 29
Oct 13
Oct 27
Nov 10
Nov 24
Dec 8
Dec 22
Jan 5
Jan 19
Feb 2
Feb 16
Mar 2
Mar 16
Mar 30
Apr 13
Apr 27
May 11
May 25
Jun 8
Jun 22
Jul 6
Jul 20
Aug 3
Aug 17
Aug 31
Sep 14
Sep 28
Oct 12
Oct 26
Nov 9
Nov 23
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

It is often stated that closed-weight frontier models (like those from Anthropic or OpenAI) are "3-6 months ahead" of the best available open-weight competitors.

The advent of quality agentic work is a great example of what that looks like in practice. In the beginning of December 2025, Anthropic launched Opus 4.5. It was an immediate hit, enabling developers in particular to utilize agents over longer time horizons with minimal feedback. The share of agentic tokens across the entire Anthropic model family spiked from 24% to 42% in a week and never looked back.

DeepSeek, by contrast, saw the share of its tokens classified as agentic linger in the single-digits for months after Opus 4.5 was in the market. It wasn't until V4 Flash arrived in late April that a similar increase in agentic share took hold across DeepSeek token usage.

FIG. III.7
By November, most labs were majority agentic

Agentic share of each lab’s tokens, monthly.

9 of 10 labs crossed 50% by Nov 26
Select a lab to pin its crossing.
	DEC 2025	JAN	FEB	MAR	APR	MAY	JUN	JUL	AUG	SEP	OCT	NOV
ANTHROPIC	46%	51%	65%	67%	72%	67%	82%	81%	79%	80%	80%	77%
OPENAI	15%	19%	23%	30%	35%	40%	44%	44%	71%	78%	65%	61%
GOOGLE
BELOW 50%
	12%	19%	28%	30%	28%	24%	24%	21%	21%	34%	31%	42%
DEEPSEEK	6.2%	4.8%	10%	11%	16%	52%	52%	57%	69%	74%	80%	85%
Z.AI	16%	39%	61%	36%	55%	43%	70%	82%	84%	85%	77%	80%
XIAOMI	11%	16%	41%	89%	92%	89%	94%	96%	95%	93%	93%	83%
NVIDIA	2.9%	11%	46%	88%	88%	88%	91%	94%	95%	95%	96%	95%
QWEN	6.3%	8.3%	24%	40%	77%	36%	45%	43%	45%	50%	44%	52%
MOONSHOT AI	19%	61%	91%	83%	90%	87%	82%	80%	81%	72%	84%	93%
XAI	34%	32%	12%	11%	9.9%	13%	31%	65%	66%	74%	76%	74%
UNDER 50%
50% OR MORE
FIRST MONTH AT 50% OR MORE
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

Of course not all open-weight labs are the same. Anthropic and Moonshot AI both crossed over 50% agentic in January. Between February and March, agentic keys' share of tokens jumped from 41% to 89% at Xiaomi and from 46% to 88% at NVIDIA. DeepSeek followed, from 16% in April to 52% in May, and closed-weight giant OpenAI went from 44% in July to 71% in August.

By November, Google was the only lab still below 50%. Yet this metric doesn't tell the full picture, as the agentic share of Google's most recent models like Gemini 4 Argon is in the upper 80s. Labs where coding traffic makes up the vast majority of work were more sensitive to agentic change, while labs with a broader base of tasks including chat and data work saw agentic share rise more slowly.

FIG. III.8
What each lab's tokens are used for

Share of each lab’s tokens by task.

	SOFTWARE	DATA	INFORMATION	ASSISTANCE	WRITING	CREATIVE	RETRIEVAL	MEDIA	OTHER
DeepSeek	60%	9.6%	12%	6.4%	3.9%	5.7%	0.1%	1.3%	0.7%
OpenAI	36%	38%	12%	6.4%	4.2%	0.6%	1.3%	1.2%	0.9%
Z.ai	56%	15%	13%	6.3%	3.5%	4.8%	0.1%	0.8%	0.7%
TypeSafe	0%	99%	0%	0%	0%	0%	0%	0%	0.6%
Anthropic	51%	13%	13%	12%	5.0%	2.8%	0.1%	2.2%	0.7%
Google	17%	31%	10%	9.1%	9.0%	21%	0.9%	2.2%	0.4%
Tencent	48%	9.2%	13%	4.5%	21%	1.5%	0.1%	2.1%	0.5%
Xiaomi	67%	3.5%	7.4%	7.3%	2.8%	12%	0.0%	0.5%	0.3%
MiniMax	61%	5.9%	11%	6.1%	4.0%	0.6%	1.4%	0.5%	8.8%
Moonshot	72%	6.4%	11%	5.1%	2.8%	1.3%	0.0%	0.4%	0.8%
Qwen	33%	26%	12%	6.2%	3.7%	3.2%	14%	0.5%	0.7%
Meta	67%	5.3%	8.3%	7.2%	4.2%	2.1%	0.0%	5.5%	0.4%
Perplexity	0.0%	97%	0.2%	0.0%	0.0%	0.0%	1.4%	0.0%	1.5%
Voyage AI	0%	0%	0%	0%	0%	0%	100%	0%	0.2%
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

Agents are increasingly dominant, but they don't touch all categories of work equally. Software use cases in particular tend to have more agentic traffic.

The mix of work varies widely by lab. Software made up 72% of Moonshot AI's classified tokens but only 17% of Google's, where data work led at 31%. OpenAI was split almost evenly between data work (38%) and software (36%).

There are also specific model makers like TypeSafe (creator of Jev) and Perplexity that specialize their intelligence towards a particular class of work. In the case of Jev, 99% of token usage falls into the data category as it excels at making quick reads on classification tasks. There are likely more pockets of high-volume, narrow work that lend themselves to the specialist models as opposed to the more general intelligence at the frontier.

PART IV
The model race
84%
OF TOKENS IN NOV WENT TO MODELS LESS THAN 3 MONTHS OLD (FIG. IV.10)
FIG. IV.1
Open-weight share of tokens and spend

Excludes stealth models.

TOKENS
SPEND
Open-weight
Closed
0%
20%
40%
60%
80%
100%
Jan 2025
Jul 2025
Jan
Jul
Closed 22%
Open-weight 78%
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

In last year's report, we wrote that open-weight models had reached an equilibrium at roughly 30% of tokens. That didn't last.

In February, Kimi K2.5 and MiniMax M2.5 climbed to the top of our token leaderboard and pushed open-weight models past 50% for the first time. That lead faded in March when closed-weight releases from Xiaomi (MiMo-V2-Pro) and Alibaba (Qwen3.6 Plus) took turns in the top spot, knocking open-weight share back to 31%. Open-weight reclaimed the majority in late April and never gave it back, reaching 73% by the week of November 9 and 78% by the week of November 23.

While tokens shifted decisively to open-weight, spend stubbornly refused to follow. Open-weight models hovered near 10% of spend through March before nearly doubling in two weeks in July, from 15% to 29%. The catalyst was Moonshot AI's Kimi K3, which launched July 16 and by the week of July 27 had taken 8% of all spend on the platform, less than a percentage point behind Claude Opus 5.

To be clear, closed-weight models aren't shrinking. Spending on closed-weight models still grew nearly 6× from January to mid-November. They simply lost percentage share of a market growing even faster.

FIG. IV.2
DeepSeek leads open-weight tokens and spend, with Z.ai close behind on spend

Share of open-weight totals by model lab, stealth tokens excluded.

FULL PERIOD
LAST 8 WEEKS
DEC 2025–NOV 9
AUTHOR	TOKENS ↓	SPEND	REQUESTS
🇨🇳 DeepSeek	46.1%	31.3%	36.4%
🇨🇳 Z.ai	16.5%	30.6%	10.1%
🇺🇸 NVIDIA	7.6%	0.5%	2.1%
🇨🇳 Xiaomi	5.9%	1.5%	3.5%
🇨🇳 MiniMax	5.6%	2.5%	2.5%
🇨🇳 Moonshot AI	4.1%	20.8%	1.9%
🇨🇳 Tencent	2.9%	1.3%	3.9%
🇨🇳 Qwen	2.3%	5.3%	7.0%
🇺🇸 OpenAI	1.8%	1.7%	7.5%
🇺🇸 Google	1.4%	2.0%	8.2%
SOURCE: OPENROUTER
SHARE

It is a misconception that all open-weight models are low cost. Just as in the closed-weight ecosystem, open-weight models come in all shapes and sizes. Moonshot AI handled 4% of open-weight tokens yet captured 21% of open-weight spend. In October, a million tokens on Kimi K3 averaged $0.66 (blended effective rate), more than OpenAI's GPT-6.1 Sol at $0.53. Developers will happily pay higher prices for an open-weight model if the value is apparent.

DeepSeek led on both volume (46% of open-weight tokens) and spend (31%), with Z.ai nearly matching its spend on roughly a third of the tokens. At the other extreme sits NVIDIA: third in tokens, under 1% of spend, with Nemotron 3 Ultra averaging less than a penny per million tokens.

Seven of the top ten open-weight labs by tokens are based in China. Together they accounted for 83% of open-weight tokens over the full period and 87% in the last eight weeks. Where a model was developed is separate from where it runs. Once weights are published, any provider can serve them (see Part VI). American open-weight players have also moved closer together, with NVIDIA striking a non-exclusive licensing deal with Poolside for its technology in August.

FIG. IV.3
Top 13 open-weight model families

Share of open-weight tokens by month.

0%
25%
50%
75%
100%
Dec 2024
Mar 2025
Jun 2025
Sep 2025
Dec 2025
Mar
Jun
Sep
Other 3.6%
Gemma 0.8%
Qwen 1.8%
Hunyuan 1.4%
Kimi 4.5%
MiniMax 2.1%
MiMo 2.1%
Nemotron 5.7%
GLM 12%
DeepSeek 65%
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

In January 2025, Meta's Llama family accounted for a third of all open-weight tokens. By November 2026, it was below 0.1%. When Meta launched Muse Spark as a closed-weight model in April (while hinting at open-sourcing future versions), Llama had already fallen under 2%.

DeepSeek, by contrast, has proven to be the open-weight leader. Its open-weight share plunged from 30% in January to 17% in March, behind MiniMax, before V4 Flash landed in late April. That release kicked off a run of Flash models that carried DeepSeek to 65% by November. In the week of November 9, V4.1 Flash 1017 alone handled nearly half of all open-weight tokens.

Other open-weight surges proved much less durable. Xiaomi's MiMo family fell from 15% of open-weight tokens in January to 1% in February, and winter spikes from Kimi (19% in February) and MiniMax (22% in March) both failed to translate into enduring market share.

FIG. IV.4
The closed-model frontier race

Share of closed-model spend by lab. Monthly: models at 2% or more of closed spend in any month. Last 12 weeks: each lab's top three models in the last two weeks; the rest are Other.

MONTHLY
LAST 12 WEEKS
Anthropic
OpenAI
Google
xAI
0%
25%
50%
75%
100%
Dec 2024
Mar 2025
Jun 2025
Sep 2025
Dec 2025
Mar
Jun
Sep
xAI 2.9%
Google 25%
OpenAI 27%
Anthropic 44%
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

On the closed-weight side of the market, the dominance of Anthropic early in 2026 has given way to a competitive race in recent months.

Back in June, Anthropic held 68% of spend across the four closed-weight frontier labs (Anthropic, OpenAI, Google, and xAI). When OpenAI launched GPT-6 Astra on September 3, Astra grabbed 15% of the four labs' spend that month by itself, narrowing the race to 40% Anthropic and 39% OpenAI.

Anthropic answered three weeks later with Claude Opus 5.5, priced at $4 per million input tokens and $20 output (less than half of Astra's $10 and $50 list price). In October, Opus 5.5 took 23% of the four labs' spend on its own and lifted Anthropic back to 52%. Even after that rebound, OpenAI kept most of its year-long climb, ending the period at 27% (up from 12% a year earlier).

Google, which had languished for much of the year, found a spark in the last 30 days. A series of quality model launches led by Gemini 4 Neon vaulted the hyperscaler back into contention. It's fashionable on X to declare this or that lab “cooked” from time to time. The overriding pattern of 2026 shows you're only as good as your last great model.

The last-12-weeks view shows how quickly Google's spark caught. Google held 19% of the four labs' spend in the week of November 9 and 34% two weeks later, when Gemini 4 Neon alone took 12%. Over the same stretch, OpenAI fell from 36% in the week of November 2 to 22%. Anthropic stayed between 42% and 54% every week since October.

FIG. IV.5
Open-weight models win on volume, closed models win on spend

Top model for each task by share of tokens or spend. Click a group bar to see tasks.

SPEND
TOKENS
TASK GROUPS · SHARE OF SPEND
Software
46%
Data
17%
Media
12%
Information
10%
Creative
5.1%
Assistance
4.8%
Writing
4.1%
Retrieval
0.4%
Software
46% OF SPEND
Implementation · 47% of group
Claude Opus 5.5
27% OF TASK SPEND
Debugging · 20% of group
Claude Opus 5.5
23% OF TASK SPEND
Code review · 12% of group
Claude Opus 5.5
30% OF TASK SPEND
Testing verification · 6.7% of group
Claude Opus 5.5
32% OF TASK SPEND
Security assessment · 4.9% of group
GLM 5.3
31% OF TASK SPEND
Infrastructure devops · 3.6% of group
Claude Opus 5.5
45% OF TASK SPEND
Architecture requirements planning · 2.4% of group
Claude Opus 5.5
48% OF TASK SPEND
Code explanation documentation · 2.2% of group
Claude Opus 5.5
53% OF TASK SPEND
Refactoring optimization · 1.5% of group
Claude Opus 5.5
74% OF TASK SPEND
Database sql · 0.0% of group
DeepSeek V4.1 Flash 1017
100% OF TASK SPEND
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

That split between open-weight volume and closed-weight spend holds across nearly every category of work. From October 1 to November 30, DeepSeek V4.1 Flash 1017 led tokens in 29 of 37 tasks despite launching partway through the window, while Claude Opus 5.5 led spend in 18. Software implementation (the largest task by spend) shows the divide cleanly: V4.1 Flash 1017 took 33% of tokens, while Opus 5.5 took 3.5% of tokens and 27% of spend.

There are exceptions. Within software, in the security assessment, which involves evaluating your own code for vulnerabilities, open-weight models led on both tokens and spend. Media workloads (a hefty 12% of classified spend) went largely to dedicated specialists like Nano Banana 2 for images and Seedance 2.5 for video.

Perhaps the most surprising finding: in interactive roleplay, Claude Sonnet 4.5 still led spend at 17% more than a year after launch, outlasting several newer Claude releases. This suggests that there are categories of work where increased intelligence is less valuable than affinity for a given model, whether that's due to writing style or some other quirk of communication.

FIG. IV.6
The top coding model, week by week

The #1 model's weekly share of programming tokens (or spend), weeks of Dec 1, 2025–Nov 23. Requests classified as programming by topic classifier; the key names each leader.

TOKENS
SPEND
Grok Code Fast 1
Kimi K2.5
MiniMax M2.5
MiMo-V2-Pro
Qwen3.6 Plus (free)
Kimi K2.6
Hy3 Preview (free)
DeepSeek V4 Flash 0423
MiMo-V2.5
DeepSeek V4 Flash 0731
GLM 5.3 Flash
DeepSeek V4.1 Flash
DeepSeek V4.1 Flash 1017
Hy4 Flash
0%
20%
40%
60%
80%
100%
Jan
Apr
Jul
Oct
SOURCE: OPENROUTER
SHARE

No model held the top spot in coding tokens for long. Fourteen different models led coding tokens for at least one week. Grok Code Fast 1 led the first nine weeks, starting at 42% in the week of December 1, 2025. Xiaomi's MiMo-V2.5 had the longest run, leading 11 straight weeks from late May and peaking at 44%. Tencent's Hy4 Flash took 42% in the week of November 16.

Claude led coding spend in 44 of 52 weeks, but the leader's share shrank. Opus 4.5 took 74% of coding spend in mid-January. By the week of November 23, the top model, Gemini 4 Neon, held 17%. Only four non-Claude models led a week: GPT-5.2, Z.ai's GLM 5.2, GPT-6 Astra, and Gemini 4 Neon.

Claude models benefitted from a scattered landscape at the start of the year when many key competitors chose to focus on things other than agentic coding. By November, effectively all of the major labs have made programming capability the primary goal with each new model release.

FIG. IV.7
DeepSeek went from 3% to 36% of coding tokens, but Anthropic still takes the most coding spend

Share of programming tokens (or spend) by lab, 4-week rolling average. Ten largest labs.

TOKENS
SPEND
Xiaomi
DeepSeek
Anthropic
MiniMax
Z.ai
OpenAI
Moonshot AI
xAI
Google
Qwen
Other
0%
20%
40%
60%
80%
100%
Jan
Apr
Jul
Oct
Other 32%
Moonshot AI 3.7%
OpenAI 5.9%
Z.ai 9.2%
Anthropic 4.1%
DeepSeek 36%
Xiaomi 3.4%
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

Across all closed-weight spend, Anthropic held off OpenAI—but cracks in the coding market specifically appeared by early fall. Anthropic took 76% of coding spend in the week of January 19 and still held 63% through early July. By the week of September 28, OpenAI had passed it, 28% to 25% (four-week rolling averages). Anthropic retook the lead a week later as Opus 5.5 ramped up, reaching 39% by the week of November 9.

Coding tokens changed hands far more often: of the ten largest labs, seven led the group at some point during the year. DeepSeek climbed from 3% to 36% over the year, peaking at 38% in the week of November 9, and has led since late September.

Open-weight labs are taking a serious share of coding spend, too. In the week of November 9, Moonshot AI (13%), Z.ai (12%), and DeepSeek (9%) captured a combined 34% of coding spend, up from 4% in the week of December 1, 2025. That puts the three open-weight labs within five points of Anthropic's 39%. This augurs well for open-weight model economics in the future, given that agentic coding is the most well-established market for frontier AI.

FIG. IV.8
The smartest models are not always the most used

November share of OpenRouter tokens or spend. Dot size shows the other measure.

TOKENS
SPEND
Anthropic
OpenAI
Google
DeepSeek
Z.ai
Moonshot AI
Qwen
xAI
MiniMax
Xiaomi
Other
0.01%
0.1%
1%
10%
100%
0
10
20
30
40
50
60
70
INTELLIGENCE INDEX →
SHARE OF TOKENS (LOG) →
DeepSeek V4.1 Flash 1017
GLM 5.3-Flash
Claude Fable 5.2*
* launched during November, so the share covers part of the month
SOURCE: OPENROUTER
SHARE

2026 also saw an explosion of benchmarks, quantifying the performance of different models, harnesses, and combinations of the two on specific sets of tasks. Benchmarks proliferated at a more rapid clip than the models themselves and it seems as though new assessments launch daily.

However, benchmark leaderboards and real-world traffic tell very different stories. Of the ten highest-scoring models on the Artificial Analysis Intelligence Index, only Claude Opus 5.5 and Claude Sonnet 5.5 took more than 1% of OpenRouter tokens in November. (Six of the ten launched during November, so their shares cover only part of the month.) Opus 5.5 still led all models in spend, at 14%, showing that developers will pay up for frontier intelligence on high-value work.

Token volume is an imprecise measure of utility, but even as a proxy the gap between benchmark rankings and tokens is startling. DeepSeek V4.1 Flash 1017 ranked 19th on the index, with roughly half the score of the top model (Claude Fable 5.2), yet it and the original V4.1 Flash together handled more than a third of all tokens. Price explains a large part of the gap: $0.02 per million tokens on V4.1 Flash 1017 versus $0.59 on Opus 5.5 (blended effective rates), a difference of about 30×. Models that are capable enough at a fraction of the cost can win significant share.

FIG. IV.9
Model half-lives have gotten shorter

Weekly share of OpenRouter tokens for the 25 most-used models in 2026.

DeepSeek
Google
Anthropic
Z.ai
OpenAI
MiniMax
NVIDIA
Moonshot
Meta
TypeSafe
Apr
Jul
Oct
Jan
Gemini 2.5 Flash
Gemini 2.5 Flash Lite
gpt-oss-120b
DeepSeek V3.2
Gemini 3 Flash Preview
Claude Sonnet 4.6
Claude Opus 4.7
DeepSeek V4 Flash 0423
DeepSeek V4 Pro 0423
Nemotron 3 Ultra
MiniMax M3
GLM 5.2
GPT-5.6 Luna
Kimi K3
DeepSeek V4 Flash 0731
GLM 5.3
GLM 5.3 Flash
Muse Spark 1.3
Gemini 3.8 Flash
DeepSeek V4.1 Flash
Jev 1.13
GPT-6 Luna
Claude Opus 5.5
DeepSeek V4.1 Flash 1017
MiniMax M3.1 Flash
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

No model spends a full year at the top. Some barely get two weeks. GPT-5.6 Luna peaked at 18% of all tokens in the week of September 7 and lost more than half of that share by the week of September 21. Often the biggest threat is a model's own successor: DeepSeek V4.1 Flash hit 28% of tokens in the week of October 5, then fell to about 10% two weeks later as V4.1 Flash 1017 surged to about 20%.

Open-weight models do have one durability advantage: they can outlive their makers' deprecation schedules. DeepSeek retired V4 Flash from its own API when V4.1 Flash launched in September, yet third-party providers kept serving the weights, and V4 Flash 0731 still handled about 2% of all tokens in mid-November. With a closed-weight model, once the lab turns it off, it's gone.

FIG. IV.10
Tokens flow quickly to new models

Monthly share of tokens by model age.

0%
25%
50%
75%
100%
Nov 2025
Feb
May
Aug
Nov
23%
29%
28%
15%
4.9%
26%
21%
28%
19%
6.0%
12%
31%
28%
23%
5.4%
34%
24%
14%
22%
4.9%
36%
25%
18%
16%
4.3%
27%
34%
17%
17%
5.3%
30%
30%
21%
14%
4.9%
18%
51%
14%
13%
4.3%
24%
36%
26%
8.7%
4.6%
33%
33%
25%
4.4%
4.4%
44%
33%
16%
43%
38%
12%
30%
55%
11%
> 1 year 1.4%
6–12 months 3.5%
3–6 months 11%
1–3 months 55%
< 1 month 30%
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

Most traffic on OpenRouter now runs on models that didn't exist a quarter ago. By October, 82% of all tokens went to models less than three months old (up from 52% in November 2025), and 43% went to models less than a month old. Over the same stretch, models older than six months dropped from 19% of tokens to just 6%.

This combined with the increased pace of model launches means that each model has a narrower window in which to win and retain new users.

FIG. IV.11
Lab retention varies widely over time

Accounts using a lab N months after their first month, relative to month 1 (month 1 = 100%), cohorts by first month usage.

Methodology note
ALL LABS
ANTHROPIC
OPENAI
GOOGLE
DEEPSEEK
Z.AI
MOONSHOT AI
QWEN
XAI
MINIMAX
XIAOMI
LAB	MONTH 1	MONTH 2	MONTH 3	MONTH 4	MONTH 5	MONTH 6
DeepSeek	100%	53%	46%	47%	44%	41%
Google	100%	66%	53%	46%	41%	38%
Anthropic	100%	65%	52%	44%	40%	37%
OpenAI	100%	60%	45%	38%	33%	30%
Moonshot AI	100%	58%	45%	38%	33%	28%
xAI	100%	57%	43%	34%	29%	24%
Z.ai	100%	65%	43%	31%	22%	20%
Qwen	100%	34%	25%	21%	20%	19%
MiniMax	100%	41%	27%	33%	23%	19%
Xiaomi	100%	25%	21%	15%	15%	16%
SOURCE: OPENROUTER
SHARE

Among accounts that first tried a lab between December 2025 and April 2026, no lab had more than 41% as many active accounts in month six as in month one. DeepSeek led at 41%, followed by Google (38%) and Anthropic (37%), while Xiaomi was at just 16%. Indexing to month 1 sets aside accounts that tried a lab once and left. Trying a new lab on OpenRouter can be as simple as changing a model name, so many of those accounts were never intending to incorporate a model fully into their workflows.

The reference timeframe can also change conclusions. Z.ai had 65% as many active accounts in month 2 as in month 1, level with Anthropic and Google, but just 20% by month 6. DeepSeek did the opposite: it was at only 53% in month 2, then held steady and finished first.

DeepSeek's later cohorts held on even better. Accounts that joined in May and June (after V4 Flash launched) had 65% and 68% as many active accounts in month 3 as in month 1, ahead of Anthropic's 51% and 53%. The July cohort was the exception, at 53% against Anthropic's 56%.

FIG. IV.12
Launch cohorts have higher retention than users who come later

Share each weekly cohort still using the model N weeks after its first week.

LAUNCH-WEEK COHORT (LAB COLOUR)
LATER WEEKLY COHORTS
LATER-COHORT AVERAGE
CLOSED-WEIGHT MODELS
Claude Opus 5.5 ⤢
W4: 30% vs 19%
0%
20%
40%
60%
80%
W1
W10
W20
Claude Sonnet 5 ⤢
W4: 25% vs 14%
0%
20%
40%
60%
80%
W1
W10
W20
GPT-6 Sol ⤢
W4: 13% vs 9.5%
0%
20%
40%
60%
80%
W1
W10
W20
GPT-5.6 Luna ⤢
W4: 34% vs 11%
0%
20%
40%
60%
80%
W1
W10
W20
Gemini 3.8 Flash ⤢
W4: 35% vs 21%
0%
20%
40%
60%
80%
W1
W10
W20
Gemini 3.1 Flash-Lite ⤢
W4: 26% vs 21%
0%
20%
40%
60%
80%
W1
W10
W20
OPEN-WEIGHT MODELS
DeepSeek V4.1 Flash 1017 ⤢
W4: 44%
0%
20%
40%
60%
80%
W1
W10
W20
DeepSeek V4 Flash ⤢
W4: 32% vs 18%
0%
20%
40%
60%
80%
W1
W10
W20
Kimi K3 ⤢
W4: 21% vs 10%
0%
20%
40%
60%
80%
W1
W10
W20
Kimi K2.6 ⤢
W4: 16% vs 7.8%
0%
20%
40%
60%
80%
W1
W10
W20
GLM 5.3 Flash ⤢
W4: 28% vs 18%
0%
20%
40%
60%
80%
W1
W10
W20
GLM 5.2 ⤢
W4: 28% vs 14%
0%
20%
40%
60%
80%
W1
W10
W20
WEEKS SINCE EACH COHORT’S FIRST WEEK · SAME SCALES IN EVERY PANEL
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

Last year, we described the Cinderella "glass slipper" effect: when a new model fits a workload well, its earliest users tend to stick with it, while later adopters move on more quickly. This year's releases follow the same pattern. Across all 11 major 2026 models with enough data to compare, launch-week users were more likely than later cohorts to still be active four weeks after starting (34% versus 11% for GPT-5.6 Luna, and 21% versus 10% for Kimi K3).

So when are these early adopters convinced to switch models? It's most common when a successor model in the same family arrives. DeepSeek V4 Flash held about 20% of its launch-week users for three straight weeks before V4 Flash 0731 launched on July 31. By the week of August 10, that share was down to 14%. GPT-5.6 Luna followed the same curve: its active launch-week share fell by about a third between the weeks of September 14 and September 28, right across GPT-6 Luna's September 22 launch.

It is easy to frame these model swapping decisions as a reflection of "loyalty" to one lab or another, but that may be the wrong frame for this market altogether. In October, accounts spending at least $10,000 a month used an average of 44 models, up from 23 in June. At the high end of the market, customers are running dozens of models side by side and rotating new releases in as they ship.

PART V
Price per million tokens
−84%
BLENDED PRICE PER 1M PAID TOKENS, JAN TO NOV 2026
FIG. V.1
Blended price per 1M tokens fell 84%

Weekly spend per 1M paid tokens, Jan–Nov.

OVERALL
OPEN / CLOSED
$0
$0.20
$0.40
$0.60
$0.80
Apr
Jul
Oct
Blended price $0.14
SOURCE: OPENROUTER
SHARE

In the first full week of January 2026, a million paid tokens on OpenRouter cost users an average of $0.88. By the week of November 23, that same million tokens cost $0.14, a drop of 84%.

Blended prices hovered between $0.60 and $0.80 through the spring, then broke sharply downward in mid-summer, falling from $0.57 in the week of July 13 to $0.28 by early September before grinding down to $0.14 by late November.

FIG. V.2
Why has price per token fallen?

Decline in blended price per 1M tokens split into component parts.

Methodology note
$0
$0.25
$0.50
$0.75
$0.88
Jan 5
−33%
Caching
−28%
Shift to
open-weight
−16%
Input-heavy
mix
−3%
Newer models
+1%
List price
cuts
<1%
Billed vs
list price
$0.17
Nov 9
SOURCE: OPENROUTER
SHARE

There is a seemingly easy story to tell here, one in which labs slashed their list prices in a race to the bottom. And we have seen model makers cut prices on successor models, sometimes dramatically (Haiku 4.5 to Haiku 5.5 fell 85% at a constant token mix, for instance).

Across all AI usage, though, these cheaper successors did little to move prices. Instead, three structural shifts in the traffic itself did almost all of the work: prompt caching accounted for 33 percentage points of decline (as the cached share of paid input jumped from 28% to 85%), traffic migrating to open-weight models accounted for 28 points, and a more input-heavy traffic mix accounted for 16 points.

Newer models launching at lower prices shaved just 3 points off the total. In this view, "newer models" captures traffic moving to successor models or switching to cheaper models within a group; “list price cuts” captures the same model on the same provider getting cheaper.

Launch prices for new models did often fall, but not uniformly. Moreover, the mix of traffic between expensive and cheaper models varied greatly over the year. Moving volume toward cheaper open-weight models pulled the platform average down dramatically, while pricier releases and upmarket shifts at several labs absorbed much of the savings from lower successor prices.

FIG. V.3
Inference providers improved agentic cache rates dramatically

Each bubble is an inference provider, open-weight models only. Agentic cache rate is the cached share of agentic prompt tokens. Providers with 5B+ agentic prompt tokens and at least 10% cache rate.

Under 70% cache
70–89% cache
90%+ cache
JAN
PLAY
January
10%
20%
30%
40%
50%
60%
70%
80%
90%
100%
0
20T
40T
60T
80T
Agentic cache rate →
Tokens served per month →
Median: 55%
Novita
DeepSeek
Chutes
Google
Minimax
Z.AI
BUBBLE SIZE SHOWS THE NUMBER OF MODELS SERVED.
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

Agentic cache turned out to be a bigger cost lever than any cut to list prices. Across the open-weight inference ecosystem, providers raced to pull that lever. In January, only 14 open-weight providers met our threshold for meaningful agentic traffic, and their median cache rate sat at 55%. Only one provider (DeepSeek itself) had crossed 80%.

By November, the field had expanded fivefold to 75 providers, and the median agentic cache rate had climbed to 91%. Sixty-one of those 75 providers were above 80%, and 41 topped 90%, led by DeepSeek (99%), Databricks (98%), Pareto Inference (98%), and Inferact vLLM (96%). Some of the individual turnarounds were dramatic: SiliconFlow went from 16% in January to 91% in November, and NVIDIA climbed from 11% in June to 91% by November.

Had agentic cache rate remained flat over the year, OpenRouter customers would have been hit with hundreds of millions in increased costs.

FIG. V.4
Open-weight tokens grew faster and prices declined further

Change in weekly paid tokens, total spend, and price per token, indexed to the week of Jan 5.

Open-weight
Closed-weight
TOKENS
1×
2×
5×
10×
20×
50×
100×
Apr
Jul
Oct
123×
15×
SPEND
1×
2×
5×
10×
20×
Apr
Jul
Oct
26×
6.4×
PRICE PER TOKEN
0.20×
0.50×
1×
Apr
Jul
Oct
0.42×
0.21×
SOURCE: OPENROUTER
SHARE

The second driver of token price decline was a classic mix shift. Between early January and late November, paid open-weight tokens exploded 123×, compared with 15× for closed-weight models. Paid spend followed the same direction on a smaller scale, growing 26× for open-weight models and more than 6× for closed-weight.

Both sides of the market got much cheaper on their own: blended price per token fell 79% for open-weight models and 58% for closed-weight. Yet the overall platform price fell 84%, more than either group individually. Because open-weight models started much cheaper and grew about eight times faster in volume, the shift of traffic toward them pulled the platform average down faster than either group's own price fell.

FIG. V.5
Agentic keys now send 94 input tokens per output token

Paid input tokens divided by output tokens, split by key type.

Agentic
Mixed
Human
All
5
10
20
50
100
INPUT TOKENS PER OUTPUT TOKEN
Apr
Jul
Oct
Agentic 94
All 46
Mixed 24
Human 8.8
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

The third big driver comes from the shape of agentic traffic. Because output tokens cost several times more than input tokens (and 28× as much as cached input), sending more input for every token of output mechanically lowers a customer's blended price.

Across all paid traffic, the ratio of input to output tokens roughly quadrupled, from 11.5 in early January to 45.7 by late November. Human keys experienced almost none of that shift as they hovered around 8 input tokens per output token all year. Agentic keys drove essentially the entirety of the change from an average of 61 input tokens per output token in January to 94 in November.

FIG. V.6
7 of 11 successor models launch at lower list prices

List price per 1M tokens of each family’s most-used January model and its November successor, priced at the January platform input, output, and cache mix.

Jan 2026 model
Successor, Nov 2026
$0.10
$0.20
$0.50
$1.00
$2.00
$5.00
Haiku 4.5 → Haiku 5.5
−85%
GPT-5 mini → GPT-6 Luna
−68%
V3.2 → V4.1 Flash 1017
−37%
Sonnet 4.5 → Sonnet 5.5
−34%
Opus 4.5 → Opus 5.5
−20%
Gemini 3 Pro → Gemini 4 Argon
−20%
GPT-5.2 → GPT-6.1 Sol
−10%
M2.1 → M3
+4%
GLM 4.7 → GLM 5.3
+36%
Gemini 3 Flash → Gemini 3.8 Flash
+38%
Kimi K2 → Kimi K3.1 Pro
+175%
SOURCE: OPENROUTER
SHARE

Finally we arrive at list prices themselves. Model labs rarely discount an existing model. They prefer to reset pricing when they ship a successor. Across 11 major model families (comparing each family's top January model to its November successor at January's platform token mix), seven launched cheaper.

The steepest cuts landed in the smaller, high-volume tiers: Haiku 5.5 led the way at 85% below Haiku 4.5 ($1.08 to $0.16 per million tokens), GPT-6 Luna launched 68% below GPT-5 mini ($0.33 to $0.11), and DeepSeek V4.1 Flash 1017 arrived 37% below V3.2 ($0.25 to $0.16). Even Anthropic's flagship tiers stepped down, with Sonnet 5.5 down 34% and Opus 5.5 down 20%.

Prices can and do increase as well, as labs push upmarket with more capable releases. Moonshot AI's Kimi K3.1 Pro launched 175% higher than Kimi K2 ($0.69 to $1.91), Gemini 3.8 Flash rose 38% over Gemini 3 Flash, and Z.ai's GLM 5.3 climbed 36% above GLM 4.7.

FIG. V.7
Each lab saw prices fall for different reasons

Blended price per 1M paid tokens by lab. The model category combines list price cuts, the open vs. closed mix, and newer models.

OPENAI · $0.72 → $0.31 (-57%) ⤢
$0
$0.20
$0.40
$0.60
$0.72
Jan 5
−14%
Models
−24%
Caching
−29%
I/O mix
+10%
Billed
vs list
$0.31
Nov 9
ANTHROPIC · $2.72 → $0.82 (-70%) ⤢
$0
$1.00
$2.00
$2.72
Jan 5
−30%
Models
−39%
Caching
−2%
I/O mix
+1%
Billed
vs list
$0.82
Nov 9
GOOGLE · $0.72 → $0.52 (-27%) ⤢
$0
$0.25
$0.50
$0.75
$0.72
Jan 5
+9%
Models
−17%
Caching
−16%
I/O mix
−3%
Billed
vs list
$0.52
Nov 9
DEEPSEEK · $0.34 → $0.034 (-90%) ⤢
$0
$0.10
$0.20
$0.30
$0.34
Jan 5
−43%
Models
−33%
Caching
−10%
I/O mix
−5%
Billed
vs list
$0.034
Nov 9
Z.AI · $0.39 → $0.12 (-70%) ⤢
$0
$0.20
$0.40
$0.39
Jan 5
−30%
Models
−28%
Caching
−10%
I/O mix
−2%
Billed
vs list
$0.12
Nov 9
MOONSHOT · $0.63 → $0.44 (-30%) ⤢
$0
$0.50
$1.00
$0.63
Jan 5
+62%
Models
−48%
Caching
−42%
I/O mix
−1%
Billed
vs list
$0.44
Nov 9
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

Every major lab saw price per 1M tokens fall in 2026, yet no two labs got there the same way.

DeepSeek saw the sharpest drop of all, dropping 90% from $0.34 to $0.03 per million tokens, driven by cheaper new releases (−43 percentage points of the change) and a massive leap in caching (its cache rate jumped from 8% to 91%).

Anthropic fell 70% ($2.72 to $0.82) and is a great example of the interplay between price cuts and token traffic. List price declines on Haiku 5.5, Sonnet 5.5, and Opus 5.5 combined to cut prices by 31 points (led by Opus at -18 points). Meanwhile, traffic shifted in both directions at once. On the expensive end, Opus grew from 30% to 47% of Anthropic's tokens (and even pricier Fable took 6%). However, cost-effective Haiku also more than doubled from 11% to 24%, leaving family mix at effectively zero.

Moonshot AI moved upmarket with Kimi K3 and K3.1 Pro added 62 percentage points to its price change, yet higher cache rates (37% to 91%) and input-heavy coding traffic pulled its effective price down 30% anyway ($0.63 to $0.44).

Google fell the least, down 27% ($0.72 to $0.52), held back by pricier newer models (+9 points) and a smaller caching gain (29% to 51%) across its more human-heavy traffic.

FIG. V.8
Agentic traffic saw larger price declines than human traffic

Blended price per 1M paid tokens split by API key type.

AGENTIC KEYS · $1.00 → $0.12 (-88%)
$0
$0.50
$1.00
$1.00
Jan 5
−32%
Caching
−34%
Open-
weight
−3%
I/O mix
−18%
Newer
models
−1%
Billed
vs list
$0.12
Nov 9
HUMAN KEYS · $0.82 → $0.41 (-50%)
$0
$0.25
$0.50
$0.75
$0.82
Jan 5
−9%
Caching
−14%
Open-
weight
−4%
I/O mix
−24%
Newer
models
<1%
Billed
vs list
$0.41
Nov 9
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

Splitting the price drop by key type shows how agentic traffic flipped from the most expensive workload on OpenRouter to the cheapest.

In the first week of January, agentic keys paid $1.00 per million tokens, more than human keys at $0.82. By November, agentic keys were down 88% to $0.12, less than a third of what human keys paid. For agentic keys, the move to open-weight models and higher cache rates carried almost equal weight. Human keys saw much smaller gains from caching and open-weight models, relying mainly on newer models (-24 points) for their savings.

FIG. V.9
Media creation remains costly per 1M tokens

Share of classified tokens vs. average price per 1M tokens. Bubble size shows the number of requests.

Software
Data
Information
Assistance
Writing
Creative
Retrieval
Media
0.1%
1.0%
10%
$0.10
$1.00
$10
PRICE PER 1M TOKENS
SHARE OF TOKENS
Classification tagging
Extraction
Embedding
Drafting
Context grounded qa
Translation localization
Debugging
Evaluation
Image generation editing
Service issue resolution
Creative writing
Analysis
Math logic
Video generation
Database sql
Visualization
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

Across 39 tasks in our taxonomy, effective token prices span more than two orders of magnitude, from $0.05 per million tokens for embeddings to $10.87 for speech transcription.

Most high-volume text work clusters in a tight band between $0.07 and $0.28 per million tokens. Software implementation (the largest task, at 18% of classified tokens) averaged $0.15, debugging averaged $0.12, and classification and tagging (the second largest, at 16%) averaged $0.10.

Media workloads sit in an entirely different price regime: image generation averaged $3.15 per million tokens, video generation $6.32, speech synthesis $9.53, and speech transcription $10.87. Media accounted for 12% of classified spend despite generating barely 1% of tokens.

Among pure text workloads, math and logic is the lone outlier at $1.01 per million tokens, more than 6× the blended price of software implementation. It appears solving advanced math requires heavy use of frontier models and long reasoning traces.

FIG. V.10
The cheapest model in a lab’s family is not always the most used

Models with paid traffic for the ten largest labs, Oct 5–Nov 1.

Methodology note
$0.001
$0.01
$0.10
$1.00
$10
$100
Blended price per 1M tokens (log) →
xAI
Grok 4.7
Anthropic
Claude Opus 5.5
Moonshot AI
Kimi K3
Google
Gemini 3.8 Flash
OpenAI
GPT-6 Luna
Qwen
Qwen3.8 Flash
Z.ai
GLM 5.3 Flash
DeepSeek
DeepSeek V4.1 Flash
Xiaomi
MiMo-V2.6-Flash
MiniMax
MiniMax M3.1 Flash
Dashed line: lab’s average price, weighted by tokens · bubble size = tokens
SOURCE: OPENROUTER
SHARE

These are the ten largest labs on OpenRouter by tokens. Average prices (on a token-weighted basis) span a 36× range, from $0.98 per million paid tokens at xAI and $0.86 at Anthropic down to $0.027 at MiniMax.

At six of the ten labs, traffic pools at the very bottom of the price ladder. MiniMax M3.1 Flash ($0.003 per million tokens) carried 81% of MiniMax's tokens in the four weeks to November 1. DeepSeek's two cheapest Flash releases ($0.023 and $0.038) combined for 84% of its 230 trillion tokens. Even OpenAI, with an enormous catalog of 53 paid models stretching from $0.05 to $19.25, follows the same pattern: its cheapest model, GPT-6 Luna ($0.052), accounted for 45% of its tokens.

But some labs see much less correlation between price and token volume. At Anthropic, the flagship Claude Opus 5.5 ($0.85) handled 47% of the lab's tokens, three times the share of Haiku 5.5. Google's top model, Gemini 3.8 Flash ($0.48, 28% of its tokens), sits well above its cheaper Gemma and Flash Lite options, while Grok 4.7 ($0.89) carried two-thirds of xAI's volume.

Most shockingly, Moonshot AI's Kimi K3 ($0.66) drove 70% of its tokens. An open-weight lab averaged a higher blended price ($0.59) than both Google ($0.56) and OpenAI ($0.36). The automatic assumption that open-weight implies cheap and closed-weight denotes expensive is less and less applicable these days.

FIG. V.11
Tokens up 52× in 2026, spend up 8.4×

Weekly paid tokens, spend, and average price per token, indexed to the week of Jan 5 (1×), through the week of Nov 23.

Methodology note
Tokens
Spend
Price per token
1×
10×
Apr
Jul
Oct
Tokens 52×
Spend 8.4×
Price per token 0.16×
SOURCE: OPENROUTER
SHARE

For the first nine months of 2026, AI resembled a textbook case of the Jevons paradox. As blended token prices fell, developers kept finding new workflows to automate, pushing aggregate spending up alongside token usage. From the week of January 5 to the week of November 23, paid tokens grew 52×, price per token fell 84%, and total paid spend climbed 8.4×.

There's been a bit of a wobble since. Weekly paid spend reached 8.2× January in the week of October 5 and then flattened for six weeks, sitting at 7.6× on November 16 even as paid tokens rose from 31× to 44×. Spend only passed its October level in the last week of November. Viewed in a month-over-month growth perspective, the divergence is stark: spend growth hovered in low-single digits by late November while token growth stayed at 33%.

There's a distinct possibility that developers and businesses simply got more disciplined about AI budgets after months of rapid expansion, or that ultra-cheap agentic models like DeepSeek V4.1 Flash 1017 temporarily absorbed demand that would otherwise have gone to pricier tiers. We've seen this before. Weekly spend also stalled for about six weeks in October and November 2025, and for about seven weeks at the end of 2024. Both times it roughly quadrupled over the next four months.

Jevons paradox holds that added aggregate consumption can more than offset initial savings—but it doesn't say over what timeframe. We may see this relationship between spending, tokens, and price change drastically over time and yet still fulfill the paradox's definition in the long run.

PART VI
Inference marketplace
65 → 108
INFERENCE PROVIDERS SERVING TRAFFIC, DEC 2025 VS. NOV 2026
FIG. VI.1
Open-weight traffic is served by ever more providers

Providers serving each open-weight model with traffic, monthly. The purple dashed line is the 90th percentile: only one in ten open-weight models has more providers.

Weighted by tokens
Average model
90th percentile
0
10
20
30
40
PROVIDERS
Jan 2025
Jul 2025
Jan
Jul
Weighted by tokens 38
90th percentile 11
Average model 4.41
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

Once a lab publishes its weights, anyone with GPUs can compete to serve them. In November, 50 different providers served DeepSeek V4.1 Flash 1017 on OpenRouter.

Between December 2025 and November 2026, the number of inference providers serving traffic on OpenRouter grew from 65 to 108. Those providers are not spread evenly across the catalog. The average open-weight model went from 3.3 providers in December to 4.4 in November. Weight that same average by token volume, however, and it quadrupled from 9 providers to 38.

Inference clouds are following the same power law as developers in many ways. Rather than hosting an expanding long tail of releases, providers are swarming the handful of blockbuster open-weight models where agentic volume lives today.

This is a double-edged sword, of course. While it's impressive to watch cost fall and quality rise in the most competitive inference markets, there is some worry that new models will fail to make an impact simply due to lack of available compute.

FIG. VI.2
DeepSeek V4.1 Flash 1017 has 50 providers and a 17× price range

Effective price per 1M tokens by provider serving DeepSeek V4.1 Flash. One bubble per provider; size = total tokens.

$0.01
$0.02
$0.05
$0.10
Weighted average $0.019
PRICE PER 1M TOKENS (LOG) · CHEAPER ← → PRICIER
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

One model, 50 providers all serving the exact same weights. It'd be reasonable to assume that prices would converge on a single commodity rate, but that hasn't taken place. Between October 31 and November 30, effective prices spanned nearly 17×, from $0.0064 to $0.107 per million tokens, with a token-weighted average of $0.019.

Open-weight inference is not a simple race to the lowest sticker price. Speed, uptime, cache hit rates, and available capacity in combination decide where requests are routed. Minute-to-minute swings in performance can also send tokens to new providers on a dime. Then there's the added layer of capacity, as almost no single provider can handle the entire inference load by itself.

FIG. VI.3
The models with high traffic have the most provider attention

Open-weight models by cost and provider count; bubble size = total tokens.

DeepSeek
Z.ai
NVIDIA
MiniMax
Moonshot AI
Qwen
OpenAI
$0.0001
$0.001
$0.01
$0.10
$1.00
0
10
20
30
40
PROVIDERS
PRICE / 1M
Nemotron 3 Ultra
DeepSeek V4 Flash 0731
GLM 5.3
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

Perhaps unsurprisingly, models with strong token traffic are the most attractive for inference providers to serve.

Yes, the most crowded models are often remarkably cheap: DeepSeek V4.1 Flash (41 providers at $0.04), DeepSeek V4.1 Flash 1017 (38 providers at $0.02), and GLM 5.3 Flash (42 providers at $0.06).

But low prices aren't what draw the crowd. GLM 5.3 had the most providers on the platform (43) and still averaged $0.22, while Kimi K3 drew 24 providers at $0.59. Meanwhile, some of the cheapest models on OpenRouter—tiny specialists under a fifth of a cent per million tokens—ran on just one or two providers.

Price still matters at launch: a new model (and its providers) needs a competitive price per token to be considered for developer workloads at all. Once a model wins traffic, though, providers follow the volume, whatever it costs.

FIG. VI.4
No single provider has a permanent lead

Rank among the top providers by share of open-weight tokens served monthly on OpenRouter.

Dec 2025
Feb
Apr
Jun
Aug
Oct
Nov
2. DeepSeek
7. Novita
4. Nvidia
1. DeepInfra
6. Minimax
3. Together
5. Relace
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

Topping the open-weight provider leaderboard on any given day is tough. Over a full year, the leaderboard sees a lot of variety.

Among the seven largest open-weight inference providers in recent months, six held the number 1 spot for at least one month since last December. MiniMax led four months in the first half of the year before falling to sixth by November. Novita led in January, May, and July, then slid to seventh by October. Relace wasn't even in the top group until August, then vaulted straight to first in September, and sat fifth a month later. Even DeepInfra, who managed to open and close the period on top, dropped as low as fifth in between.

Every time a new flagship model launches, this ranking resets around whichever providers can spin up expansive, fast, well-cached capacity.

FIG. VI.5
The live marketplace incentivizes faster, higher quality tokens

Each dot is one provider endpoint, daily, Oct 11–Nov 30. Green zone = where the router sends the bulk of requests.

DEEPSEEK V4.1 FLASH 1017
GLM 5.3 FLASH
PLAY
OCT 17
PUBLIC LAUNCH
ALL MODELS
NOV 30
$0.01
$0.02
$0.05
$0.10
$0.20
$0.50
0
50
100
150
200
250+
Speed (tokens/sec) →
Price per 1M tokens (log) →
Most requests
November 30
8 of 58
ENDPOINTS IN THE GREEN ZONE
OCT 17: 3 OF 10
$0.002
PRICE CEILING AT 100 TOK/S
OCT 17: $0.026
58
ENDPOINTS SERVING THE MODEL
OCT 17: 10
27 of 51 providers were in the green zone at least one day in November.
SOURCE: OPENROUTER
SHARE

To see why those rankings churn so quickly, it helps to look to the details of how requests get routed. Until October, OpenRouter's default router ranked providers primarily on input token price. That pushed prices down, but with some unintended consequences: cheap endpoints won traffic even if they became slow or unreliable and a low input price didn't always translate into a low effective cost once cached and output tokens were counted.

In late October, we rebuilt the router around a simple question: what does a good answer actually cost? Instead of sticker price alone, the new routing algorithm tracks each endpoint's real-time Routing Cost across realized effective price (including cache hit rates), speed (time to first token and throughput), reliability, rate limits, and output quality (such as well-formed tool calls).

The green zone above shows that marketplace incentive in motion. Endpoints inside the zone (within 1.3× of the best endpoint's expected total cost) capture the bulk of requests, which means a faster, more reliable provider can charge more and still win volume. After the new router rolled out across 100% of traffic in mid-October and expanded to all models in early November, the competitive band tightened dramatically.

Providers responded. On both models, roughly half of all active providers (27 of 51 on DeepSeek V4.1 Flash 1017, and 22 of 41 on GLM 5.3 Flash) broke into the green zone on at least one day in November. That's even more impressive when you consider that the green zone itself has shifted down and to the right, requiring higher speeds and lower all-in price per token across the board.

We expect that future iterations of the routing incentive structure will continue to drive prices down across open-weight models and reward the best inference providers with a higher share of potential tokens.

PART VII
AI in organizations
3.2 → 4.6
AVERAGE MODELS USED PER PAID ACCOUNT, JAN VS. NOV 2026
FIG. VII.1
The most multi-model AI startups now use 19 models a month

Distinct models (or labs) each paid account used per calendar month, Jan–Nov 2026, by customer type.

Methodology note
MODELS PER ACCOUNT
LABS PER ACCOUNT
AI STARTUPS
0
5
10
15
20
MODELS PER ACCOUNT
Apr
Jul
Oct
19
9
4
2
ENTERPRISE
0
5
10
15
20
MODELS PER ACCOUNT
Apr
Jul
Oct
18
8
3
1
DEVELOPERS
0
5
10
15
20
MODELS PER ACCOUNT
Apr
Jul
Oct
11
5
2
1
SOURCE: OPENROUTER
SHARE

As may be expected of OpenRouter users, single-model accounts are few and far between. Between January and November 2026, the average paid account on OpenRouter expanded from 3.2 models to 4.6.

Even at the median, multi-model routing is already the norm: the typical startup ran 4 models across 3 labs in October and the typical enterprise ran 3 models across 2 labs.

By November, the top tenth of startups (90th percentile) were routing across 19 models and 8 labs in a single month, up from 15 models and 7 labs in January. The top tenth of enterprises climbed right alongside them, rising from 14 models to 18.

Even as the number of models per company rises, organizations will often keep the majority of their usage on a single model. This hub-and-spoke approach, where one model serves as the "daily driver" and others fan out to specific workloads, applies to about 60% of the organizations on OpenRouter today.

FIG. VII.2
57% of enterprises used more tokens in November than June, yet nearly a third saw spending fall

Enterprise accounts (managed accounts and organizations with 500+ employees) with $100 in spend in June and November. An account spent more if its spending rose at least 10%.

ENTERPRISES
STARTUPS
FEWER TOKENS THAN IN JUNE · 43%
Spent the same or less
94% · 1,101
Spent more
6.1% · 71
43%
57%
2,734
accounts
MORE TOKENS THAN IN JUNE · 57%
Spent the same or less
31% · 488
Spent more
69% · 1,074
SOURCE: OPENROUTER
SHARE

In a more narrow experiment, we tracked 2,734 enterprise accounts that spent at least $100 in June, were still paying in November, and moved their daily paid token volume by at least 10% in either direction. 57% of those accounts sent more tokens per day in November than they did in June. Yet 31% of those growing accounts spent the same or less to do it.

Startups were close behind: 52% sent more tokens in November than in June, and a third of those growing startups spent the same or less.

This is the payoff of a competitive multi-model market: AI usage can grow substantially while spend growth slows or even reverses.

FIG. VII.3
Which limits do organizations care about most?

Share of guardrails by customer type.

	SPEND LIMIT	ENFORCE ZDR	CONTENT / PII FILTER	MODEL ALLOW/BLOCK	PROVIDER ALLOW/BLOCK	DATA REGION
Large orgs	49%	37%	24%	27%	25%	4.0%
Startups	46%	32%	25%	26%	27%	3.9%
Developers	45%	24%	29%	26%	20%	1.6%
Hobbyists	27%	19%	15%	19%	38%	0.7%
SOURCE: OPENROUTER · DATA THROUGH NOV 30
SHARE

Spend limits are the universal starting point, appearing in nearly half of all guardrails set by large organizations (49%), startups (46%), and developers (45%). Outside of simple spend caps, customers differ widely in their utilization of more targeted restrictions.

Large organizations lean heavily on zero data retention (ZDR; 37% of their guardrails), followed by model allow/block lists (27%) and provider controls (25%). Hobbyists reverse that order, putting provider allow/block lists first at 38% while enforcing ZDR in fewer than one in five guardrails.

Strict data-region pinning remains rare everywhere, showing up in just 4% of guardrails even at large organizations (although demand for in-region routing has spiked in recent months).

FIG. VII.4
Spend limits are common and rarely reached

100,000+ guardrails set a spend limit in October and % that hit said limit.

Reached limit
Within 20% of limit
Below 80%
Daily
89%
7.6% reached limit · 3.2% within 20% of limit
Weekly
92%
4.4% reached limit · 3.8% within 20% of limit
Monthly
95%
2.0% reached limit · 2.8% within 20% of limit
SOURCE: OPENROUTER

43% of the 247,000 guardrails on OpenRouter set a spend limit. Yet in October, almost none of the active API keys under those limits ever tripped them.

95% of spend-limited API keys stayed below 80% of their ceiling and only 2% actually hit it.

Perhaps the spend limits themselves are affecting usage within these guardrail accounts, but it's more likely that they are acting like circuit breakers. They exist to prevent unintended worst-case failures without throttling normal production traffic.

FIG. VII.5
ZDR is a prerequisite for more and more usage

Accounts with ZDR enforcement (current setting), monthly share.

Zero Data Retention (ZDR), which limits routing to inference providers that have committed not to log or retain prompts and completions, has become a default part of the enterprise AI approach.

The small sliver of accounts with ZDR enabled accounted for 16% of all tokens on OpenRouter and 22% of total spend (up from 9% of spend a year earlier).

ZDR is no longer a niche compliance feature. More than a fifth of every dollar spent on OpenRouter now comes from accounts with ZDR enabled. For inference providers chasing high-value enterprise workloads, supporting ZDR is a prerequisite rather than a differentiator.

PART VIII
Data and methodology
3.13Q
TOKENS AND 209B GENERATIONS, DEC 2025–NOV 2026
FIG. VIII.1
Year over year, tokens grew 2,365% and generations 595%
FIG. VIII.2
Definitions
