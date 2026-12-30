import { useEffect, useMemo, useState } from 'react';
import { api, getToken } from './api';
import type {
  ATS, Analytics, Careers, History, InterviewEvaluation, InterviewQuestion,
  Job, JobDetail, Readiness, Resume, ResumeSections, ResumeSkills, StructuredResume, SkillGap,
} from './types/api';
import './styles.css';

type View = 'dashboard' | 'resumes' | 'jobs' | 'analysis' | 'interview' | 'readiness' | 'analytics' | 'settings';
const nav: [View, string, string][] = [
  ['dashboard', 'Overview', '⌂'], ['resumes', 'Resumes', '▣'], ['jobs', 'Job targets', '◆'],
  ['analysis', 'ATS & gaps', '◎'], ['interview', 'Interview', '◈'], ['readiness', 'Readiness', '◒'],
  ['analytics', 'Analytics', '▥'], ['settings', 'Settings', '⚙'],
];
const viewMeta: Record<View, { eyebrow: string; title: string; description: string }> = {
  dashboard: { eyebrow: 'PLACEMENT COMMAND CENTER', title: 'Overview', description: 'Your career signals, target roles and next best actions.' },
  resumes: { eyebrow: 'RESUME INTELLIGENCE', title: 'Resumes', description: 'Manage versions, inspect extracted evidence and understand your skill profile.' },
  jobs: { eyebrow: 'TARGET ROLE LIBRARY', title: 'Job targets', description: 'Save roles once and reuse them for matching, gap analysis and readiness.' },
  analysis: { eyebrow: 'EVIDENCE-BASED MATCHING', title: 'ATS & skill gaps', description: 'Compare your resume against a target role and prioritize what to improve.' },
  interview: { eyebrow: 'INTERVIEW STUDIO', title: 'Interview', description: 'Generate focused questions and evaluate practice answers.' },
  readiness: { eyebrow: 'PLACEMENT READINESS', title: 'Readiness', description: 'Combine resume, skills, interview and target-match signals into one score.' },
  analytics: { eyebrow: 'PROGRESS INTELLIGENCE', title: 'Analytics', description: 'Track skill confidence and resume progress across versions.' },
  settings: { eyebrow: 'WORKSPACE CONTROL', title: 'Settings', description: 'Manage your account, professional profile and appearance.' },
};
function scoreClass(v: number) { return v >= 80 ? 'good' : v >= 60 ? 'warn' : 'bad'; }
function pct(v: number) { return `${Math.round(v)}%`; }
function App() {
  const [authed, setAuthed] = useState(Boolean(getToken()));
  const [theme, setTheme] = useState<'dark' | 'light'>(() => (localStorage.getItem('placementgenie-theme') as 'dark' | 'light') || 'dark');
  const [view, setView] = useState<View>('dashboard');
  const [user, setUser] = useState<{ full_name: string | null; email: string } | null>(null);
  const [resumes, setResumes] = useState<Resume[]>([]);
  const [jobs, setJobs] = useState<Job[]>([]);
  const [selectedResume, setSelectedResume] = useState<number | null>(null);
  const [selectedJob, setSelectedJob] = useState<number | null>(null);
  const [analytics, setAnalytics] = useState<Analytics | null>(null);
  const [skills, setSkills] = useState<ResumeSkills | null>(null);
  const [structured, setStructured] = useState<StructuredResume | null>(null);
  const [sections, setSections] = useState<ResumeSections | null>(null);
  const [ats, setAts] = useState<ATS | null>(null);
  const [gaps, setGaps] = useState<SkillGap | null>(null);
  const [careers, setCareers] = useState<Careers | null>(null);
  const [history, setHistory] = useState<History | null>(null);
  const [jobDetail, setJobDetail] = useState<JobDetail | null>(null);
  const [error, setError] = useState('');
  const [message, setMessage] = useState('');
  const [busy, setBusy] = useState(false);
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const meta = viewMeta[view];
  useEffect(() => {
    document.documentElement.dataset.theme = theme;
    localStorage.setItem('placementgenie-theme', theme);
  }, [theme]);

  const flash = (text: string, isError = false) => { if (isError) setError(text); else setMessage(text); window.setTimeout(() => { setError(''); setMessage(''); }, 4200); };
  const refresh = async () => {
    if (!getToken()) return;
    try {
      const [r, j, u] = await Promise.all([api.resumes(), api.jobs(), api.me()]);
      setResumes(r); setJobs(j); setUser(u);
      setSelectedResume(x => x && r.some(a => a.id === x) ? x : r[0]?.id ?? null);
      setSelectedJob(x => x && j.some(a => a.id === x) ? x : j[0]?.id ?? null);
    } catch (e) { flash((e as Error).message, true); }
  };
  useEffect(() => { if (authed) refresh(); }, [authed]);
  useEffect(() => {
    if (!selectedResume || !authed) return;
    setSections(null);
    Promise.all([api.analytics(selectedResume), api.resumeSkills(selectedResume), api.resumeStructured(selectedResume), api.resumeSections(selectedResume), api.careers(selectedResume), api.history(selectedResume)])
      .then(([a, s, st, sec, c, h]) => { setAnalytics(a); setSkills(s); setStructured(st); setSections(sec); setCareers(c); setHistory(h); })
      .catch(e => flash((e as Error).message, true));
  }, [selectedResume, authed]);
  useEffect(() => {
    if (!selectedJob) { setJobDetail(null); return; }
    api.job(selectedJob).then(setJobDetail).catch(e => flash((e as Error).message, true));
  }, [selectedJob]);
  const logout = () => { api.logout(); setAuthed(false); setUser(null); setView('dashboard'); setSidebarOpen(false); };
  const upload = async (file: File) => {
    setBusy(true); setError('');
    try { const r = await api.uploadResume(file); await refresh(); setSelectedResume(r.id); setView('resumes'); flash('Resume uploaded and analyzed successfully.'); }
    catch (e) { flash((e as Error).message, true); } finally { setBusy(false); }
  };
  const runAnalysis = async () => {
    if (!selectedResume || !selectedJob) return;
    setBusy(true); setError('');
    try { const [a, g, j] = await Promise.all([api.ats(selectedResume, selectedJob), api.gaps(selectedResume, selectedJob), api.job(selectedJob)]); setAts(a); setGaps(g); setJobDetail(j); setView('analysis'); flash('ATS match and skill-gap analysis completed.'); }
    catch (e) { flash((e as Error).message, true); } finally { setBusy(false); }
  };
  const go = (next: View) => { setView(next); setSidebarOpen(false); };
  if (!authed) return <Auth onSuccess={() => setAuthed(true)} />;
  return <div className="app-shell">
    <aside className={sidebarOpen ? 'sidebar open' : 'sidebar'}>
      <div className="brand"><div className="brand-mark">PG</div><div><strong>PlacementGenie</strong><span>Career intelligence</span></div></div>
      <div className="workspace-label">WORKSPACE</div>
      <nav>{nav.map(([id, label, icon]) => <button key={id} className={view === id ? 'nav-item active' : 'nav-item'} onClick={() => go(id)}><span className="nav-icon">{icon}</span><span>{label}</span>{id === 'analysis' && ats && <i className="nav-dot" />}</button>)}</nav>
      <div className="sidebar-bottom">
        <div className="profile-mini"><div className="avatar">{(user?.full_name || user?.email || 'U')[0].toUpperCase()}</div><div><strong>{user?.full_name || 'Student'}</strong><span>{user?.email}</span></div></div>
        <button className="signout" onClick={logout}>↪ <span>Sign out</span></button>
      </div>
    </aside>
    {sidebarOpen && <button className="sidebar-backdrop" onClick={() => setSidebarOpen(false)} aria-label="Close navigation" />}
    <main className="main">
      <header className="topbar">
        <div className="topbar-left"><button className="mobile-menu" onClick={() => setSidebarOpen(true)}>☰</button><div><span className="eyebrow">{meta.eyebrow}</span><h1>{meta.title}</h1><p>{meta.description}</p></div></div>
        <div className="topbar-actions">
          <div className="resume-select"><span>ACTIVE RESUME</span><select value={selectedResume ?? ''} onChange={e => setSelectedResume(Number(e.target.value) || null)}><option value="">Select resume</option>{resumes.map(r => <option key={r.id} value={r.id}>{r.title}</option>)}</select></div>
          <label className="upload-control"><input type="file" accept=".pdf,.docx,application/pdf,application/vnd.openxmlformats-officedocument.wordprocessingml.document" disabled={busy} onChange={e => { const f = e.target.files?.[0]; if (f) upload(f); e.currentTarget.value = ''; }} /><span>＋</span> Upload resume</label>
        </div>
      </header>
      {(error || message) && <div className={error ? 'toast error' : 'toast'}><span>{error ? '!' : '✓'}</span><div>{error || message}</div><button onClick={() => { setError(''); setMessage(''); }}>×</button></div>}
      <div className="page">
        {view === 'dashboard' && <Dashboard analytics={analytics} resumes={resumes} jobs={jobs} careers={careers} selectedResume={selectedResume} selectedJob={selectedJob} onView={go} onAnalyze={runAnalysis} />}
        {view === 'resumes' && <Resumes resumes={resumes} skills={skills} structured={structured} sections={sections} selected={selectedResume} setSelected={setSelectedResume} onUpload={upload} busy={busy} />}
        {view === 'jobs' && <Jobs jobs={jobs} detail={jobDetail} selected={selectedJob} setSelected={setSelectedJob} onRefresh={refresh} onDelete={async id => { try { await api.deleteJob(id); await refresh(); flash('Job target removed.'); } catch (e) { flash((e as Error).message, true); } }} />}
        {view === 'analysis' && <Analysis ats={ats} gaps={gaps} job={jobDetail} jobs={jobs} selectedJob={selectedJob} setSelectedJob={setSelectedJob} selectedResume={selectedResume} run={runAnalysis} busy={busy} onView={go} />}
        {view === 'interview' && <Interview careers={careers} account={user?.email || 'guest'} />}
        {view === 'readiness' && <Readiness analytics={analytics} ats={ats} onAnalyze={runAnalysis} />}
        {view === 'analytics' && <AnalyticsPage analytics={analytics} history={history} />}
        {view === 'settings' && <Settings user={user} onLogout={logout} onUserUpdate={setUser} theme={theme} onThemeChange={setTheme} />}
      </div>
    </main>
  </div>;
}

