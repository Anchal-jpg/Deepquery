# import streamlit as st
# import sys
# import io
# import threading
# import queue
# import time
# from pipeline import run_research_pipeline

# # ── Page config ──────────────────────────────────────────────────────────────
# st.set_page_config(
#     page_title="Research Pipeline",
#     page_icon="🔬",
#     layout="wide",
#     initial_sidebar_state="collapsed",
# )

# # ── Custom CSS ────────────────────────────────────────────────────────────────
# st.markdown("""
# <style>
# @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=Inter:wght@300;400;500;600&display=swap');

# /* ── Root tokens ── */
# :root {
#     --bg:        #0d0f14;
#     --surface:   #13161e;
#     --border:    #1f2433;
#     --accent:    #4f8ef7;
#     --accent2:   #a78bfa;
#     --success:   #34d399;
#     --warn:      #fbbf24;
#     --text:      #e2e8f0;
#     --muted:     #64748b;
#     --mono:      'IBM Plex Mono', monospace;
#     --sans:      'Inter', sans-serif;
# }

# /* ── Global ── */
# html, body, [data-testid="stAppViewContainer"] {
#     background-color: var(--bg) !important;
#     color: var(--text);
#     font-family: var(--sans);
# }
# [data-testid="stHeader"] { background: transparent !important; }
# [data-testid="stSidebar"] { background: var(--surface) !important; }

# /* ── Hero ── */
# .hero {
#     padding: 3rem 0 2rem;
#     text-align: center;
# }
# .hero-label {
#     font-family: var(--mono);
#     font-size: 0.72rem;
#     letter-spacing: 0.2em;
#     color: var(--accent);
#     text-transform: uppercase;
#     margin-bottom: 0.75rem;
# }
# .hero-title {
#     font-size: 2.8rem;
#     font-weight: 300;
#     letter-spacing: -0.03em;
#     line-height: 1.15;
#     margin: 0;
# }
# .hero-title span {
#     font-weight: 600;
#     background: linear-gradient(135deg, var(--accent) 0%, var(--accent2) 100%);
#     -webkit-background-clip: text;
#     -webkit-text-fill-color: transparent;
# }
# .hero-sub {
#     color: var(--muted);
#     font-size: 0.95rem;
#     margin-top: 0.75rem;
#     font-weight: 300;
# }

# /* ── Input card ── */
# .input-card {
#     background: var(--surface);
#     border: 1px solid var(--border);
#     border-radius: 12px;
#     padding: 1.75rem 2rem;
#     margin: 1.5rem 0;
# }

# /* ── Streamlit input override ── */
# [data-testid="stTextInput"] input {
#     background: #0d0f14 !important;
#     border: 1px solid var(--border) !important;
#     border-radius: 8px !important;
#     color: var(--text) !important;
#     font-family: var(--sans) !important;
#     font-size: 1rem !important;
#     padding: 0.65rem 1rem !important;
# }
# [data-testid="stTextInput"] input:focus {
#     border-color: var(--accent) !important;
#     box-shadow: 0 0 0 3px rgba(79,142,247,0.12) !important;
# }

# /* ── Button ── */
# [data-testid="stButton"] > button {
#     background: var(--accent) !important;
#     color: #fff !important;
#     border: none !important;
#     border-radius: 8px !important;
#     font-family: var(--sans) !important;
#     font-weight: 600 !important;
#     font-size: 0.9rem !important;
#     padding: 0.6rem 1.8rem !important;
#     letter-spacing: 0.01em !important;
#     transition: opacity 0.15s !important;
#     cursor: pointer !important;
# }
# [data-testid="stButton"] > button:hover { opacity: 0.85 !important; }
# [data-testid="stButton"] > button:disabled { opacity: 0.4 !important; }

# /* ── Pipeline step cards ── */
# .step-grid {
#     display: grid;
#     grid-template-columns: repeat(4, 1fr);
#     gap: 0.75rem;
#     margin: 1.5rem 0;
# }
# .step-card {
#     background: var(--surface);
#     border: 1px solid var(--border);
#     border-radius: 10px;
#     padding: 1rem 1.2rem;
#     position: relative;
#     overflow: hidden;
# }
# .step-card.active  { border-color: var(--accent); }
# .step-card.done    { border-color: var(--success); }
# .step-card.pending { opacity: 0.45; }

