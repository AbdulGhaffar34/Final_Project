export const universityName = "The Islamia University of Bahawalpur";

export function UniversityCrest({ className = "" }: { className?: string }) {
  return (
    <span className={"iub-crest " + className}>
      <img src="/iub-logo.jpeg" width={343} height={400} alt={universityName + " crest"} />
    </span>
  );
}

export function UniversityBrand({ subtitle }: { subtitle?: string }) {
  return (
    <span className="iub-brand">
      <UniversityCrest />
      <span className="iub-brand-copy">
        <strong>{universityName}</strong>
        {subtitle && <small>{subtitle}</small>}
      </span>
    </span>
  );
}