function Auth({ onSuccess }: { onSuccess: () => void }) {
  const [mode, setMode] = useState<'login' | 'register'>('login'); const [email, setEmail] = useState(''); const [password, setPassword] = useState(''); const [name, setName] = useState(''); const [error, setError] = useState(''); const [busy, setBusy] = useState(false);
  const submit = async () => { setBusy(true); setError(''); try { if (mode === 'login') await api.login({ email, password }); else { await api.register({ email, password, full_name: name }); await api.login({ email, password }); } onSuccess(); } catch (e) { setError((e as Error).message); } finally { setBusy(false); } };
  return <div className="auth-shell"><div className="auth-visual"><div className="auth-brand"><div className="brand-mark">PG</div><strong>PlacementGenie</strong></div><div className="auth-visual-copy"><span className="eyebrow">AI CAREER & PLACEMENT ASSISTANT</span><h1>Turn your resume into a <em>placement strategy.</em></h1><p>Analyze your evidence, understand skill gaps, match target roles and prepare with measurable signals.</p><div className="auth-points"><span>✓ Evidence-based ATS matching</span><span>✓ Structured skill intelligence</span><span>✓ Interview practice & readiness</span></div></div></div><div className="auth-card"><div className="mobile-auth-brand"><div className="brand-mark">PG</div><strong>PlacementGenie</strong></div><div className="auth-kicker">{mode === 'login' ? 'WELCOME BACK' : 'GET STARTED'}</div><h2>{mode === 'login' ? 'Sign in to your workspace' : 'Create your placement workspace'}</h2><p className="auth-muted">{mode === 'login' ? 'Continue where you left off.' : 'Build a focused career profile in minutes.'}</p>{error && <div className="form-error">{error}</div>}{mode === 'register' && <Field label="Full name" value={name} onChange={setName} placeholder="Your name" /> }<Field label="Email address" type="email" value={email} onChange={setEmail} placeholder="you@example.com" /><Field label="Password" type="password" value={password} onChange={setPassword} placeholder="••••••••" /><button className="primary wide" disabled={busy || !email || !password || (mode === 'register' && !name)} onClick={submit}>{busy ? 'Please wait…' : mode === 'login' ? 'Sign in →' : 'Create account →'}</button><button className="auth-switch" onClick={() => { setMode(mode === 'login' ? 'register' : 'login'); setError(''); }}>{mode === 'login' ? "Don't have an account? Create one" : 'Already have an account? Sign in'}</button></div></div>;
}
function Field({ label, value, onChange, placeholder, type = 'text' }: { label: string; value: string; onChange: (v: string) => void; placeholder: string; type?: string }) { return <label className="field"><span>{label}</span><input type={type} value={value} onChange={e => onChange(e.target.value)} placeholder={placeholder} /></label>; }
function Section({ title, meta, children, className = '' }: { title: string; meta?: string; children: React.ReactNode; className?: string }) { return <section className={`card ${className}`}><div className="card-head"><div><h3>{title}</h3>{meta && <span>{meta}</span>}</div></div>{children}</section>; }
function Empty({ title, text, action, onClick }: { title?: string; text: string; action?: string; onClick?: () => void }) { return <div className="empty-state"><div className="empty-icon">＋</div><strong>{title || 'Nothing here yet'}</strong><p>{text}</p>{action && onClick && <button className="secondary" onClick={onClick}>{action}</button>}</div>; }
function ScoreRing({ value, label = 'Score' }: { value: number; label?: string }) { return <div className="score-ring"><div className="ring" style={{ '--score': `${Math.max(0, Math.min(100, value)) * 3.6}deg` } as React.CSSProperties}><strong className={scoreClass(value)}>{Math.round(value)}</strong></div><span>{label}</span></div>; }
function Dashboard({ analytics, resumes, jobs, careers, selectedResume, selectedJob, onView, onAnalyze }: { analytics: Analytics | null; resumes: Resume[]; jobs: Job[]; careers: Careers | null; selectedResume: number | null; selectedJob: number | null; onView: (v: View) => void; onAnalyze: () => void }) {
  const avg = analytics?.resume.average_confidence ?? 0; const readiness = analytics?.readiness_score ?? null; const ats = analytics?.ats_score ?? null;
  return <div className="dashboard">
    <section className="welcome-banner"><div><span className="eyebrow">YOUR PLACEMENT SIGNAL</span><h2>{analytics?.summary || 'Start with one strong resume.'}</h2><p>{resumes.length ? 'Your workspace is ready. Use the signals below to decide what deserves attention next.' : 'Upload your resume to unlock skills, career directions, target matching and readiness insights.'}</p><div className="banner-actions"><button className="primary" onClick={() => onView(resumes.length ? 'analysis' : 'resumes')}>{resumes.length ? 'Open analysis →' : 'Upload your resume →'}</button>{jobs.length > 0 && resumes.length > 0 && <button className="secondary" onClick={onAnalyze}>Run target match</button>}</div></div><div className="signal-card"><span>Resume confidence</span><strong className={scoreClass(avg)}>{resumes.length ? pct(avg) : '—'}</strong><small>{resumes.length ? 'Current evidence signal' : 'Awaiting resume'}</small></div></section>
    <div className="stat-grid"><Stat label="Resumes" value={resumes.length} sub={resumes.length ? `${resumes.reduce((n, r) => n + r.versions.length, 0)} total versions` : 'Upload to begin'} /><Stat label="Target jobs" value={jobs.length} sub={jobs.length ? 'Saved role descriptions' : 'Add a target role'} /><Stat label="Detected skills" value={analytics?.resume.total_skills ?? '—'} sub={analytics ? `${analytics.resume.high_confidence_skills} high confidence` : 'From current resume'} /><Stat label="ATS score" value={ats != null ? pct(ats) : '—'} sub={ats != null ? 'Latest target match' : 'Run a target match'} /></div>
    <div className="dashboard-grid"><Section title="Skill confidence" meta="Current resume"><div className="skill-bars">{analytics?.resume.skills.slice(0, 8).map(s => <Bar key={s.skill_name} label={s.skill_name} value={s.confidence} />) || <Empty text="Upload a resume to populate your skill signals." action="Manage resumes" onClick={() => onView('resumes')} />}</div></Section><Section title="Career directions" meta="Recommended"><div className="career-list">{careers?.recommendations.slice(0, 5).map(c => <div className="career-item" key={c.career.normalized_name}><div><strong>{c.career.name}</strong><span>{c.career.category}</span></div><b className={scoreClass(c.score)}>{pct(c.score)}</b></div>) || <Empty text="Career recommendations appear after resume analysis." />}</div></Section></div>
    <Section title="Placement workflow" meta="Suggested next steps"><div className="workflow-grid"><Workflow n="01" icon="◆" title="Add a target role" text="Save a job description you actually want to pursue." done={jobs.length > 0} onClick={() => onView('jobs')} /><Workflow n="02" icon="◎" title="Run ATS matching" text="See matched evidence and the highest-impact gaps." done={ats != null} onClick={onAnalyze} /><Workflow n="03" icon="◈" title="Practice interviews" text="Generate questions and evaluate your answers." onClick={() => onView('interview')} /><Workflow n="04" icon="◒" title="Check readiness" text="Combine your placement signals into one score." done={readiness != null} onClick={() => onView('readiness')} /></div></Section>
    <div className="mini-insight"><div><span className="eyebrow">QUICK INSIGHT</span><strong>{analytics ? `You currently have ${analytics.resume.total_skills} detected skills with ${analytics.resume.high_confidence_skills} at high confidence.` : 'Your dashboard becomes useful as soon as you upload a resume.'}</strong></div><button className="text-button" onClick={() => onView('analytics')}>View analytics →</button></div>
  </div>;
}
function Stat({ label, value, sub }: { label: string; value: number | string; sub: string }) { return <div className="stat-card"><span>{label}</span><strong>{value}</strong><small>{sub}</small></div>; }
function Bar({ label, value }: { label: string; value: number }) { return <div className="bar-line"><div className="bar-label"><span>{label}</span><b>{Math.round(value)}%</b></div><div className="bar-track"><i style={{ width: `${Math.max(0, Math.min(100, value))}%` }} /></div></div>; }
function Workflow({ n, icon, title, text, onClick, done }: { n: string; icon: string; title: string; text: string; onClick: () => void; done?: boolean }) { return <button className="workflow" onClick={onClick}><span className="workflow-num">{n}</span><span className="workflow-icon">{done ? '✓' : icon}</span><span className="workflow-copy"><strong>{title}</strong><small>{text}</small></span><span className="workflow-arrow">→</span></button>; }