# .step-num {
#     font-family: var(--mono);
#     font-size: 0.65rem;
#     color: var(--muted);
#     letter-spacing: 0.1em;
# }
# .step-name {
#     font-size: 0.82rem;
#     font-weight: 600;
#     margin-top: 0.25rem;
#     color: var(--text);
# }
# .step-status {
#     font-family: var(--mono);
#     font-size: 0.68rem;
#     margin-top: 0.4rem;
# }
# .step-status.active  { color: var(--accent); }
# .step-status.done    { color: var(--success); }
# .step-status.pending { color: var(--muted); }

# .step-bar {
#     position: absolute;
#     bottom: 0; left: 0;
#     height: 2px;
#     width: 100%;
#     background: var(--border);
# }
# .step-bar-fill {
#     height: 100%;
#     background: linear-gradient(90deg, var(--accent), var(--accent2));
#     transition: width 0.4s ease;
# }

# /* ── Result panels ── */
# .result-section {
#     background: var(--surface);
#     border: 1px solid var(--border);
#     border-radius: 12px;
#     margin-bottom: 1.25rem;
#     overflow: hidden;
# }
# .result-header {
#     display: flex;
#     align-items: center;
#     gap: 0.75rem;
#     padding: 1rem 1.4rem;
#     border-bottom: 1px solid var(--border);
#     background: rgba(255,255,255,0.02);
# }
# .result-icon {
#     font-size: 1.1rem;
# }
# .result-title {
#     font-weight: 600;
#     font-size: 0.9rem;
#     color: var(--text);
# }
# .result-badge {
#     margin-left: auto;
#     font-family: var(--mono);
#     font-size: 0.65rem;
#     background: rgba(79,142,247,0.12);
#     color: var(--accent);
#     border-radius: 4px;
#     padding: 0.15rem 0.5rem;
#     letter-spacing: 0.05em;
# }
# .result-body {
#     padding: 1.25rem 1.4rem;
#     font-size: 0.88rem;
#     line-height: 1.7;
#     color: #c8d3e8;
#     white-space: pre-wrap;
#     word-break: break-word;
#     max-height: 340px;
#     overflow-y: auto;
# }
# .result-body.report {
#     max-height: 520px;
#     font-size: 0.9rem;
# }

# /* ── Log console ── */
# .log-console {
#     background: #090b0f;
#     border: 1px solid var(--border);
#     border-radius: 10px;
#     padding: 1rem 1.25rem;
#     font-family: var(--mono);
#     font-size: 0.75rem;
#     color: #7dd3fc;
#     max-height: 200px;
#     overflow-y: auto;
#     line-height: 1.6;
#     white-space: pre-wrap;
# }
# .log-line-dim { color: var(--muted); }
# .log-line-ok  { color: var(--success); }
# .log-line-err { color: #f87171; }

# /* ── Empty state ── */
# .empty-state {
#     text-align: center;
#     padding: 3.5rem 2rem;
#     color: var(--muted);
# }
# .empty-state-icon { font-size: 2.5rem; margin-bottom: 0.75rem; }
# .empty-state-text { font-size: 0.9rem; line-height: 1.6; }

# /* ── Divider ── */
# hr { border-color: var(--border) !important; }

# /* ── Scrollbar ── */
# ::-webkit-scrollbar { width: 5px; height: 5px; }
# ::-webkit-scrollbar-track { background: transparent; }
# ::-webkit-scrollbar-thumb { background: var(--border); border-radius: 3px; }
# </style>
# """, unsafe_allow_html=True)


# # ── Session state init ─────────────────────────────────────────────────────
# for key in ("running", "results", "current_step", "logs"):
#     if key not in st.session_state:
#         st.session_state[key] = False if key == "running" else (None if key == "results" else (0 if key == "current_step" else []))


# # ── Helper: stdout capture ─────────────────────────────────────────────────
# class LogCapture(io.StringIO):
#     def __init__(self, log_list):
#         super().__init__()
#         self._list = log_list
#         self._old = None

#     def __enter__(self):
#         self._old = sys.stdout
#         sys.stdout = self
#         return self

