import { useState } from 'react';
import { useRoute, ScrollToTop } from './router.jsx';
import { todayIso } from './lib/util.jsx';
import { START } from './lib/start.js';
import NavBar from './components/NavBar.jsx';
import ControlBar from './components/ControlBar.jsx';
import Footer from './components/Footer.jsx';
import HomePage from './pages/HomePage.jsx';
import TimelinePage from './pages/TimelinePage.jsx';
import LawsPage from './pages/LawsPage.jsx';
import FilingsPage from './pages/FilingsPage.jsx';
import AgenciesPage from './pages/AgenciesPage.jsx';
import SourcesPage from './pages/SourcesPage.jsx';


export default function App() {
  const { page, sub } = useRoute();
  const [asof, setAsof] = useState(todayIso);
  const [showPending, setShowPending] = useState(false);
  // Which proposed bills the Agency powers page includes. null means all of them.
  const [bills, setBills] = useState(null);
  // The Laws page's status filter lives here so the home page notice can open the page on "Proposed".
  const [lawsStatus, setLawsStatus] = useState('all');
  const exploreBills = () => { setShowPending(true); setBills(null); setLawsStatus('pending'); };
  const [inp, setInp] = useState(START);
  const shared = { asof, showPending, sub };
  const body = {
    home: <HomePage {...shared} setAsof={setAsof} inp={inp} setInp={setInp} onExploreBills={exploreBills} />,
    timeline: <TimelinePage {...shared} />,
    laws: <LawsPage {...shared} status={lawsStatus} setStatus={setLawsStatus} setShowPending={setShowPending} />,
    filings: <FilingsPage {...shared} />,
    agencies: <AgenciesPage {...shared} setShowPending={setShowPending} bills={bills} setBills={setBills} />,
    sources: <SourcesPage {...shared} />
  }[page];
  return (
    <>
      <ScrollToTop page={page} />
      <NavBar page={page} />
      {page !== 'sources' && page !== 'filings' && page !== 'agencies' && (
        <div className="ctl-band"><div className="ctl-band-in">
          <ControlBar asof={asof} setAsof={setAsof} showPending={showPending} setShowPending={(v) => { setShowPending(v); setBills(null); }} noDate={page === 'agencies'} />
        </div></div>
      )}
      <main className="site">
        <div className="fr">{body}</div>
      </main>
      <Footer />
    </>
  );
}