function Resumes({ resumes, skills, structured, sections, selected, setSelected, onUpload, busy }: { resumes: Resume[]; skills: ResumeSkills | null; structured: StructuredResume | null; sections: ResumeSections | null; selected: number | null; setSelected: (n: number | null) => void; onUpload: (f: File) => Promise<void>; busy: boolean }) {
  const [tab, setTab] = useState<'profile' | 'sections'>('profile');
  return <div className="resumes-layout"><div className="library-column"><Section title="Resume library" meta={`${resumes.length} saved`}><div className="library-list">{resumes.map(r => <button className={selected === r.id ? 'resume-item selected' : 'resume-item'} key={r.id} onClick={() => setSelected(r.id)}><div className="file-icon">PDF</div><div><strong>{r.title}</strong><span>{r.original_filename}</span><small>v{r.versions.at(-1)?.version_number ?? 1} · {r.versions.at(-1)?.extraction_status || 'processed'}</small></div><i>›</i></button>)}{!resumes.length && <Empty text="No resumes saved. Upload a PDF or DOCX to create your first resume profile." action="Upload resume" onClick={() => document.getElementById('resume-upload-input')?.click()} />}</div><label className="dropzone"><input id="resume-upload-input" type="file" accept=".pdf,.docx" disabled={busy} onChange={e => { const f = e.target.files?.[0]; if (f) onUpload(f); e.currentTarget.value = ''; }} /><span>＋</span><strong>Upload another version</strong><small>PDF or DOCX · secure local upload</small></label></Section></div><div className="resume-detail"><Section title={resumes.find(r => r.id === selected)?.title || 'Resume intelligence'} meta={selected ? 'Current version' : 'Select a resume'}>{selected ? <><div className="detail-tabs"><button className={tab === 'profile' ? 'active' : ''} onClick={() => setTab('profile')}>Skills & profile</button><button className={tab === 'sections' ? 'active' : ''} onClick={() => setTab('sections')}>Resume sections</button></div>{tab === 'profile' ? <div className="detail-grid"><div><h4>Detected skills <span>{skills?.skills.length ?? 0}</span></h4>{skills?.skills.length ? skills.skills.map(s => <div className="skill-detail" key={s.skill_id}><div><strong>{s.name}</strong><span>{s.category}</span></div><b className={scoreClass(s.confidence)}>{Math.round(s.confidence)}%</b></div>) : <Empty text="No skills were returned for this resume version." />}</div><div><h4>Structured evidence</h4><Evidence structured={structured} /></div></div> : <SectionsView sections={sections} />}</> : <Empty title="Choose a resume" text="Select a resume from the library to inspect skills, education, experience, projects and extracted sections." />}</Section></div></div>;
}
function Evidence({ structured }: { structured: StructuredResume | null }) { if (!structured) return <Empty text="No structured profile available." />; return <div className="evidence"><div className="evidence-group"><span>EDUCATION</span>{structured.education.length ? structured.education.map(x => <div key={x.id}><strong>{x.institution}</strong><small>{[x.degree, x.field_of_study].filter(Boolean).join(' · ') || 'Education'}</small></div>) : <small>None detected</small>}</div><div className="evidence-group"><span>EXPERIENCE</span>{structured.experience.length ? structured.experience.slice(0, 5).map(x => <div key={x.id}><strong>{x.role || 'Experience'} · {x.company}</strong><small>{x.location || 'Location not specified'}</small></div>) : <small>None detected</small>}</div><div className="evidence-group"><span>PROJECTS</span>{structured.projects.length ? structured.projects.slice(0, 5).map(x => <div key={x.id}><strong>{x.name}</strong><small>{x.technologies.join(' · ') || 'Technologies not detected'}</small></div>) : <small>None detected</small>}</div></div>; }
function SectionsView({ sections }: { sections: ResumeSections | null }) { return <div className="sections-view">{sections?.sections.length ? sections.sections.map(s => <article key={s.name}><h4>{s.name}</h4><p>{s.text}</p></article>) : <Empty text="No resume sections were returned." />}</div>; }