#     def __exit__(self, *args):
#         sys.stdout = self._old

#     def write(self, s):
#         super().write(s)
#         if s.strip():
#             self._list.append(s.rstrip())

#     def flush(self): pass


# # ── Step metadata ──────────────────────────────────────────────────────────
# STEPS = [
#     {"icon": "🔍", "name": "Search Agent",  "desc": "Finding information"},
#     {"icon": "📄", "name": "Reader Agent",  "desc": "Scraping top sources"},
#     {"icon": "✍️",  "name": "Writer Chain", "desc": "Drafting report"},
#     {"icon": "🧐", "name": "Critic Chain",  "desc": "Reviewing report"},
# ]


# def render_step_cards(current_step):
#     cols = st.columns(4)
#     for i, (col, step) in enumerate(zip(cols, STEPS)):
#         with col:
#             if i < current_step:
#                 state_cls, status_txt, bar_w = "done", "✓ complete", "100%"
#             elif i == current_step:
#                 state_cls, status_txt, bar_w = "active", "● running…", "55%"
#             else:
#                 state_cls, status_txt, bar_w = "pending", "○ waiting", "0%"

#             st.markdown(f"""
#             <div class="step-card {state_cls}">
#                 <div class="step-num">STEP {i+1:02d}</div>
#                 <div class="step-name">{step['icon']} {step['name']}</div>
#                 <div class="step-status {state_cls}">{status_txt}</div>
#                 <div class="step-bar"><div class="step-bar-fill" style="width:{bar_w}"></div></div>
#             </div>
#             """, unsafe_allow_html=True)


# def render_result_panel(icon, title, badge, content, extra_cls=""):
#     st.markdown(f"""
#     <div class="result-section">
#         <div class="result-header">
#             <span class="result-icon">{icon}</span>
#             <span class="result-title">{title}</span>
#             <span class="result-badge">{badge}</span>
#         </div>
#         <div class="result-body {extra_cls}">{content}</div>
#     </div>
#     """, unsafe_allow_html=True)


# # ── Hero ───────────────────────────────────────────────────────────────────
# st.markdown("""
# <div class="hero">
#     <div class="hero-label">Multi-Agent System</div>
#     <h1 class="hero-title">AI <span>Research Pipeline</span></h1>
#     <p class="hero-sub">Search → Scrape → Write → Critique — fully automated</p>
# </div>
# """, unsafe_allow_html=True)

# # ── Input ──────────────────────────────────────────────────────────────────
# st.markdown('<div class="input-card">', unsafe_allow_html=True)
# col_in, col_btn = st.columns([5, 1])
# with col_in:
#     topic = st.text_input(
#         "Research topic",
#         placeholder="e.g. Quantum computing breakthroughs in 2025",
#         label_visibility="collapsed",
#         disabled=st.session_state.running,
#     )
# with col_btn:
#     st.markdown("<div style='margin-top:0.1rem'>", unsafe_allow_html=True)
#     run_btn = st.button(
#         "Run →" if not st.session_state.running else "Running…",
#         disabled=st.session_state.running or not topic.strip(),
#         use_container_width=True,
#     )
#     st.markdown("</div>", unsafe_allow_html=True)
# st.markdown("</div>", unsafe_allow_html=True)


# # ── Run pipeline ───────────────────────────────────────────────────────────
# if run_btn and topic.strip():
#     st.session_state.running = True
#     st.session_state.results = None
#     st.session_state.logs = []
#     st.session_state.current_step = 0
#     st.rerun()

# if st.session_state.running and st.session_state.results is None:
#     step_placeholder = st.empty()
#     log_placeholder  = st.empty()
#     status_ph        = st.empty()

#     # Step 0 header
#     with step_placeholder.container():
#         render_step_cards(0)

#     status_ph.markdown(
#         "<p style='color:#64748b;font-size:0.82rem;text-align:center;margin-top:0.5rem'>"
#         "⏳ Pipeline is running — this may take a minute…</p>",
#         unsafe_allow_html=True,
#     )

#     # Monkey-patch pipeline to intercept step transitions
#     import pipeline as _pl

#     original_run = _pl.run_research_pipeline

#     step_q = queue.Queue()

