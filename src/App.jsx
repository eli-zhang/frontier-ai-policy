import { useState } from 'react';
import { useRoute, ScrollToTop } from './router.jsx';
import { todayIso } from './lib/util.jsx';
import NavBar from './components/NavBar.jsx';
import ControlBar from './components/ControlBar.jsx';
import Footer from './components/Footer.jsx';
import HomePage from './pages/HomePage.jsx';
import TimelinePage from './pages/TimelinePage.jsx';
import LawsPage from './pages/LawsPage.jsx';
import FilingsPage from './pages/FilingsPage.jsx';
import AgenciesPage from './pages/AgenciesPage.jsx';
import SourcesPage from './pages/SourcesPage.jsx';

const START = {
  exp: 25.7, large: true, where: { ca: true, ny: true, il: true, eu: true },
  loc: true, weights: false, deception: false, cyber: false, cbrn: false, nearmiss: false,
  people: 'none', property: 'none', catrisk: false, intest: false, imminent: false, infra: false, internal: false
};

export default function App() {
  const { page, sub } = useRoute();
  const [asof, setAsof] = useState(todayIso);
  const [showPending, setShowPending] = useState(false);
  const [inp, setInp] = useState(START);
  const shared = { asof, showPending, sub };
  const body = {
    home: <HomePage {...shared} inp={inp} setInp={setInp} />,
    timeline: <TimelinePage {...shared} />,
    laws: <LawsPage {...shared} />,
    filings: <FilingsPage {...shared} />,
    agencies: <AgenciesPage {...shared} />,
    sources: <SourcesPage {...shared} />
  }[page];
  return (
    <>
      <ScrollToTop page={page} />
      <NavBar page={page} />
      {page !== 'sources' && page !== 'filings' && (
        <div className="ctl-band"><div className="ctl-band-in">
          <ControlBar asof={asof} setAsof={setAsof} showPending={showPending} setShowPending={setShowPending} noDate={page === 'agencies'} />
        </div></div>
      )}
      <main className="site">
        <div className="fr">{body}</div>
      </main>
      <Footer />
    </>
  );
}