function Jobs({ jobs, detail, selected, setSelected, onRefresh, onDelete }: { jobs: Job[]; detail: JobDetail | null; selected: number | null; setSelected: (n: number | null) => void; onRefresh: () => Promise<void>; onDelete: (id: number) => Promise<void> }) {
  const [title, setTitle] = useState(''); const [company, setCompany] = useState(''); const [url, setUrl] = useState(''); const [text, setText] = useState(''); const [busy, setBusy] = useState(false);
  const create = async (e: React.FormEvent) => { e.preventDefault(); setBusy(true); try { const j = await api.createJob({ title, company_name: company || undefined, source_url: url || undefined, raw_text: text }); setTitle(''); setCompany(''); setUrl(''); setText(''); await onRefresh(); setSelected(j.id); } catch (err) { alert((err as Error).message); } finally { setBusy(false); } };
  return <div className="jobs-layout"><div><Section title="Target role library" meta={`${jobs.length} saved`}><div className="library-list">{jobs.map(j => <div className={selected === j.id ? 'job-item selected' : 'job-item'} key={j.id}><button onClick={() => setSelected(j.id)}><div className="job-logo">{(j.company_name || j.title || 'J')[0].toUpperCase()}</div><div><strong>{j.title}</strong><span>{j.company_name || 'Company not specified'}</span><small>{j.required_skill_count} skills · added {new Date(j.created_at).toLocaleDateString()}</small></div></button><button className="icon-button" title="Delete target" onClick={() => { if (window.confirm('Remove this saved job target?')) onDelete(j.id); }}>×</button></div>)}{!jobs.length && <Empty text="Save a target job description to begin matching." />}</div></Section>{detail && <Section title="Selected role" meta="Parsed requirements"><div className="job-summary"><div><span>ROLE</span><strong>{detail.title}</strong></div><div><span>COMPANY</span><strong>{detail.company_name || 'Not specified'}</strong></div><div><span>REQUIRED SKILLS</span><strong>{detail.required_skills.filter(s => s.is_required).length}</strong></div></div><div className="tag-cloud">{detail.required_skills.map(s => <span className={s.is_required ? 'tag required' : 'tag'} key={s.id}>{s.skill_name}{s.is_required ? ' · required' : ' · preferred'}</span>)}</div></Section>}</div><Section title="Add a target job" meta="Paste once · analyze repeatedly"><form onSubmit={create}><Field label="Job title" value={title} onChange={setTitle} placeholder="e.g. Software Engineer" /><Field label="Company" value={company} onChange={setCompany} placeholder="Optional" /><Field label="Source URL" value={url} onChange={setUrl} placeholder="Optional" /><label className="field"><span>Job description</span><textarea rows={14} required value={text} onChange={e => setText(e.target.value)} placeholder="Paste the complete job description…" /></label><button className="primary" disabled={busy || !title || !text}>{busy ? 'Saving…' : 'Save target role →'}</button></form></Section></div>;
}

