import sqlite3

conn = sqlite3.connect("pharmacy.db")
cursor = conn.cursor()

cursor.executescript("""INSERT INTO medicines (name, category, price, stock) VALUES
('Doliprane', 'Antalgique', 12.0, 120),
('Efferalgan', 'Antalgique', 14.0, 80),
('Aspirine', 'Antalgique', 10.0, 200),
('Ibuprofene', 'Anti-inflammatoire', 18.0, 150),
('Nurofen', 'Anti-inflammatoire', 20.0, 90),
('Augmentin', 'Antibiotique', 65.0, 45),
('Amoxicilline', 'Antibiotique', 30.0, 110),
('Azithromycine', 'Antibiotique', 55.0, 60),
('Ciprofloxacine', 'Antibiotique', 40.0, 70),
('Clamoxyl', 'Antibiotique', 28.0, 95),

('Spasfon', 'Antispasmodique', 22.0, 130),
('Smecta', 'Gastro-intestinal', 35.0, 160),
('Gaviscon', 'Gastro-intestinal', 50.0, 140),
('Omeprazole', 'Gastro-intestinal', 25.0, 180),
('Loperamide', 'Gastro-intestinal', 15.0, 90),

('Ventoline', 'Respiratoire', 45.0, 75),
('Budesonide', 'Respiratoire', 70.0, 40),
('Seretide', 'Respiratoire', 120.0, 30),
('Salbutamol', 'Respiratoire', 35.0, 85),

('Metformine', 'Antidiabétique', 60.0, 140),
('Gliclazide', 'Antidiabétique', 55.0, 95),

('Atorvastatine', 'Cardiovasculaire', 80.0, 100),
('Amlodipine', 'Cardiovasculaire', 45.0, 150),
('Bisoprolol', 'Cardiovasculaire', 50.0, 110),
('Ramipril', 'Cardiovasculaire', 48.0, 120),

('Loratadine', 'Antihistaminique', 25.0, 210),
('Cetirizine', 'Antihistaminique', 20.0, 190),
('Desloratadine', 'Antihistaminique', 35.0, 140),

('Dolirhume', 'ORL', 30.0, 85),
('Hexaspray', 'ORL', 28.0, 60),

('Vitamine C', 'Vitamines', 20.0, 300),
('Vitamine D3', 'Vitamines', 25.0, 250),
('Zinc', 'Vitamines', 18.0, 220),

('Betadine', 'Dermatologique', 15.0, 170),
('Fucidine', 'Dermatologique', 40.0, 90),
('Ciclopirox', 'Dermatologique', 55.0, 60),

('Paracetamol Bio', 'Antalgique', 13.0, 140),
('Dafalgan', 'Antalgique', 16.0, 130),
('Tramadol', 'Antalgique', 70.0, 50),

('Augmentin Duo', 'Antibiotique', 75.0, 40),
('Amoxil', 'Antibiotique', 32.0, 100),
('Zinnat', 'Antibiotique', 68.0, 55),

('Plavix', 'Cardiovasculaire', 110.0, 70),
('Cardensiel', 'Cardiovasculaire', 60.0, 85),

('Maalox', 'Gastro-intestinal', 28.0, 160),
('Forlax', 'Gastro-intestinal', 32.0, 120),

('Berodual', 'Respiratoire', 85.0, 45),
('Pulmicort', 'Respiratoire', 95.0, 35),

('Insuline Lantus', 'Antidiabétique', 150.0, 25),
('Insuline Novorapid', 'Antidiabétique', 140.0, 30),

('Aerius', 'Antihistaminique', 38.0, 160),
('Xyzal', 'Antihistaminique', 33.0, 140),

('Solupred', 'Anti-inflammatoire', 22.0, 90),
('Prednisone', 'Anti-inflammatoire', 18.0, 110),

('Doliprane 1000', 'Antalgique', 15.0, 200),
('Efferalgan 1g', 'Antalgique', 17.0, 180),

('Augmentin 1g', 'Antibiotique', 80.0, 35),
('Amoxicilline 500mg', 'Antibiotique', 28.0, 150),

('Smecta Orange', 'Gastro-intestinal', 38.0, 140),
('Gaviscon Advance', 'Gastro-intestinal', 55.0, 130),

('Ventoline Spray', 'Respiratoire', 50.0, 70),
('Seretide Diskus', 'Respiratoire', 125.0, 25),

('Amlor', 'Cardiovasculaire', 42.0, 160),
('Tareg', 'Cardiovasculaire', 58.0, 90),

('Spiriva', 'Respiratoire', 130.0, 20),
('Singulair', 'Respiratoire', 90.0, 40),

('Euthyrox', 'Hormonal', 40.0, 120),
('Levothyrox', 'Hormonal', 35.0, 140),

('Flagyl', 'Antibiotique', 30.0, 80),
('Bactrim', 'Antibiotique', 35.0, 95),

('Doliprane Enfant', 'Antalgique', 10.0, 180),
('Nurofen Enfant', 'Antalgique', 12.0, 160),

('Fervex', 'ORL', 25.0, 110),
('Humex', 'ORL', 22.0, 130),

('Daktarin', 'Dermatologique', 45.0, 70),
('Bepanthen', 'Dermatologique', 30.0, 150),

('Gyno-Pevaryl', 'Dermatologique', 60.0, 40),
('Canesten', 'Dermatologique', 50.0, 55),

('Rhinathiol', 'Respiratoire', 28.0, 100),
('Flixotide', 'Respiratoire', 88.0, 60),

('Doliprane 500', 'Antalgique', 11.0, 220),
('Aspirine Cardio', 'Cardiovasculaire', 14.0, 180),

('Amlodipine 10mg', 'Cardiovasculaire', 48.0, 140),
('Ramipril 5mg', 'Cardiovasculaire', 52.0, 130),

('Metformin XR', 'Antidiabétique', 65.0, 120),
('Glucophage', 'Antidiabétique', 60.0, 150),

('Zyrtec', 'Antihistaminique', 22.0, 200),
('Clarityne', 'Antihistaminique', 24.0, 190),

('Smecta Sachet', 'Gastro-intestinal', 36.0, 170),
('Gaviscon Sachet', 'Gastro-intestinal', 52.0, 160),

('Augmentin Suspension', 'Antibiotique', 70.0, 60),
('Amoxicilline Sirop', 'Antibiotique', 25.0, 140),

('Doliprane Sirop', 'Antalgique', 14.0, 160),
('Efferalgan Sirop', 'Antalgique', 15.0, 150),

('Betadine Gel', 'Dermatologique', 18.0, 140),
('Fucidin Cream', 'Dermatologique', 42.0, 90),

('Omeprazole 20mg', 'Gastro-intestinal', 27.0, 200),
('Esomeprazole', 'Gastro-intestinal', 32.0, 180);

""")

conn.commit()
conn.close()

print("✔ Données ajoutées avec succès")