#     def patched_run(t):
#         # Wrap with step notifications
#         import agents as _ag
#         orig_search = _ag.build_search_agent
#         orig_reader = _ag.build_reader_agent

#         result_container = {}

#         try:
#             logs = st.session_state.logs

#             with LogCapture(logs):
#                 # ── Step 0: search
#                 step_q.put(0)
#                 search_agent = _ag.build_search_agent()
#                 search_result = search_agent.invoke({
#                     "messages": [("user", f"Find recent, reliable and detailed information about: {t}")]
#                 })
#                 state = {}
#                 state["search_results"] = search_result['messages'][-1].content

#                 # ── Step 1: reader
#                 step_q.put(1)
#                 reader_agent = _ag.build_reader_agent()
#                 reader_result = reader_agent.invoke({
#                     "messages": [("user",
#                         f"Based on the following search results about '{t}', "
#                         f"pick the most relevant URL and scrape it for deeper content.\n\n"
#                         f"Search Results:\n{state['search_results'][:800]}"
#                     )]
#                 })
#                 state['scraped_content'] = reader_result['messages'][-1].content

#                 # ── Step 2: writer
#                 step_q.put(2)
#                 from agents import writer_chain
#                 research_combined = (
#                     f"SEARCH RESULTS:\n{state['search_results']}\n\n"
#                     f"DETAILED SCRAPED CONTENT:\n{state['scraped_content']}"
#                 )
#                 state["report"] = writer_chain.invoke({"topic": t, "research": research_combined})

#                 # ── Step 3: critic
#                 step_q.put(3)
#                 from agents import critic_chain
#                 state["feedback"] = critic_chain.invoke({"report": state['report']})

#                 step_q.put(4)  # done signal
#                 result_container["state"] = state

#         except Exception as e:
#             result_container["error"] = str(e)
#             step_q.put(-1)

#         return result_container

#     # Run in thread so we can update UI
#     result_holder = {}
#     exc_holder    = {}

#     def worker():
#         try:
#             out = patched_run(topic)
#             result_holder.update(out)
#         except Exception as e:
#             exc_holder["err"] = str(e)

#     t = threading.Thread(target=worker, daemon=True)
#     t.start()

#     current = 0
#     while t.is_alive() or not step_q.empty():
#         try:
#             sig = step_q.get_nowait()
#             if sig == 4 or sig == -1:
#                 break
#             current = sig
#             st.session_state.current_step = current
#         except queue.Empty:
#             pass

#         with step_placeholder.container():
#             render_step_cards(current)

#         log_lines = st.session_state.logs[-12:]
#         log_html  = "\n".join(
#             f'<span class="log-line-ok">{l}</span>' if any(k in l for k in ["✓","complete","done","result","Report","feedback"])
#             else f'<span class="log-line-dim">{l}</span>'
#             for l in log_lines
#         )
#         with log_placeholder.container():
#             st.markdown(
#                 f'<div class="log-console">{log_html or "<span class=log-line-dim>Initialising agents…</span>"}</div>',
#                 unsafe_allow_html=True,
#             )

#         time.sleep(0.4)

#     t.join()

#     # Final step cards (all done)
#     with step_placeholder.container():
#         render_step_cards(4)

#     status_ph.empty()
#     log_placeholder.empty()

#     if "error" in result_holder:
#         st.error(f"Pipeline error: {result_holder['error']}")
#         st.session_state.running = False
#         st.rerun()
#     elif exc_holder:
#         st.error(f"Unexpected error: {exc_holder['err']}")
#         st.session_state.running = False
#         st.rerun()
#     else:
#         st.session_state.results = result_holder.get("state", {})
#         st.session_state.running = False
#         st.rerun()


# # ── Display results ────────────────────────────────────────────────────────
# if not st.session_state.running and st.session_state.results:
#     res = st.session_state.results

#     # Completed step cards
#     render_step_cards(4)

#     st.markdown("<hr style='margin: 1.5rem 0'>", unsafe_allow_html=True)
#     st.markdown(
#         "<p style='font-family:IBM Plex Mono,monospace;font-size:0.7rem;"
#         "letter-spacing:0.15em;color:#64748b;text-transform:uppercase;"
#         "margin-bottom:1rem'>Pipeline Output</p>",
#         unsafe_allow_html=True,
#     )