function Analysis({ ats, gaps, job, jobs, selectedJob, setSelectedJob, selectedResume, run, busy, onView }: { ats: ATS | null; gaps: SkillGap | null; job: JobDetail | null; jobs: Job[]; selectedJob: number | null; setSelectedJob: (n: number | null) => void; selectedResume: number | null; run: () => Promise<void>; busy: boolean; onView: (v: View) => void }) {
  const missing = useMemo(() => gaps?.gaps.filter(g => !g.matched).sort((a, b) => b.importance_weight - a.importance_weight) || [], [gaps]);
  return <div className="analysis-page"><section className="analysis-hero"><div><span className="eyebrow">TARGET MATCH</span><h2>{job?.title || 'Select a target role'}</h2><p>{job?.company_name || 'Choose a saved job and compare it with your active resume.'}</p></div><div className="analysis-controls"><select value={selectedJob ?? ''} onChange={e => setSelectedJob(Number(e.target.value) || null)}><option value="">Select job target</option>{jobs.map(j => <option key={j.id} value={j.id}>{j.title}{j.company_name ? ` · ${j.company_name}` : ''}</option>)}</select><button className="primary" disabled={!selectedResume || !selectedJob || busy} onClick={run}>{busy ? 'Analyzing…' : 'Run analysis →'}</button></div></section>{ats ? <><div className="analysis-score-grid"><div className="score-feature"><ScoreRing value={ats.score} label="ATS match" /><div><span className="eyebrow">OVERALL TARGET FIT</span><h3>{ats.score >= 80 ? 'Strong alignment' : ats.score >= 60 ? 'Promising with gaps' : 'Needs targeted improvement'}</h3><p>{ats.matched_count} of {ats.total_count} detected requirements are matched by resume evidence.</p></div></div><Stat label="Required matched" value={`${ats.matched_required_count}/${ats.total_required_count}`} sub="Must-have requirements" /><Stat label="Preferred matched" value={`${ats.matched_preferred_count}/${ats.total_preferred_count}`} sub="Nice-to-have requirements" /><Stat label="Missing skills" value={missing.length} sub="Prioritized below" /></div><div className="analysis-grid"><Section title="Skill match matrix" meta="Resume evidence"><div className="matrix">{ats.matches.map(m => <div className="matrix-row" key={m.skill_id}><div><strong>{m.skill_name}</strong><span>{m.is_required ? 'Required' : 'Preferred'} · weight {m.importance_weight}</span></div><div className={m.matched ? 'match-badge good-bg' : 'match-badge bad-bg'}>{m.matched ? `✓ ${Math.round(m.confidence)}% evidence` : '× Missing'}</div></div>)}</div></Section><Section title="Highest-priority gaps" meta={`${missing.length} to address`}><div className="matrix">{missing.length ? missing.slice(0, 10).map(g => <div className="matrix-row" key={g.skill_id}><div><strong>{g.skill_name}</strong><span>{g.severity} · weight {g.importance_weight}</span></div><span className={g.is_required ? 'required-label' : 'preferred-label'}>{g.is_required ? 'Required' : 'Preferred'}</span></div>) : <Empty title="Excellent coverage" text="No unmatched skills were found for this target." />}</div></Section></div>{gaps?.learning_roadmap && <Section title="Learning roadmap" meta={`${gaps.learning_roadmap.total_missing_skills} missing skills`}><div className="roadmap-grid">{gaps.learning_roadmap.roadmaps.slice(0, 6).map(r => <article className="roadmap-card" key={r.skill_id}><div className="roadmap-top"><span>PRIORITY {r.priority}</span><b>{r.skill_name}</b></div><p>{r.reason}</p><ol>{r.steps.slice(0, 3).map(s => <li key={s.order}><strong>{s.topic}</strong><small>{s.project_task}</small></li>)}</ol></article>)}</div></Section>}</> : <Section title="Run your first target analysis"><Empty title="No analysis yet" text="Select your active resume and a saved job target, then run the matcher." action={jobs.length ? 'Choose a target above' : 'Add a job target'} onClick={() => onView(jobs.length ? 'analysis' : 'jobs')} /></Section>}</div>;
}

