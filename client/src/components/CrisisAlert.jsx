export default function CrisisAlert() {
  return (
    <div className="bg-red-50 border border-red-200 rounded-lg p-4 mb-4 mx-4">
      <div className="flex items-start gap-3">
        <span className="text-2xl">🆘</span>
        <div>
          <p className="font-semibold text-red-800 text-sm mb-1">
            Crisis Resources — You are not alone
          </p>
          <ul className="text-sm text-red-700 space-y-1">
            <li>
              <strong>988 Suicide &amp; Crisis Lifeline</strong> — Call or text{" "}
              <a href="tel:988" className="underline font-bold">988</a> (US, 24/7)
            </li>
            <li>
              <strong>Crisis Text Line</strong> — Text <strong>HOME</strong> to{" "}
              <strong>741741</strong>
            </li>
            <li>
              <strong>International</strong> —{" "}
              <a
                href="https://www.iasp.info/resources/Crisis_Centres/"
                target="_blank"
                rel="noreferrer"
                className="underline"
              >
                iasp.info/resources/Crisis_Centres
              </a>
            </li>
          </ul>
        </div>
      </div>
    </div>
  );
}
