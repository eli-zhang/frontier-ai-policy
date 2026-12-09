const P = { viewBox: '0 0 16 16', width: 16, height: 16, fill: 'none', stroke: 'currentColor', strokeWidth: 1.5, strokeLinejoin: 'round', 'aria-hidden': true };
export const Icon = {
  scope: () => (<svg {...P}><path d="M2 4h12M2 8h12M2 12h12" /><circle cx="5" cy="4" r="1.7" fill="var(--color-panel)" /><circle cx="11" cy="8" r="1.7" fill="var(--color-panel)" /><circle cx="7" cy="12" r="1.7" fill="var(--color-panel)" /></svg>),
  send: () => (<svg {...P}><path d="M2 7.5 14 2l-5 12-2-4.5z" /><path d="M7 9.5 14 2" /></svg>),
  shield: () => (<svg {...P}><path d="M8 1.5 13.5 3.5v4c0 3.3-2.3 5.8-5.5 7-3.2-1.2-5.5-3.7-5.5-7v-4z" /></svg>),
  eye: () => (<svg {...P}><path d="M1.5 8S4 3.5 8 3.5 14.5 8 14.5 8 12 12.5 8 12.5 1.5 8 1.5 8z" /><circle cx="8" cy="8" r="2" /></svg>),
  arrow: () => (<svg {...P}><path d="M3 8h10M9 4l4 4-4 4" /></svg>)
};
export function BrandMark() {
  return (
    <span className="brand-mark" aria-hidden="true">
      <svg viewBox="0 0 20 20" width="20" height="20" fill="none" stroke="currentColor" strokeWidth="1.6" strokeLinejoin="round">
        <path d="M2.5 7.5 10 3l7.5 4.5z" /><path d="M4.5 8.5v6M8 8.5v6M12 8.5v6M15.5 8.5v6" /><path d="M2.5 16.5h15" />
      </svg>
    </span>
  );
}