type PracticeRecord = { id: string; role: string; question: string; score: number; createdAt: string };

function Interview({ careers, account }: { careers: Careers | null; account: string }) {
  const interviewRoles = ['Backend Developer', 'Frontend Developer', 'Full Stack Developer', 'Data Analyst', 'Data Scientist', 'ML Engineer', 'DevOps Engineer', 'Cloud Engineer', 'Software Engineer'];
  const recommendedRole = careers?.recommendations[0]?.career.name;
  const [role, setRole] = useState(recommendedRole || 'Software Engineer');
  const [category, setCategory] = useState('');
  const [difficulty, setDifficulty] = useState('');
  const [prep, setPrep] = useState<{ role: string; questions: InterviewQuestion[] } | null>(null);
  const [selected, setSelected] = useState<InterviewQuestion | null>(null);
  const [answer, setAnswer] = useState('');
  const [evaluation, setEvaluation] = useState<InterviewEvaluation | null>(null);
  const [busy, setBusy] = useState(false);
  const historyKey = `placementgenie-practice-${account.toLowerCase()}`;
  const [practiceHistory, setPracticeHistory] = useState<PracticeRecord[]>(() => {
    try {
      const saved: unknown = JSON.parse(localStorage.getItem(historyKey) || '[]');
      return Array.isArray(saved) ? saved.filter((item): item is PracticeRecord =>
        item && typeof item.id === 'string' && typeof item.role === 'string' &&
        typeof item.question === 'string' && typeof item.score === 'number' &&
        typeof item.createdAt === 'string'
      ).slice(0, 20) : [];
    } catch { return []; }
  });

  useEffect(() => {
    if (recommendedRole && interviewRoles.includes(recommendedRole)) {
      setRole(recommendedRole);
      setPrep(null);
      setSelected(null);
      setEvaluation(null);
      setAnswer('');
    }
  }, [recommendedRole]);

  const generate = async () => { setBusy(true); try { setPrep(await api.interview({ role, category: category || undefined, difficulty: difficulty || undefined, limit: 10 })); setSelected(null); setEvaluation(null); setAnswer(''); } catch (e) { alert((e as Error).message); } finally { setBusy(false); } };
  const evaluateAnswer = async () => {
    if (!selected || !answer.trim()) return;
    setBusy(true);
    try {
      const result = await api.evaluate({ question: selected, answer });
      setEvaluation(result);
      const record: PracticeRecord = {
        id: crypto.randomUUID(), role, question: selected.question,
        score: result.score, createdAt: new Date().toISOString(),
      };
      setPracticeHistory(current => {
        const next = [record, ...current].slice(0, 20);
        localStorage.setItem(historyKey, JSON.stringify(next));
        return next;
      });
    } catch (e) { alert((e as Error).message); } finally { setBusy(false); }
  };
  const clearPracticeHistory = () => {
    localStorage.removeItem(historyKey);
    setPracticeHistory([]);
  };
  return <div className="interview-layout"><Section title="Question studio" meta="Role-specific practice"><div className="form-grid"><label className="field"><span>Target role</span><select value={role} onChange={e => { setRole(e.target.value); setPrep(null); setSelected(null); setEvaluation(null); setAnswer(''); }}>{interviewRoles.map(r => <option key={r} value={r}>{r}</option>)}</select></label><label className="field"><span>Category</span><select value={category} onChange={e => setCategory(e.target.value)}><option value="">All categories</option><option>technical</option><option>behavioral</option><option>system_design</option></select></label><label className="field"><span>Difficulty</span><select value={difficulty} onChange={e => setDifficulty(e.target.value)}><option value="">All difficulty</option><option>easy</option><option>medium</option><option>hard</option></select></label></div><button className="primary" disabled={busy || !role.trim()} onClick={generate}>{busy ? 'Generating…' : 'Generate questions →'}</button><div className="question-list">{prep?.questions.map(q => <button className={selected?.id === q.id ? 'question-card selected' : 'question-card'} onClick={() => { setSelected(q); setEvaluation(null); }} key={q.id}><div><span>{q.category.replace('_', ' ')}</span><b>{q.difficulty}</b></div><strong>{q.question}</strong><small>{q.focus_areas.join(' · ')}</small></button>) || <Empty text="Generate a question set to start practicing." />}</div></Section><Section title="Practice room" meta={selected ? selected.category : 'Select a question'}>{selected ? <><div className="practice-question"><span>QUESTION</span><strong>{selected.question}</strong><small>Focus: {selected.focus_areas.join(' · ')}</small></div><label className="field"><span>Your answer</span><textarea rows={13} value={answer} onChange={e => setAnswer(e.target.value)} placeholder="Write your answer as if you were in the interview…" /></label><button className="primary" disabled={busy || !answer.trim()} onClick={evaluateAnswer}>{busy ? 'Evaluating…' : 'Evaluate answer →'}</button>{evaluation && <Evaluation result={evaluation} />}</> : <Empty title="Practice room ready" text="Select a generated question on the left to write and evaluate an answer." />}<div className="practice-history"><div className="practice-history-head"><strong>Recent practice</strong>{practiceHistory.length > 0 && <button className="secondary" onClick={clearPracticeHistory}>Clear history</button>}</div>{practiceHistory.length ? practiceHistory.map(record => <div className="practice-history-row" key={record.id}><div><strong>{record.role}</strong><span>{record.question}</span><small>{new Date(record.createdAt).toLocaleDateString()}</small></div><b className={scoreClass(record.score)}>{Math.round(record.score)}%</b></div>) : <p className="practice-history-empty">Your evaluated answers will appear here so you can track your practice.</p>}</div></Section></div>;
}
function Evaluation({ result }: { result: InterviewEvaluation }) { return <div className="evaluation"><div className="evaluation-score"><strong className={scoreClass(result.score)}>{Math.round(result.score)}%</strong><span>Answer quality</span></div><p>{result.completeness}</p><div className="eval-grid"><div><span>STRENGTHS</span>{result.strengths.map(x => <p key={x}>✓ {x}</p>)}</div><div><span>IMPROVEMENTS</span>{result.improvements.map(x => <p key={x}>→ {x}</p>)}</div></div><div className="recommendation"><span>RECOMMENDATION</span><p>{result.recommendation}</p></div></div>; }

