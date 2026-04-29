CREATE TABLE company_a_contacts (
    id SERIAL PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL,
    phone VARCHAR(50),
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW()
);

CREATE TABLE company_b_contacts (
    id SERIAL PRIMARY KEY,
    full_name VARCHAR(255) NOT NULL,
    email_address VARCHAR(255) NOT NULL,
    mobile_number VARCHAR(50),
    signup_date TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    status VARCHAR(50) NOT NULL DEFAULT 'active'
);

INSERT INTO company_a_contacts (first_name, last_name, email, phone, created_at) VALUES
('Anna', 'Schmidt', 'anna.schmidt@firma-a.de', '+49 30 11111111', '2024-01-15 09:12:00+01'),
('Ben', 'Mueller', 'ben.mueller@firma-a.de', '+49 30 22222222', '2024-02-03 14:45:00+01'),
('Clara', 'Weber', 'clara.weber@firma-a.de', NULL, '2024-02-20 11:00:00+01'),
('David', 'Fischer', 'david.fischer@firma-a.de', '+49 89 33333333', '2024-03-01 08:30:00+01'),
('Elena', 'Becker', 'elena.becker@firma-a.de', '+49 40 44444444', '2024-03-18 16:20:00+01'),
('Felix', 'Wagner', 'felix.wagner@firma-a.de', '+49 221 55555555', '2024-04-02 10:05:00+01'),
('Greta', 'Hoffmann', 'greta.hoffmann@firma-a.de', NULL, '2024-04-22 13:40:00+01'),
('Henrik', 'Schulz', 'henrik.schulz@firma-a.de', '+49 711 66666666', '2024-05-10 07:55:00+01'),
('Ina', 'Koch', 'ina.koch@firma-a.de', '+49 351 77777777', '2024-05-28 12:15:00+01'),
('Jonas', 'Richter', 'jonas.richter@firma-a.de', '+49 621 88888888', '2024-06-05 17:00:00+01');

INSERT INTO company_b_contacts (full_name, email_address, mobile_number, signup_date, status) VALUES
('Priya Sharma', 'priya.sharma@firma-b.in', '+91 98765 43210', '2024-01-10 08:00:00+05:30', 'active'),
('Marc Dupont', 'marc.dupont@firma-b.fr', '+33 6 12 34 56 78', '2024-01-22 15:30:00+01', 'active'),
('Sofia Rossi', 'sofia.rossi@firma-b.it', '+39 320 1234567', '2024-02-14 12:00:00+01', 'inactive'),
('James O''Neil', 'j.oneil@firma-b.ie', '+353 87 1234567', '2024-03-05 09:45:00+00', 'active'),
('Yuki Tanaka', 'y.tanaka@firma-b.jp', '+81 90 1234 5678', '2024-03-29 18:20:00+09', 'active'),
('Oliver Grant', 'oliver.grant@firma-b.co.uk', '+44 7700 900123', '2024-04-11 11:11:00+01', 'pending'),
('Maria Lopez', 'maria.lopez@firma-b.es', '+34 612 345678', '2024-04-25 10:00:00+02', 'active'),
('Chen Wei', 'chen.wei@firma-b.cn', '+86 138 0013 8000', '2024-05-07 06:30:00+08', 'active'),
('Nina Andersson', 'nina.andersson@firma-b.se', '+46 70 123 45 67', '2024-05-19 14:50:00+02', 'inactive'),
('Alex Novak', 'alex.novak@firma-b.cz', '+420 601 234567', '2024-06-01 13:13:00+02', 'active');