#     tab1, tab2, tab3, tab4 = st.tabs(["📋 Full Report", "🔍 Search Results", "📄 Scraped Content", "🧐 Critic Review"])

#     with tab1:
#         if "report" in res:
#             render_result_panel("✍️", "Generated Report", "WRITER", res["report"], "report")
#         else:
#             st.info("Report not available.")

#     with tab2:
#         if "search_results" in res:
#             render_result_panel("🔍", "Search Agent Output", "SEARCH", res["search_results"])
#         else:
#             st.info("Search results not available.")

#     with tab3:
#         if "scraped_content" in res:
#             render_result_panel("📄", "Scraped Web Content", "READER", res["scraped_content"])
#         else:
#             st.info("Scraped content not available.")

#     with tab4:
#         if "feedback" in res:
#             render_result_panel("🧐", "Critic Feedback", "CRITIC", res["feedback"])
#         else:
#             st.info("Critic feedback not available.")

#     st.markdown("<br>", unsafe_allow_html=True)
#     col_dl1, col_dl2, col_reset = st.columns([2, 2, 1])
#     with col_dl1:
#         if "report" in res:
#             st.download_button(
#                 "⬇ Download Report (.txt)",
#                 data=res["report"],
#                 file_name=f"report_{topic[:30].replace(' ','_')}.txt",
#                 mime="text/plain",
#                 use_container_width=True,
#             )
#     with col_dl2:
#         if "feedback" in res:
#             st.download_button(
#                 "⬇ Download Critic Review (.txt)",
#                 data=res["feedback"],
#                 file_name=f"critic_{topic[:30].replace(' ','_')}.txt",
#                 mime="text/plain",
#                 use_container_width=True,
#             )
#     with col_reset:
#         if st.button("🔄 New Research", use_container_width=True):
#             st.session_state.results = None
#             st.session_state.current_step = 0
#             st.session_state.logs = []
#             st.rerun()

# elif not st.session_state.running and st.session_state.results is None:
#     st.markdown("""
#     <div class="empty-state">
#         <div class="empty-state-icon">🔬</div>
#         <div class="empty-state-text">
#             Enter a topic above and hit <strong>Run →</strong><br>
#             The pipeline will search, scrape, write, and review — automatically.
#         </div>
#     </div>
#     """, unsafe_allow_html=True)



import streamlit as st
import time
from agents import build_reader_agent, build_search_agent, writer_chain, critic_chain

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ResearchMind · AI Research Agent",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@300;400;500&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap');

/* ── Reset & base ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    color: #e8e4dc;
}

.stApp {
    background: #0a0a0f;
    background-image:
        radial-gradient(ellipse 80% 50% at 20% -10%, rgba(255,140,50,0.12) 0%, transparent 60%),
        radial-gradient(ellipse 60% 40% at 80% 110%, rgba(255,80,30,0.08) 0%, transparent 55%);
}

/* ── Hide default streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2rem 3rem 4rem; max-width: 1200px; }

/* ── Hero header ── */
.hero {
    text-align: center;
    padding: 3.5rem 0 2.5rem;
    position: relative;
}
.hero-eyebrow {
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    font-weight: 500;
    letter-spacing: 0.25em;
    text-transform: uppercase;
    color: #ff8c32;
    margin-bottom: 1rem;
    opacity: 0.9;
}
.hero h1 {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2.8rem, 6vw, 5rem);
    font-weight: 800;
    line-height: 1.0;
    letter-spacing: -0.03em;
    color: #f0ebe0;
    margin: 0 0 1rem;
}
.hero h1 span {
    color: #ff8c32;
}
.hero-sub {
    font-size: 1.05rem;
    font-weight: 300;
    color: #a09890;
    max-width: 520px;
    margin: 0 auto;
    line-height: 1.65;
}

/* ── Divider ── */
.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(255,140,50,0.3), transparent);
    margin: 2rem 0;
}

/* ── Input card ── */
.input-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,140,50,0.15);
    border-radius: 16px;
    padding: 2rem 2.5rem;
    margin-bottom: 2rem;
    backdrop-filter: blur(8px);
}

