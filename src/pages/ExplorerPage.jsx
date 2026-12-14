import Checker from './CheckerPage.jsx';

// The Incident Explorer: the scenario checker.
export default function ExplorerPage({ asof, setAsof, inp, setInp }) {
  return (
    <div className="fr-stack">
      <Checker asof={asof} setAsof={setAsof} inp={inp} setInp={setInp} />
    </div>
  );
}
