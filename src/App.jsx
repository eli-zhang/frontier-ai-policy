import { useState } from 'react';
import { useRoute, ScrollToTop } from './router.jsx';
import { todayIso } from './lib/util.jsx';
import { START } from './lib/start.js';
import NavBar from './components/NavBar.jsx';
import ControlBar from './components/ControlBar.jsx';
import Footer from './components/Footer.jsx';
import ExplorerPage from './pages/ExplorerPage.jsx';
import TimelinePage from './pages/TimelinePage.jsx';
import LawsPage from './pages/LawsPage.jsx';
import FilingsPage from './pages/FilingsPage.jsx';
import AgenciesPage from './pages/AgenciesPage.jsx';
import SourcesPage from './pages/SourcesPage.jsx';


export default function App() {
  const { page, sub } = useRoute();
  const [asof, setAsof] = useState(todayIso);
  // Which proposed bills the Agency powers page includes: none to start with. null means all of them.
  const [bills, setBills] = useState([]);
  // The Laws page's status filter, and what its notice about the new bills does when followed.
  const [lawsStatus, setLawsStatus] = useState('all');
  const exploreBills = () => setLawsStatus('pending');
  const [inp, setInp] = useState(START);
  const shared = { asof, sub };
  const body = {
    timeline: <TimelinePage {...shared} />,
    laws: <LawsPage {...shared} status={lawsStatus} setStatus={setLawsStatus} onExploreBills={exploreBills} />,
    explorer: <ExplorerPage {...shared} setAsof={setAsof} inp={inp} setInp={setInp} />,
    filings: <FilingsPage {...shared} />,
    agencies: <AgenciesPage {...shared} bills={bills} setBills={setBills} />,
    sources: <SourcesPage {...shared} />
  }[page];
  return (
    <>
      <ScrollToTop page={page} />
      <NavBar page={page} />
      {page !== 'sources' && page !== 'filings' && page !== 'agencies' && (
        <div className="ctl-band"><div className="ctl-band-in">
          <ControlBar asof={asof} setAsof={setAsof} />
        </div></div>
      )}
      <main className="site">
        <div className="fr">{body}</div>
      </main>
      <Footer />
    </>
  );
}