function Readiness({ analytics, ats, onAnalyze }: { analytics: Analytics | null; ats: ATS | null; onAnalyze: () => Promise<void> }) {
  const [interview, setInterview] = useState(70); const [resume, setResume] = useState(Math.round(analytics?.resume.average_confidence ?? 0)); const [skill, setSkill] = useState(Math.round(analytics?.resume.average_confidence ?? 0)); const [job, setJob] = useState(Math.round(ats?.score ?? analytics?.ats_score ?? 0)); const [result, setResult] = useState<Readiness | null>(null);
  useEffect(() => { setResume(Math.round(analytics?.resume.average_confidence ?? 0)); setSkill(Math.round(analytics?.resume.average_confidence ?? 0)); if (ats) setJob(Math.round(ats.score)); }, [analytics, ats]);
  const calculate = async () => setResult(await api.readiness({ resume_score: resume, skill_score: skill, interview_score: interview, job_match_score: job }));
  return <div className="readiness-page"><section className="readiness-hero"><div><span className="eyebrow">PLACEMENT READINESS ENGINE</span><h2>How ready are you for your target role?</h2><p>Adjust the four signals below, or use the latest system scores where available.</p></div>{result ? <ScoreRing value={result.overall_score} label="Overall readiness" /> : <div className="readiness-placeholder">?</div>}</section><div className="readiness-grid"><Section title="Readiness signals" meta="Weighted inputs"><div className="slider-list"><Slider label="Resume quality" value={resume} setValue={setResume} hint="Clarity and evidence in your current resume." /><Slider label="Skill confidence" value={skill} setValue={setSkill} hint="Strength of detected skill evidence." /><Slider label="Interview confidence" value={interview} setValue={setInterview} hint="Your current practice confidence." /><Slider label="Target job match" value={job} setValue={setJob} hint="Latest ATS match for the selected role." /></div><div className="button-row"><button className="primary" onClick={calculate}>Calculate readiness →</button>{!ats && <button className="secondary" onClick={onAnalyze}>Run target match</button>}</div></Section>{result ? <Section title={result.level} meta={`${Math.round(result.overall_score)}% overall`}><div className="readiness-result"><p>{result.explanation}</p><div className="result-columns"><div><span>STRENGTHS</span>{result.strengths.map(x => <p key={x}>✓ {x}</p>)}</div><div><span>FOCUS AREAS</span>{result.focus_areas.map(x => <p key={x}>→ {x}</p>)}</div></div></div></Section> : <Section title="What the score means"><div className="readiness-guide"><Guide n="80–100" title="Placement ready" text="Strong signals across the major preparation dimensions." /><Guide n="60–79" title="Close to ready" text="Good foundation with a few areas worth strengthening." /><Guide n="0–59" title="Build the foundation" text="Use the signals to identify the highest-impact preparation work." /></div></Section>}</div></div>;
}
function Slider({ label, value, setValue, hint }: { label: string; value: number; setValue: (n: number) => void; hint: string }) { return <label className="slider"><div><strong>{label}</strong><b>{value}%</b></div><small>{hint}</small><input type="range" min="0" max="100" value={value} onChange={e => setValue(Number(e.target.value))} /></label>; }
function Guide({ n, title, text }: { n: string; title: string; text: string }) { return <div className="guide"><b>{n}</b><div><strong>{title}</strong><span>{text}</span></div></div>; }

function AnalyticsPage({ analytics, history }: { analytics: Analytics | null; history: History | null }) { const max = Math.max(...(history?.points.map(x => x.total_skills) || [1]), 1); return <div className="analytics-page"><div className="stat-grid"><Stat label="Total skills" value={analytics?.resume.total_skills ?? '—'} sub="Current resume" /><Stat label="High confidence" value={analytics?.resume.high_confidence_skills ?? '—'} sub="Strong evidence" /><Stat label="Average confidence" value={analytics ? pct(analytics.resume.average_confidence) : '—'} sub="Current skill signal" /><Stat label="ATS score" value={analytics?.ats_score != null ? pct(analytics.ats_score) : '—'} sub="Latest target match" /></div><div className="analytics-grid"><Section title="Skill confidence" meta="Current resume"><div className="skill-bars">{analytics?.resume.skills.map(s => <Bar key={s.skill_name} label={s.skill_name} value={s.confidence} />) || <Empty text="Select a resume to view analytics." />}</div></Section><Section title="Resume version progress" meta="Skills detected per version"><div className="history-chart">{history?.points.length ? history.points.map(p => <div className="history-column" key={p.resume_version_id}><div className="history-bar-wrap"><i style={{ height: `${Math.max(8, p.total_skills / max * 100)}%` }} /></div><strong>v{p.version_number}</strong><small>{p.total_skills} skills</small></div>) : <Empty text="Upload multiple versions to see progress." />}</div></Section></div><Section title="Version history" meta={`${history?.points.length ?? 0} points`}><div className="history-table"><div className="history-row header"><span>Version</span><span>Created</span><span>Status</span><span>Skills</span><span>Confidence</span></div>{history?.points.map(p => <div className="history-row" key={p.resume_version_id}><span>v{p.version_number}</span><span>{new Date(p.created_at).toLocaleDateString()}</span><span>{p.extraction_status}</span><span>{p.total_skills}</span><span>{pct(p.average_confidence)}</span></div>) || <Empty text="No version history yet." />}</div></Section></div>; }

