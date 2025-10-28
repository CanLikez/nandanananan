// === KNOWLEDGE BASE ===
const RULES = [
  { if: "Diabetes", then_dont: ["Gula", "Kue Manis", "Sirup", "Permen"], then_recommend: ["Sayur Hijau", "Tahu", "Tempe", "Nasi Merah", "Buah Apel"] },
  { if: "Darah Tinggi", then_dont: ["Garam", "Lemak Jenuh", "Makanan Cepat Saji", "Kerupuk"], then_recommend: ["Ikan", "Sayur Hijau", "Buah Pisang", "Nasi Merah"] },
  { if: "Asam Urat", then_dont: ["Jeroan", "Seafood", "Kacang Tanah"], then_recommend: ["Sayur Hijau", "Nasi Merah", "Buah Pepaya"] },
  { if: "Kolesterol Tinggi", then_dont: ["Lemak Jenuh", "Daging Merah", "Gorengan"], then_recommend: ["Ikan", "Sayur Hijau", "Buah Apel", "Tahu", "Tempe"] },
  { if: "Gagal Ginjal", then_dont: ["Jeroan", "Susu", "Keju", "Kacang Kedelai"], then_recommend: ["Sayur Hijau", "Buah Pepaya", "Nasi Putih", "Ikan"] },
  { if: "Obesitas", then_dont: ["Gula", "Kue Manis", "Makanan Cepat Saji", "Gorengan"], then_recommend: ["Sayur Hijau", "Brokoli", "Ikan", "Buah Apel"] },
  { if: "Gastritis (Maag)", then_dont: ["Kopi", "Soda", "Makanan Pedas", "Kafein"], then_recommend: ["Nasi Putih", "Sayur Hijau", "Tempe", "Air Putih", "Buah Pisang"] }
];

const ALL_FOOD = {
  protein_hewani: ["Ikan", "Ayam", "Telur", "Udang", "Cumi", "Susu", "Keju", "Yogurt"],
  protein_nabati: ["Tahu", "Tempe", "Kacang Merah", "Kacang Hijau", "Kacang Kedelai"],
  karbohidrat: ["Nasi Putih", "Nasi Merah", "Roti Gandum", "Kentang", "Singkong", "Ubi"],
  sayur_dan_buah: ["Sayur Hijau", "Brokoli", "Wortel", "Bayam", "Tomat", "Timun", "Buah Pisang", "Buah Apel", "Buah Pepaya", "Buah Jeruk"],
  minuman: ["Air Putih", "Teh", "Kopi", "Soda", "Jus Buah"]
};

// === FORWARD CHAINING ENGINE ===
function forwardChaining(facts, alergi = []) {
  let dontSet = new Set();
  let recommendSet = new Set();

  RULES.forEach(rule => {
    if (facts.includes(rule.if)) {
      rule.then_dont.forEach(item => dontSet.add(item));
      rule.then_recommend.forEach(item => recommendSet.add(item));
    }
  });

  alergi.forEach(a => dontSet.add(a));

  let filteredRecommend = new Set([...recommendSet].filter(x => !dontSet.has(x)));

  let allowedCategorized = {};

  for (const [category, foods] of Object.entries(ALL_FOOD)) {
    const allowedFoodsInCategory = foods
      .filter(food => !dontSet.has(food))
      .sort();

    allowedCategorized[category] = allowedFoodsInCategory;
  }
  
  return {
    forbidden: [...dontSet].sort(),
    allowed: allowedCategorized,
    recommended: [...filteredRecommend].sort()
  };
}

// === EXAMPLE INPUT ===
const userPenyakit = ["Diabetes", "Darah Tinggi"];
const userAlergi = ["Ikan"];

const hasil = forwardChaining(userPenyakit, userAlergi);

console.log("🚫 Tidak Boleh Dikonsumsi:");
console.log(hasil.forbidden.join(", "));

console.log("\n✅ Boleh Dikonsumsi:");
for (const [category, foods] of Object.entries(hasil.allowed)) {
  if (foods.length > 0) {
    const categoryName = category.split('_')
      .map(word => word.charAt(0).toUpperCase() + word.slice(1))
      .join(' ');

    console.log(`  > ${categoryName}:`);
    console.log(`    ${foods.join(", ")}`);
  }
}
// === SELESAI ===

console.log("\n🍽️ Rekomendasi Menu:");
console.log(hasil.recommended.join(", "));