/* ── Streamlit input overrides ── */
.stTextInput > div > div > input {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(255,140,50,0.25) !important;
    border-radius: 10px !important;
    color: #f0ebe0 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 1rem !important;
    padding: 0.75rem 1rem !important;
    transition: border-color 0.2s, box-shadow 0.2s !important;
}
.stTextInput > div > div > input:focus {
    border-color: #ff8c32 !important;
    box-shadow: 0 0 0 3px rgba(255,140,50,0.12) !important;
}
.stTextInput > label {
    font-family: 'DM Mono', monospace !important;
    font-size: 0.72rem !important;
    letter-spacing: 0.15em !important;
    text-transform: uppercase !important;
    color: #ff8c32 !important;
    font-weight: 500 !important;
}

/* ── Button ── */
.stButton > button {
    background: linear-gradient(135deg, #ff8c32 0%, #ff5a1a 100%) !important;
    color: #0a0a0f !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
    letter-spacing: 0.04em !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.7rem 2.2rem !important;
    cursor: pointer !important;
    transition: transform 0.15s, box-shadow 0.15s, opacity 0.15s !important;
    box-shadow: 0 4px 20px rgba(255,140,50,0.3) !important;
    width: 100%;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 28px rgba(255,140,50,0.4) !important;
    opacity: 0.95 !important;
}
.stButton > button:active {
    transform: translateY(0) !important;
}

/* ── Pipeline step cards ── */
.step-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 14px;
    padding: 1.5rem 1.8rem;
    margin-bottom: 1.2rem;
    position: relative;
    overflow: hidden;
    transition: border-color 0.3s;
}
.step-card.active {
    border-color: rgba(255,140,50,0.4);
    background: rgba(255,140,50,0.04);
}
.step-card.done {
    border-color: rgba(80,200,120,0.3);
    background: rgba(80,200,120,0.03);
}
.step-card::before {
    content: '';
    position: absolute;
    left: 0; top: 0; bottom: 0;
    width: 3px;
    border-radius: 14px 0 0 14px;
    background: rgba(255,255,255,0.05);
    transition: background 0.3s;
}
.step-card.active::before { background: #ff8c32; }
.step-card.done::before   { background: #50c878; }

.step-header {
    display: flex;
    align-items: center;
    gap: 0.8rem;
    margin-bottom: 0.3rem;
}
.step-num {
    font-family: 'DM Mono', monospace;
    font-size: 0.68rem;
    font-weight: 500;
    letter-spacing: 0.15em;
    color: #ff8c32;
    opacity: 0.7;
}
.step-title {
    font-family: 'Syne', sans-serif;
    font-size: 0.95rem;
    font-weight: 700;
    color: #f0ebe0;
}
.step-status {
    margin-left: auto;
    font-family: 'DM Mono', monospace;
    font-size: 0.68rem;
    letter-spacing: 0.1em;
}
.status-waiting  { color: #555; }
.status-running  { color: #ff8c32; }
.status-done     { color: #50c878; }

/* ── Result panels ── */
.result-panel {
    background: rgba(255,255,255,0.025);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 14px;
    padding: 1.8rem 2rem;
    margin-top: 1rem;
    margin-bottom: 1.5rem;
}
.result-panel-title {
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    font-weight: 500;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: #ff8c32;
    margin-bottom: 1rem;
    padding-bottom: 0.7rem;
    border-bottom: 1px solid rgba(255,140,50,0.15);
}
.result-content {
    font-size: 0.92rem;
    line-height: 1.8;
    color: #cdc8bf;
    white-space: pre-wrap;
    font-family: 'DM Sans', sans-serif;
}

/* ── Report & feedback panels ── */
.report-panel {
    background: rgba(255,255,255,0.025);
    border: 1px solid rgba(255,140,50,0.2);
    border-radius: 16px;
    padding: 2rem 2.5rem;
    margin-top: 1rem;
}
.feedback-panel {
    background: rgba(255,255,255,0.025);
    border: 1px solid rgba(80,200,120,0.2);
    border-radius: 16px;
    padding: 2rem 2.5rem;
    margin-top: 1rem;
}
.panel-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    margin-bottom: 1.2rem;
    padding-bottom: 0.7rem;
}
.panel-label.orange {
    color: #ff8c32;
    border-bottom: 1px solid rgba(255,140,50,0.15);
}
.panel-label.green {
    color: #50c878;
    border-bottom: 1px solid rgba(80,200,120,0.15);
}

/* ── Progress text ── */
.stSpinner > div { color: #ff8c32 !important; }

/* ── Expander ── */
details summary {
    font-family: 'DM Mono', monospace !important;
    font-size: 0.75rem !important;
    color: #a09890 !important;
    letter-spacing: 0.1em !important;
    cursor: pointer;
}

/* ── Section heading ── */
.section-heading {
    font-family: 'Syne', sans-serif;
    font-size: 1.3rem;
    font-weight: 700;
    color: #f0ebe0;
    margin: 2rem 0 1rem;
}

/* ── Toast-style notice ── */
.notice {
    font-family: 'DM Mono', monospace;
    font-size: 0.72rem;
    color: #605850;
    text-align: center;
    margin-top: 3rem;
    letter-spacing: 0.08em;
}
</style>
""", unsafe_allow_html=True)


# ── Helper: render a step card ────────────────────────────────────────────────
def step_card(num: str, title: str, state: str, desc: str = ""):
    status_map = {
        "waiting": ("WAITING", "status-waiting"),
        "running": ("● RUNNING", "status-running"),
        "done":    ("✓ DONE",   "status-done"),
    }
    label, cls = status_map.get(state, ("", ""))
    card_cls = {"running": "active", "done": "done"}.get(state, "")
    st.markdown(f"""
    <div class="step-card {card_cls}">
        <div class="step-header">
            <span class="step-num">{num}</span>
            <span class="step-title">{title}</span>
            <span class="step-status {cls}">{label}</span>
        </div>
        {"<div style='font-size:0.82rem;color:#706860;margin-top:0.3rem;'>"+desc+"</div>" if desc else ""}
    </div>
    """, unsafe_allow_html=True)


# ── Session state init ────────────────────────────────────────────────────────
for key in ("results", "running", "done"):
    if key not in st.session_state:
        st.session_state[key] = {} if key == "results" else False


# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-eyebrow">Multi-Agent AI System</div>
    <h1>Research<span>Mind</span></h1>
    <p class="hero-sub">
        Four specialized AI agents collaborate — searching, scraping, writing,
        and critiquing — to deliver a polished research report on any topic.
    </p>
</div>
<div class="divider"></div>
""", unsafe_allow_html=True)


# ── Layout: input left, pipeline right ───────────────────────────────────────
col_input, col_spacer, col_pipeline = st.columns([5, 0.5, 4])

with col_input:
    st.markdown('<div class="input-card">', unsafe_allow_html=True)
    topic = st.text_input(
        "Research Topic",
        placeholder="e.g. Quantum computing breakthroughs in 2025",
        key="topic_input",
        label_visibility="visible",
    )
    run_btn = st.button("⚡  Run Research Pipeline", use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Example chips
    st.markdown("""
    <div style="display:flex;gap:0.5rem;flex-wrap:wrap;margin-bottom:1.5rem;">
        <span style="font-family:'DM Mono',monospace;font-size:0.68rem;color:#605850;letter-spacing:0.1em;">TRY →</span>
    """, unsafe_allow_html=True)
    examples = ["LLM agents 2025", "CRISPR gene editing", "Fusion energy progress"]
    for ex in examples:
        st.markdown(f"""
        <span style="
            background:rgba(255,255,255,0.04);
            border:1px solid rgba(255,255,255,0.08);
            border-radius:6px;
            padding:0.25rem 0.7rem;
            font-size:0.75rem;
            color:#a09890;
            font-family:'DM Sans',sans-serif;
            cursor:default;
        ">{ex}</span>
        """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

with col_pipeline:
    st.markdown('<div class="section-heading">Pipeline</div>', unsafe_allow_html=True)

    r = st.session_state.results
    done = st.session_state.done

    def s(step):
        if not r:
            return "waiting"
        steps = ["search", "reader", "writer", "critic"]
        idx = steps.index(step)
        completed = list(r.keys())
        # figure out which steps are done
        if step in r:
            return "done"
        # which step is running now (first not in r)
        if st.session_state.running:
            for i, k in enumerate(steps):
                if k not in r:
                    return "running" if k == step else "waiting"
        return "waiting"

    step_card("01", "Search Agent",  s("search"), "Gathers recent web information")
    step_card("02", "Reader Agent",  s("reader"), "Scrapes & extracts deep content")
    step_card("03", "Writer Chain",  s("writer"), "Drafts the full research report")
    step_card("04", "Critic Chain",  s("critic"), "Reviews & scores the report")


# ── Run pipeline ──────────────────────────────────────────────────────────────
if run_btn:
    if not topic.strip():
        st.warning("Please enter a research topic first.")
    else:
        st.session_state.results = {}
        st.session_state.running = True
        st.session_state.done = False
        st.rerun()

if st.session_state.running and not st.session_state.done:
    results = {}
    topic_val = st.session_state.topic_input

    # ── Step 1: Search ──
    with st.spinner("🔍  Search Agent is working…"):
        search_agent = build_search_agent()
        sr = search_agent.invoke({
            "messages": [("user", f"Find recent, reliable and detailed information about: {topic_val}")]
        })
        results["search"] = sr["messages"][-1].content
        st.session_state.results = dict(results)
    st.rerun() if False else None   # keep inline for now

    # ── Step 2: Reader ──
    with st.spinner("📄  Reader Agent is scraping top resources…"):
        reader_agent = build_reader_agent()
        rr = reader_agent.invoke({
            "messages": [("user",
                f"Based on the following search results about '{topic_val}', "
                f"pick the most relevant URL and scrape it for deeper content.\n\n"
                f"Search Results:\n{results['search'][:800]}"
            )]
        })
        results["reader"] = rr["messages"][-1].content
        st.session_state.results = dict(results)

    # ── Step 3: Writer ──
    with st.spinner("✍️  Writer is drafting the report…"):
        research_combined = (
            f"SEARCH RESULTS:\n{results['search']}\n\n"
            f"DETAILED SCRAPED CONTENT:\n{results['reader']}"
        )
        results["writer"] = writer_chain.invoke({
            "topic": topic_val,
            "research": research_combined
        })
        st.session_state.results = dict(results)

    # ── Step 4: Critic ──
    with st.spinner("🧐  Critic is reviewing the report…"):
        results["critic"] = critic_chain.invoke({
            "report": results["writer"]
        })
        st.session_state.results = dict(results)

    st.session_state.running = False
    st.session_state.done = True
    st.rerun()


# ── Results display ───────────────────────────────────────────────────────────
r = st.session_state.results

if r:
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-heading">Results</div>', unsafe_allow_html=True)

    # Raw outputs in expanders
    if "search" in r:
        with st.expander("🔍 Search Results (raw)", expanded=False):
            st.markdown(f'<div class="result-panel"><div class="result-panel-title">Search Agent Output</div>'
                        f'<div class="result-content">{r["search"]}</div></div>', unsafe_allow_html=True)

    if "reader" in r:
        with st.expander("📄 Scraped Content (raw)", expanded=False):
            st.markdown(f'<div class="result-panel"><div class="result-panel-title">Reader Agent Output</div>'
                        f'<div class="result-content">{r["reader"]}</div></div>', unsafe_allow_html=True)

    # Final report
    if "writer" in r:
        st.markdown("""
        <div class="report-panel">
            <div class="panel-label orange">📝 Final Research Report</div>
        """, unsafe_allow_html=True)
        st.markdown(r["writer"])   # render markdown natively
        st.markdown("</div>", unsafe_allow_html=True)

        # Download
        st.download_button(
            label="⬇  Download Report (.md)",
            data=r["writer"],
            file_name=f"research_report_{int(time.time())}.md",
            mime="text/markdown",
        )

    # Critic feedback
    if "critic" in r:
        st.markdown("""
        <div class="feedback-panel">
            <div class="panel-label green">🧐 Critic Feedback</div>
        """, unsafe_allow_html=True)
        st.markdown(r["critic"])
        st.markdown("</div>", unsafe_allow_html=True)


# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="notice">
    ResearchMind · Powered by LangChain multi-agent pipeline · Built with Streamlit
</div>
""", unsafe_allow_html=True)