function Settings({ user, onLogout, onUserUpdate, theme, onThemeChange }: { user: { full_name: string | null; email: string } | null; onLogout: () => void; onUserUpdate: (u: { full_name: string | null; email: string }) => void; theme: 'dark' | 'light'; onThemeChange: (v: 'dark' | 'light') => void }) {
  const [name, setName] = useState(user?.full_name || '');
  const [profileForm, setProfileForm] = useState({ headline: '', phone: '', location: '', college: '', degree: '', specialization: '', graduation_year: '', bio: '', github_url: '', linkedin_url: '', portfolio_url: '' });
  const [saving, setSaving] = useState(false);
  const [saved, setSaved] = useState(false);

  useEffect(() => {
    api.profile().then(p => setProfileForm({
      headline: p.headline || '', phone: p.phone || '', location: p.location || '', college: p.college || '',
      degree: p.degree || '', specialization: p.specialization || '', graduation_year: p.graduation_year?.toString() || '',
      bio: p.bio || '', github_url: p.github_url || '', linkedin_url: p.linkedin_url || '', portfolio_url: p.portfolio_url || ''
    })).catch(() => undefined);
  }, []);

  const save = async () => {
    setSaving(true);
    try {
      const [u] = await Promise.all([
        api.updateMe({ full_name: name.trim() }),
        api.updateProfile({ ...profileForm, graduation_year: profileForm.graduation_year ? Number(profileForm.graduation_year) : null })
      ]);
      onUserUpdate(u);
      setSaved(true);
      window.setTimeout(() => setSaved(false), 1800);
    } catch (e) { alert((e as Error).message); } finally { setSaving(false); }
  };

  const update = (key: keyof typeof profileForm, value: string) => setProfileForm(x => ({ ...x, [key]: value }));

  return <div className="settings-page">
    <section className="settings-intro">
      <div><span className="eyebrow">ACCOUNT SETTINGS</span><h2>Settings</h2><p>Manage your account, professional profile and workspace appearance.</p></div>
      {saved && <span className="saved-pill">✓ Changes saved</span>}
    </section>

    <div className="settings-grid">
      <Section title="Account" meta="Personal account">
        <div className="account-card"><div className="avatar large">{(user?.full_name || user?.email || 'U')[0].toUpperCase()}</div><div className="account-copy"><strong>{user?.full_name || 'Student'}</strong><span>{user?.email || '—'}</span></div></div>
        <div className="setting-detail"><span>Email address</span><b>{user?.email || '—'}</b></div>
        <div className="setting-detail"><span>Account status</span><b className="status-active"><i /> Active</b></div>
      </Section>

      <Section title="Appearance" meta="Choose how PlacementGenie looks">
        <div className="theme-picker">
          <button className={theme === 'light' ? 'theme-option selected' : 'theme-option'} onClick={() => onThemeChange('light')} aria-pressed={theme === 'light'}>
            <span className="theme-preview light-preview"><i /><i /><i /></span><span><strong>Day</strong><small>Light workspace</small></span><b>☀</b>
          </button>
          <button className={theme === 'dark' ? 'theme-option selected' : 'theme-option'} onClick={() => onThemeChange('dark')} aria-pressed={theme === 'dark'}>
            <span className="theme-preview dark-preview"><i /><i /><i /></span><span><strong>Night</strong><small>Dark workspace</small></span><b>☾</b>
          </button>
        </div>
      </Section>

      <Section title="Professional profile" meta="Visible across your career workspace">
        <div className="form-grid two">
          <Field label="Full name" value={name} onChange={setName} placeholder="Your name" />
          <Field label="Professional headline" value={profileForm.headline} onChange={v => update('headline', v)} placeholder="e.g. B.Tech CSE student" />
          <Field label="Location" value={profileForm.location} onChange={v => update('location', v)} placeholder="City, State" />
          <Field label="Phone" value={profileForm.phone} onChange={v => update('phone', v)} placeholder="Optional" />
          <Field label="College / university" value={profileForm.college} onChange={v => update('college', v)} placeholder="College / university" />
          <Field label="Degree" value={profileForm.degree} onChange={v => update('degree', v)} placeholder="B.Tech" />
          <Field label="Specialization" value={profileForm.specialization} onChange={v => update('specialization', v)} placeholder="Computer Science" />
          <Field label="Graduation year" value={profileForm.graduation_year} onChange={v => update('graduation_year', v)} placeholder="2027" />
          <Field label="GitHub URL" value={profileForm.github_url} onChange={v => update('github_url', v)} placeholder="https://github.com/..." />
          <Field label="LinkedIn URL" value={profileForm.linkedin_url} onChange={v => update('linkedin_url', v)} placeholder="https://linkedin.com/in/..." />
          <Field label="Portfolio URL" value={profileForm.portfolio_url} onChange={v => update('portfolio_url', v)} placeholder="https://..." />
          <label className="field full"><span>Professional bio</span><textarea rows={4} value={profileForm.bio} onChange={e => update('bio', e.target.value)} placeholder="A concise summary of your background, strengths and career interests." /></label>
        </div>
        <div className="profile-actions"><span className="profile-note">Keep your profile current so career recommendations and placement insights have better context.</span><button className="primary" disabled={saving} onClick={save}>{saving ? 'Saving…' : 'Save changes →'}</button></div>
      </Section>

      <Section title="Session" meta="Current browser">
        <div className="session-card"><div className="session-icon">✓</div><div><strong>Signed in</strong><span>Your current PlacementGenie session is active in this browser.</span></div><button className="danger" onClick={onLogout}>Sign out</button></div>
      </Section>
    </div>
  </div>;
}


export default App;
