from lib import *
TITLE='Slide 10 – Agents: page-by-page visual walkthrough'
SHORT='Slide 10 · Agents, chat templates, ReAct, MCP'
BANNER='🛠️ Slide 10 — Agent Basics: Chat Templates, ReAct, Actions, MCP (43 pages)'
INTRO='Page-by-page walkthrough of SRSL_10: rational agents and PEAS → LLM as agent → messages and chat templates → thoughts/ReAct → actions (JSON vs code agents, stop-and-parse) → frameworks → Model Context Protocol (MCP).'
OUT='SLIDE10_VISUAL.html'
CHFILES=['ch10.js']
G=[]
def g(a,b,t,imp,h): G.append((a,b,t,imp,h))

g(1,3,'What is an agent? The rational-agent standard model','r',
 lay('An agent is a "doer": it looks at the world, decides, acts, and keeps going on its own — like a thermostat, but smarter. A <b>rational</b> agent picks the action with the best (expected) outcome.')
 +ul('Latin <i>agere</i> = to do. Computer agents additionally: operate <b>autonomously</b>, <b>perceive</b> the environment, <b>persist</b> over time, <b>adapt</b>, create and pursue <b>goals</b>.','Standard model of AI (Russell &amp; Norvig): AI is about <b>rational action</b> — best outcome, or best <i>expected</i> outcome under uncertainty.','Refinements: perfect rationality is limited by <b>computational intractability</b>; machines should pursue objectives that <b>benefit humans</b> (alignment) rather than fixed objectives.')
 +say('"A rational agent maximises expected performance: it maps percepts to actions — the agent function — under limited computation."'))

g(4,4,'PEAS: specifying an agent task','r',
 tbl(['Letter','Meaning','Self-driving taxi','Customer-service LLM agent'],[['P','Performance measure','safe, fast, legal, comfortable','issue resolved, customer satisfaction, cost'],['E','Environment','roads, traffic, pedestrians','tickets, CRM database, user chat'],['A','Actuators','steering, brake, horn','send reply, refund tool, create ticket'],['S','Sensors','camera, GPS, lidar','user messages, tool outputs, order data']])
 +mem('Once PEAS is given you can define the <b>agent function</b> (percept history → action) and choose an agent architecture.')
 +trap('PEAS describes the <b>task environment</b>, not the agent\'s internals.'))

g(5,9,'LLM as agent; horizontal vs vertical agents; trend','o',
 ul('Compound systems used hard-coded rules; with better <b>LLM reasoning</b> the LLM can be the <b>controller</b>: give it sensors (read documents, search) and actuators (tools) → "digital colleague".')
 +cmp_('Horizontal agents','<p>generalists, broad knowledge, many tasks, accessible, weaker in complex domain-specific work</p>','Vertical agents','<p>tailored to an industry/task, deep domain knowledge and integration with domain tools/DBs; accurate but expensive and complex</p>')
 +ul('Choosing: align with <b>strategic objectives</b>, use-case complexity, data availability, integration needs; hybrids work best; prerequisites: data management, continuous learning, human expertise in the loop.','Trend: agents as "SaaS but more autonomous"; productivity, new business models.'))

g(10,13,'Messages, special tokens, system/user/assistant roles','r',
 lay('The chat window looks like a conversation, but the model only ever sees <b>one long string of tokens</b>. A <b>chat template</b> is the recipe that glues the messages together with special marker tokens.')
 +tbl(['Role','Purpose'],[['<b>system</b>','persistent instructions: persona, behaviour, constraints (set once, first)'],['<b>user</b>','the human\'s input'],['<b>assistant</b>','the model\'s replies (and, for agents, tool calls)'],['tool','results returned from tools (in function-calling formats)']])
 +ul('Chat templates <b>preserve conversation history</b> → the model sees the full context in every request (the API itself is stateless).','Special tokens mark where a message starts/ends: e.g. <code>&lt;|im_start|&gt;</code>, <code>&lt;|im_end|&gt;</code>.'))

g(14,19,'Chat templates, base vs instruct models, apply_chat_template','r',
 pre('SmolLM2 / ChatML:\n<|im_start|>system\nYou are a helpful AI assistant…<|im_end|>\n<|im_start|>user\nI need help with my order<|im_end|>\n<|im_start|>assistant\n…<|im_end|>\n<|im_start|>assistant   ← generation prompt: the model continues here')
 +tbl(['','Base / foundation model','Instruct (chat) model'],[['Trained on','raw text, next-token prediction','base + <b>SFT (+ RLHF)</b> on instruction/chat data'],['Behaviour','continues text','follows instructions, converses'],['Input format','free text','must use its <b>exact chat template</b>']])
 +ul('Different models use different templates (Llama 3.2 header tokens, Llama-2 <code>[INST] … [/INST]</code>, ChatML). A <b>wrong template degrades quality</b> — the model never saw that format.','<code>tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)</code> turns the message list into the prompt string — done in the backend of your app.')
 +trap('<code>add_generation_prompt=True</code> appends the open assistant header so the model writes the <b>reply</b>; without it the model may continue the user turn.')
 +'<p class="hint">Chapter 10 → chat-template renderer (ChatML / Llama-3 / Llama-2).</p>')

