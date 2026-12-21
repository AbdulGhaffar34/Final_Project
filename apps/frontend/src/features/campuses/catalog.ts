export const campuses = [
  { code: "IUB-BJ", name: "Baghdad-ul-Jadeed Campus" },
  { code: "IUB-AB", name: "Abbasia Campus" },
  { code: "IUB-KF", name: "Khawaja Fareed Campus" },
  { code: "IUB-RYK", name: "Rahim Yar Khan Sub-Campus" },
  { code: "IUB-BN", name: "Bahawalnagar Sub-Campus" },
] as const;

export type CampusName = (typeof campuses)[number]["name"];

export function isCampusName(value: string): value is CampusName {
  return campuses.some((campus) => campus.name === value);
}