g(20,22,'Thoughts and the ReAct approach','r',
 tbl(['Type of thought','Example'],[['Planning','"break the task into 3 steps: gather data, analyse, report"'],['Analysis','"error message suggests wrong DB parameters"'],['Decision making','"given the budget I recommend the mid-tier option"'],['Memory integration','"user prefers Python"'],['Self-reflection','"last approach failed, try another"'],['Prioritisation','"fix the security issue first"']])
 +flow(['Thought','Action','Observation','Thought','…','Final answer'])
 +ul('<b>ReAct = Reasoning + Acting</b> (Yao et al. 2022): interleave verbal reasoning (Thought) with tool actions and observations in a loop until done.','Related prompting trick: "Let\'s think step by step" before decoding → decomposes the problem.')
 +say('"ReAct lets the model reason about what to do, call a tool, read the observation, and reason again — so reasoning is grounded in real information and actions are justified by reasoning."')
 +'<p class="hint">Chapter 10 → ReAct simulator.</p>')

g(23,26,'Actions, action types, stop-and-parse, JSON example','r',
 tbl(['Agent type','How actions are expressed'],[['<b>JSON agent</b>','action as JSON: <code>{"action":"get_weather","action_input":{"location":"New York"}}</code>'],['<b>Code agent</b>','the LLM writes a Python code block that is executed externally'],['<b>Function-calling agent</b>','JSON agent fine-tuned to emit a dedicated message per call (native tool-calling API)']])
 +steps('<b>Generate</b> structured text describing the action (JSON/code).','<b>Stop</b>: the LLM must <b>stop generating</b> after the complete action (stop token) — otherwise it would hallucinate the tool result.','<b>Parse</b>: an external parser reads the action, picks the tool, executes it.','Append the <b>observation</b> to the prompt; let the LLM continue.')
 +why('The LLM only produces text; the "world" is touched by the harness. Stop-and-parse is the hand-over of control from LLM to agent.')
 +trap('Never let the model write the observation itself — it will invent plausible results.'))

g(27,30,'Code agents: advantages and disadvantages','o',
 cmp_('Advantages','<ul><li><b>Expressive</b>: loops, conditionals, nested functions</li><li>modular, reusable code</li><li>debuggable (syntax/runtime errors)</li><li>direct use of libraries/APIs</li></ul>','Disadvantages','<ul><li><b>Security</b>: code injection, side effects → sandbox!</li><li>more complex to generate/debug</li><li>execution overhead</li><li>dependency management and execution environment needed</li></ul>')
 +ex('Page 30: the agent writes <code>get_weather(city)</code> using <code>requests.get(api_url)</code> and returns <code>data.get("weather", …)</code> — one code block can fetch, branch on the status code, and format the answer, which a single JSON action cannot.'))

g(31,32,'Agent frameworks','y',
 ul('smolagents, LangChain, LlamaIndex, CrewAI … hide the plumbing of conversation, tools and actions; not needed for every LLM application.')
 +tbl(['A framework typically provides'],[['interface to the LLM engine'],['list of tools the agent may use'],['a <b>parser</b> that extracts tool calls from the LLM output'],['a <b>system prompt synchronised with the parser</b>'],['a memory system'],['error logging and retry to control LLM mistakes']])
 +mem('Next step in the course: the exercise — implement a simple agent with smolagents.'))

g(33,38,'MCP — Model Context Protocol: problem and architecture','r',
 lay('USB-C for AI tools: instead of a different plug (custom integration) for every tool × every model, there is <b>one standard connector</b>.')
 +tbl(['','Classic API integration','MCP'],[['Integration','individual, hard to scale, bound to endpoints','standardised protocol'],['Discovery','static','<b>dynamic discovery</b> of tools and resources'],['Reuse','custom client code per API','uniform structure, reusable, model-independent']])
 +tbl(['Component','Role'],[['<b>MCP host</b>','the AI application (Claude Desktop, Claude Code, IDE)'],['<b>MCP client</b>','created by the host; one dedicated connection per server'],['<b>MCP server</b>','program that provides context: registers <b>tools</b> (functions the model can call), <b>resources</b> (data it can read), prompt templates']])
 +ex('N models × M tools = N·M custom integrations without a standard; with MCP: N + M (each side implements the protocol once).')
 +say('"MCP is an open protocol that standardises how applications provide tools and data to LLMs: a host runs clients that connect to servers, which expose tools, resources and prompts discoverable at runtime."')
 +'<p class="hint">Chapter 10 → MCP diagram.</p>')

g(39,42,'MCP under the hood, advantages, limitations, conclusion','r',
 tbl(['Layer','Content'],[['Data layer','<b>JSON-RPC</b> messages; stateful protocol with optional sessions'],['Transport layer','<b>stdio</b> (local processes) or <b>Streamable HTTP</b> (remote)']])
 +cmp_('Advantages','<ul><li>reusable tool definitions</li><li>less boilerplate</li><li>central, clear interfaces</li><li>model- and provider-independent</li><li>unified tool ecosystem</li></ul>','Limitations','<ul><li>tools must be cleanly defined and documented</li><li><b>security and access concepts</b> must be clarified</li><li>versioning / compatibility</li><li>overhead of an extra abstraction layer</li></ul>')
 +trap('<b>MCP is an integration layer, not an agent type</b>. Function calling and agent architectures (ReAct etc.) remain — MCP just provides the tool infrastructure. Valuable with many tools or complex landscapes.'))

g(43,43,'Resources','y',ul('Hugging Face agents course (datasets, smolagents), Anthropic MCP documentation.'))
