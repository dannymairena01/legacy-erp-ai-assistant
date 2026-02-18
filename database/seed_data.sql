-- Realistic ERP Seed Data
-- Generates 100+ customers, 50+ products, 500+ orders
-- Includes seasonal trends, regional variations, and anomalies

-- ============================================================================
-- CUSTOMERS DATA (120 customers across diverse industries)
-- ============================================================================

INSERT INTO customers (name, email, industry, created_at, total_lifetime_value) VALUES
-- Technology Sector (20 customers)
('TechCorp Solutions', 'contact@techcorp.com', 'Technology', '2023-01-15', 245000.00),
('Digital Innovations Inc', 'info@digitalinn.com', 'Technology', '2023-02-20', 189000.00),
('CloudSync Systems', 'sales@cloudsync.io', 'Technology', '2023-03-10', 312000.00),
('DataStream Analytics', 'hello@datastream.com', 'Technology', '2023-04-05', 156000.00),
('AI Dynamics', 'contact@aidynamics.ai', 'Technology', '2023-05-12', 278000.00),
('CyberShield Security', 'info@cybershield.com', 'Technology', '2023-06-18', 198000.00),
('Quantum Computing Labs', 'sales@quantumlabs.com', 'Technology', '2023-07-22', 425000.00),
('NeuralNet Systems', 'contact@neuralnet.io', 'Technology', '2023-08-30', 167000.00),
('BlockChain Ventures', 'info@blockchain.vc', 'Technology', '2023-09-14', 195000.00),
('IoT Innovations', 'sales@iotinnovations.com', 'Technology', '2023-10-05', 142000.00),
('RoboTech Industries', 'contact@robotech.com', 'Technology', '2023-11-11', 234000.00),
('VR Experiences Ltd', 'info@vrexperiences.com', 'Technology', '2023-12-01', 156000.00),
('DevOps Masters', 'sales@devopsmasters.io', 'Technology', '2024-01-08', 145000.00),
('MobileFirst Apps', 'contact@mobilefirst.app', 'Technology', '2024-02-14', 123000.00),
('EdgeComputing Co', 'info@edgecomputing.co', 'Technology', '2024-03-19', 187000.00),
('SecureNet Solutions', 'sales@securenet.com', 'Technology', '2024-04-25', 203000.00),
('BigData Corp', 'contact@bigdata.corp', 'Technology', '2024-05-30', 276000.00),
('APIGateway Systems', 'info@apigateway.io', 'Technology', '2024-06-15', 142000.00),
('MicroServices Inc', 'sales@microservices.com', 'Technology', '2024-07-20', 165000.00),
('TechStack Solutions', 'contact@techstack.dev', 'Technology', '2024-08-12', 134000.00),

-- Healthcare (15 customers)
('HealthPlus Medical', 'admin@healthplus.med', 'Healthcare', '2023-01-22', 198000.00),
('MediCare Systems', 'info@medicare-sys.com', 'Healthcare', '2023-03-15', 165000.00),
('WellBeing Clinics', 'contact@wellbeing.clinic', 'Healthcare', '2023-05-20', 143000.00),
('BioTech Pharma', 'sales@biotechpharma.com', 'Healthcare', '2023-07-08', 287000.00),
('Diagnostic Labs Pro', 'info@diagnosticlabs.pro', 'Healthcare', '2023-09-12', 176000.00),
('Surgical Instruments Co', 'contact@surgical-inst.com', 'Healthcare', '2023-11-18', 234000.00),
('TeleMedicine Network', 'sales@telemedicine.net', 'Healthcare', '2024-01-05', 156000.00),
('Pharma Distribution Inc', 'info@pharmadist.com', 'Healthcare', '2024-03-10', 298000.00),
('Medical Imaging Systems', 'contact@medimaging.com', 'Healthcare', '2024-05-15', 187000.00),
('HealthTech Innovations', 'sales@healthtech.io', 'Healthcare', '2024-07-22', 145000.00),
('Patient Care Solutions', 'info@patientcare.com', 'Healthcare', '2024-08-30', 132000.00),
('Clinical Research Labs', 'contact@clinicalres.com', 'Healthcare', '2024-09-14', 213000.00),
('Emergency Medical Supply', 'sales@emsupply.com', 'Healthcare', '2024-10-05', 167000.00),
('Wellness Programs Inc', 'info@wellnessprog.com', 'Healthcare', '2024-11-12', 124000.00),
('Healthcare Analytics', 'contact@healthanalytics.com', 'Healthcare', '2024-12-01', 178000.00),

-- Retail (20 customers)
('Global Retail Chain', 'procurement@globalretail.com', 'Retail', '2023-02-10', 456000.00),
('Fashion Forward Stores', 'orders@fashionforward.com', 'Retail', '2023-03-25', 234000.00),
('Electronics Emporium', 'buying@elecemporium.com', 'Retail', '2023-05-05', 387000.00),
('Home Decor Paradise', 'sales@homedecor.com', 'Retail', '2023-06-15', 198000.00),
('Sports Gear Unlimited', 'contact@sportsgear.com', 'Retail', '2023-07-20', 276000.00),
('Beauty & Cosmetics Inc', 'info@beautycosmetics.com', 'Retail', '2023-08-18', 167000.00),
('Furniture Gallery', 'orders@furnituregallery.com', 'Retail', '2023-09-22', 298000.00),
('Toy Kingdom', 'sales@toykingdom.com', 'Retail', '2023-10-14', 189000.00),
('Book Haven', 'contact@bookhaven.com', 'Retail', '2023-11-08', 134000.00),
('Garden Supply Center', 'info@gardensupply.com', 'Retail', '2023-12-12', 156000.00),
('Pet Paradise Store', 'sales@petparadise.store', 'Retail', '2024-01-18', 145000.00),
('Office Supplies Pro', 'orders@officesupplies.pro', 'Retail', '2024-02-22', 234000.00),
('Grocery Mart Network', 'info@grocerymart.net', 'Retail', '2024-03-28', 398000.00),
('Jewelry Boutique', 'contact@jewelryboutique.com', 'Retail', '2024-04-15', 276000.00),
('Shoe Palace', 'sales@shoepalace.com', 'Retail', '2024-05-20', 198000.00),
('Kitchen Essentials', 'info@kitchenessentials.com', 'Retail', '2024-06-25', 167000.00),
('Outdoor Adventure Gear', 'orders@outdooradventure.com', 'Retail', '2024-07-30', 234000.00),
('Baby Products Plus', 'contact@babyproducts.plus', 'Retail', '2024-08-14', 189000.00),
('Music Instruments Shop', 'sales@musicshop.com', 'Retail', '2024-09-19', 145000.00),
('Art Supplies Studio', 'info@artsupplies.studio', 'Retail', '2024-10-24', 123000.00),

-- Manufacturing (15 customers)
('Industrial Motors Inc', 'purchasing@indmotors.com', 'Manufacturing', '2023-01-30', 567000.00),
('Precision Parts Co', 'sales@precisionparts.co', 'Manufacturing', '2023-04-12', 423000.00),
('Steel Works Ltd', 'contact@steelworks.ltd', 'Manufacturing', '2023-06-20', 498000.00),
('Automotive Assembly', 'procurement@autoassembly.com', 'Manufacturing', '2023-08-15', 612000.00),
('Plastic Molding Systems', 'info@plasticmolding.com', 'Manufacturing', '2023-10-22', 356000.00),
('Electronics Manufacturing', 'sales@elecmanufacturing.com', 'Manufacturing', '2023-12-05', 445000.00),
('Textiles Factory', 'orders@textilesfactory.com', 'Manufacturing', '2024-02-10', 389000.00),
('Chemical Processing Inc', 'contact@chemprocessing.com', 'Manufacturing', '2024-04-18', 523000.00),
('Paper Mill Operations', 'info@papermill.ops', 'Manufacturing', '2024-06-22', 378000.00),
('Metal Fabrication Works', 'sales@metalfab.works', 'Manufacturing', '2024-08-05', 456000.00),
('Aerospace Components', 'procurement@aerocomponents.com', 'Manufacturing', '2024-09-20', 689000.00),
('Food Processing Plant', 'orders@foodprocessing.com', 'Manufacturing', '2024-10-15', 423000.00),
('Glass Manufacturing Co', 'contact@glassmanuf.co', 'Manufacturing', '2024-11-01', 345000.00),
('Rubber Products Inc', 'info@rubberproducts.com', 'Manufacturing', '2024-11-20', 298000.00),
('Packaging Solutions Ltd', 'sales@packagingsolutions.ltd', 'Manufacturing', '2024-12-08', 367000.00),

-- Finance (12 customers)
('Investment Bank Corp', 'it@investbank.corp', 'Finance', '2023-02-14', 289000.00),
('Insurance Solutions Inc', 'systems@insurance-sol.com', 'Finance', '2023-05-18', 234000.00),
('Credit Union Network', 'tech@creditunion.net', 'Finance', '2023-08-22', 198000.00),
('Wealth Management LLC', 'procurement@wealthmgmt.llc', 'Finance', '2023-11-10', 267000.00),
('FinTech Innovations', 'sales@fintech-inn.com', 'Finance', '2024-01-25', 156000.00),
('Mortgage Lending Corp', 'it@mortgagelending.corp', 'Finance', '2024-04-08', 213000.00),
('Payment Processing Inc', 'contact@paymentproc.com', 'Finance', '2024-06-14', 345000.00),
('Trading Platform Systems', 'info@tradingplatform.sys', 'Finance', '2024-08-20', 278000.00),
('Cryptocurrency Exchange', 'tech@cryptoexchange.io', 'Finance', '2024-09-28', 189000.00),
('Asset Management Group', 'procurement@assetmgmt.group', 'Finance', '2024-10-30', 256000.00),
('Accounting Software Co', 'sales@accountingsoft.co', 'Finance', '2024-11-18', 167000.00),
('Tax Services Network', 'contact@taxservices.net', 'Finance', '2024-12-05', 145000.00),

-- Education (10 customers)
('University System Office', 'purchasing@university.edu', 'Education', '2023-03-08', 234000.00),
('E-Learning Platform Inc', 'sales@elearning-platform.com', 'Education', '2023-06-12', 189000.00),
('Private School Network', 'procurement@privateschool.net', 'Education', '2023-09-18', 167000.00),
('Training Institute Corp', 'contact@traininginst.corp', 'Education', '2023-12-22', 145000.00),
('Educational Software Ltd', 'info@edusoftware.ltd', 'Education', '2024-03-15', 198000.00),
('Online Course Provider', 'sales@onlinecourse.com', 'Education', '2024-06-20', 176000.00),
('Research University Lab', 'procurement@researchuni.edu', 'Education', '2024-09-05', 234000.00),
('Student Management Systems', 'contact@studentmgmt.sys', 'Education', '2024-11-10', 156000.00),
('Library Automation Inc', 'info@libraryauto.com', 'Education', '2024-12-15', 123000.00),
('Campus Technology Services', 'sales@campustech.services', 'Education', '2024-12-28', 134000.00),

-- Hospitality (10 customers)
('Hotel Chain Management', 'purchasing@hotelchain.com', 'Hospitality', '2023-02-28', 345000.00),
('Restaurant Group Inc', 'procurement@restaurantgroup.com', 'Hospitality', '2023-06-05', 278000.00),
('Resort & Spa Operations', 'orders@resortspa.com', 'Hospitality', '2023-09-14', 298000.00),
('Catering Services Plus', 'contact@cateringservices.plus', 'Hospitality', '2023-12-20', 189000.00),
('Event Venues Network', 'info@eventvenues.net', 'Hospitality', '2024-03-22', 234000.00),
('Travel Agency Group', 'sales@travelagency.group', 'Hospitality', '2024-06-18', 198000.00),
('Cruise Line Operations', 'procurement@cruiseline.ops', 'Hospitality', '2024-08-25', 456000.00),
('Theme Park Management', 'orders@themepark.com', 'Hospitality', '2024-10-12', 398000.00),
('Casino Resort Corp', 'contact@casinoresort.corp', 'Hospitality', '2024-11-28', 423000.00),
('Conference Center Inc', 'info@conferencecenter.com', 'Hospitality', '2024-12-18', 234000.00),

-- Logistics & Transportation (8 customers)
('Shipping Logistics Corp', 'procurement@shiplogistics.corp', 'Logistics', '2023-03-20', 456000.00),
('Freight Forwarding Inc', 'sales@freightforward.com', 'Logistics', '2023-07-15', 389000.00),
('Warehousing Solutions', 'contact@warehouse-sol.com', 'Logistics', '2023-11-22', 334000.00),
('Supply Chain Systems', 'info@supplychain.sys', 'Logistics', '2024-02-18', 412000.00),
('Fleet Management Inc', 'procurement@fleetmgmt.com', 'Logistics', '2024-06-08', 298000.00),
('Distribution Network Ltd', 'sales@distribution.net', 'Logistics', '2024-09-15', 356000.00),
('Last Mile Delivery Co', 'contact@lastmile.co', 'Logistics', '2024-11-05', 267000.00),
('Cold Chain Logistics', 'info@coldchain.logistics', 'Logistics', '2024-12-20', 289000.00);

-- Add 10 more customers to reach 120 total
INSERT INTO customers (name, email, industry, created_at, total_lifetime_value) VALUES
('Energy Solutions Inc', 'contact@energysol.com', 'Energy', '2023-04-10', 498000.00),
('Renewable Power Corp', 'sales@renewpower.corp', 'Energy', '2023-08-15', 567000.00),
('Construction Management', 'procurement@constructmgmt.com', 'Construction', '2023-10-22', 445000.00),
('Real Estate Development', 'info@realestate-dev.com', 'Real Estate', '2024-01-12', 389000.00),
('Property Management Group', 'contact@propertymgmt.group', 'Real Estate', '2024-05-18', 334000.00),
('Legal Services Network', 'sales@legalservices.net', 'Legal', '2024-07-25', 234000.00),
('Consulting Firm LLC', 'info@consultingfirm.llc', 'Consulting', '2024-09-30', 298000.00),
('Marketing Agency Plus', 'contact@marketingagency.plus', 'Marketing', '2024-10-15', 267000.00),
('Media Production House', 'sales@mediaproduction.house', 'Media', '2024-11-22', 245000.00),
('Telecommunications Co', 'procurement@telecom.co', 'Telecommunications', '2024-12-12', 512000.00);

-- ============================================================================
-- PRODUCTS DATA (60 products across multiple categories)
-- ============================================================================

INSERT INTO products (name, category, price, cost, stock_quantity) VALUES
-- Software & Licenses (15 products)
('Enterprise CRM License', 'Software', 2999.99, 800.00, 250),
('Project Management Suite', 'Software', 1499.99, 400.00, 300),
('Database Management System', 'Software', 3999.99, 1200.00, 150),
('Cybersecurity Platform', 'Software', 4999.99, 1500.00, 100),
('Cloud Storage - 1TB', 'Software', 299.99, 80.00, 500),
('Video Conferencing Pro', 'Software', 899.99, 250.00, 400),
('Analytics Dashboard', 'Software', 1999.99, 550.00, 200),
('Email Marketing Tool', 'Software', 599.99, 180.00, 350),
('HR Management System', 'Software', 2499.99, 700.00, 180),
('Accounting Software Pro', 'Software', 1899.99, 520.00, 220),
('Inventory Management', 'Software', 1299.99, 350.00, 250),
('Customer Support Platform', 'Software', 1799.99, 480.00, 190),
('E-Commerce Platform', 'Software', 3499.99, 980.00, 120),
('CMS Enterprise', 'Software', 2199.99, 600.00, 210),
('API Management Tool', 'Software', 1699.99, 450.00, 230),

-- Hardware (15 products)
('Enterprise Server - Rack Mount', 'Hardware', 8999.99, 3500.00, 75),
('Network Router Pro', 'Hardware', 1299.99, 450.00, 150),
('Firewall Appliance', 'Hardware', 2499.99, 850.00, 100),
('Workstation Desktop', 'Hardware', 2199.99, 900.00, 200),
('Laptop - Business Class', 'Hardware', 1799.99, 750.00, 300),
('Monitor 27" 4K', 'Hardware', 599.99, 240.00, 400),
('Network Switch 48-Port', 'Hardware', 899.99, 320.00, 180),
('UPS Battery Backup 3000VA', 'Hardware', 799.99, 280.00, 220),
('External Hard Drive 4TB', 'Hardware', 199.99, 75.00, 500),
('Webcam HD Pro', 'Hardware', 149.99, 55.00, 450),
('Wireless Access Point', 'Hardware', 299.99, 110.00, 350),
('KVM Switch 8-Port', 'Hardware', 249.99, 90.00, 280),
('Docking Station Universal', 'Hardware', 179.99, 65.00, 400),
('Surge Protector Rack', 'Hardware', 89.99, 32.00, 600),
('Cable Management Kit', 'Hardware', 49.99, 18.00, 700),

-- Services & Support (10 products)
('Premium Support - Annual', 'Services', 4999.99, 1200.00, 999),
('Training Package - 10 Users', 'Services', 2499.99, 600.00, 999),
('Implementation Service', 'Services', 9999.99, 3000.00, 999),
('Consulting - 40 Hours', 'Services', 5999.99, 1800.00, 999),
('Managed Services - Monthly', 'Services', 1999.99, 550.00, 999),
('Security Audit', 'Services', 3499.99, 980.00, 999),
('Data Migration Service', 'Services', 6999.99, 2100.00, 999),
('Custom Development - 100 Hrs', 'Services', 14999.99, 4500.00, 999),
('24/7 Support Package', 'Services', 7999.99, 2400.00, 999),
('Performance Optimization', 'Services', 4499.99, 1350.00, 999),

-- Office Supplies (10 products)
('Office Chair Ergonomic', 'Office Supplies', 399.99, 150.00, 250),
('Standing Desk Electric', 'Office Supplies', 699.99, 260.00, 180),
('Conference Table 12-Person', 'Office Supplies', 1299.99, 480.00, 80),
('Whiteboard 6x4 Magnetic', 'Office Supplies', 249.99, 90.00, 200),
('Filing Cabinet 4-Drawer', 'Office Supplies', 299.99, 110.00, 150),
('Desk Lamp LED', 'Office Supplies', 79.99, 28.00, 400),
('Office Phone System', 'Office Supplies', 499.99, 180.00, 180),
('Printer Multi-Function', 'Office Supplies', 799.99, 290.00, 220),
('Shredder Industrial', 'Office Supplies', 599.99, 220.00, 140),
('Paper - Case of 10 Reams', 'Office Supplies', 59.99, 22.00, 600),

-- Accessories (10 products)
('USB-C Hub 7-Port', 'Accessories', 79.99, 28.00, 500),
('Wireless Keyboard & Mouse', 'Accessories', 99.99, 36.00, 450),
('Laptop Bag Professional', 'Accessories', 89.99, 32.00, 380),
('Monitor Arm Adjustable', 'Accessories', 149.99, 54.00, 300),
('Headset with Microphone', 'Accessories', 129.99, 46.00, 420),
('Privacy Screen 15.6"', 'Accessories', 49.99, 18.00, 350),
('Laptop Stand Aluminum', 'Accessories', 59.99, 21.00, 400),
('Cable Organizer Set', 'Accessories', 29.99, 11.00, 550),
('Mouse Pad Extended', 'Accessories', 24.99, 9.00, 600),
('Desk Organizer Premium', 'Accessories', 39.99, 14.00, 480);

-- ============================================================================
-- ORDERS DATA (600+ orders with seasonal patterns)
-- ============================================================================
-- Note: This generates orders from Jan 2023 to Dec 2024
-- Q4 (Oct-Dec) has highest volume (30% more than average)
-- Regional distribution: East 30%, West 25%, North 20%, South 15%, Central 10%

-- Q1 2023 (70 orders)
INSERT INTO orders (customer_id, order_date, status, total_amount, region) 
SELECT 
    (random() * 119 + 1)::int,
    ('2023-01-01'::date + (random() * 89)::int),
    CASE WHEN random() < 0.85 THEN 'delivered' 
         WHEN random() < 0.95 THEN 'shipped' 
         ELSE 'cancelled' END,
    (random() * 45000 + 5000)::numeric(12,2),
    CASE WHEN random() < 0.30 THEN 'East'
         WHEN random() < 0.55 THEN 'West'
         WHEN random() < 0.75 THEN 'North'
         WHEN random() < 0.90 THEN 'South'
         ELSE 'Central' END
FROM generate_series(1, 70);

-- Q2 2023 (75 orders)
INSERT INTO orders (customer_id, order_date, status, total_amount, region) 
SELECT 
    (random() * 119 + 1)::int,
    ('2023-04-01'::date + (random() * 90)::int),
    CASE WHEN random() < 0.85 THEN 'delivered' 
         WHEN random() < 0.95 THEN 'shipped' 
         ELSE 'cancelled' END,
    (random() * 45000 + 5000)::numeric(12,2),
    CASE WHEN random() < 0.30 THEN 'East'
         WHEN random() < 0.55 THEN 'West'
         WHEN random() < 0.75 THEN 'North'
         WHEN random() < 0.90 THEN 'South'
         ELSE 'Central' END
FROM generate_series(1, 75);

-- Q3 2023 (80 orders)
INSERT INTO orders (customer_id, order_date, status, total_amount, region) 
SELECT 
    (random() * 119 + 1)::int,
    ('2023-07-01'::date + (random() * 92)::int),
    CASE WHEN random() < 0.85 THEN 'delivered' 
         WHEN random() < 0.95 THEN 'shipped' 
         ELSE 'cancelled' END,
    (random() * 45000 + 5000)::numeric(12,2),
    CASE WHEN random() < 0.30 THEN 'East'
         WHEN random() < 0.55 THEN 'West'
         WHEN random() < 0.75 THEN 'North'
         WHEN random() < 0.90 THEN 'South'
         ELSE 'Central' END
FROM generate_series(1, 80);

-- Q4 2023 (110 orders - 30% spike)
INSERT INTO orders (customer_id, order_date, status, total_amount, region) 
SELECT 
    (random() * 119 + 1)::int,
    ('2023-10-01'::date + (random() * 92)::int),
    CASE WHEN random() < 0.85 THEN 'delivered' 
         WHEN random() < 0.95 THEN 'shipped' 
         ELSE 'cancelled' END,
    (random() * 50000 + 8000)::numeric(12,2),  -- Higher amounts in Q4
    CASE WHEN random() < 0.30 THEN 'East'
         WHEN random() < 0.55 THEN 'West'
         WHEN random() < 0.75 THEN 'North'
         WHEN random() < 0.90 THEN 'South'
         ELSE 'Central' END
FROM generate_series(1, 110);

-- Q1 2024 (75 orders)
INSERT INTO orders (customer_id, order_date, status, total_amount, region) 
SELECT 
    (random() * 119 + 1)::int,
    ('2024-01-01'::date + (random() * 91)::int),
    CASE WHEN random() < 0.82 THEN 'delivered' 
         WHEN random() < 0.94 THEN 'shipped' 
         ELSE 'processing' END,
    (random() * 45000 + 5000)::numeric(12,2),
    CASE WHEN random() < 0.30 THEN 'East'
         WHEN random() < 0.55 THEN 'West'
         WHEN random() < 0.75 THEN 'North'
         WHEN random() < 0.90 THEN 'South'
         ELSE 'Central' END
FROM generate_series(1, 75);

-- Q2 2024 (82 orders)
INSERT INTO orders (customer_id, order_date, status, total_amount, region) 
SELECT 
    (random() * 119 + 1)::int,
    ('2024-04-01'::date + (random() * 91)::int),
    CASE WHEN random() < 0.80 THEN 'delivered' 
         WHEN random() < 0.92 THEN 'shipped' 
         ELSE 'processing' END,
    (random() * 45000 + 5000)::numeric(12,2),
    CASE WHEN random() < 0.30 THEN 'East'
         WHEN random() < 0.55 THEN 'West'
         WHEN random() < 0.75 THEN 'North'
         WHEN random() < 0.90 THEN 'South'
         ELSE 'Central' END
FROM generate_series(1, 82);

-- Q3 2024 (88 orders)
INSERT INTO orders (customer_id, order_date, status, total_amount, region) 
SELECT 
    (random() * 119 + 1)::int,
    ('2024-07-01'::date + (random() * 92)::int),
    CASE WHEN random() < 0.78 THEN 'delivered' 
         WHEN random() < 0.90 THEN 'shipped' 
         ELSE 'processing' END,
    (random() * 45000 + 5000)::numeric(12,2),
    CASE WHEN random() < 0.30 THEN 'East'
         WHEN random() < 0.55 THEN 'West'
         WHEN random() < 0.75 THEN 'North'
         WHEN random() < 0.90 THEN 'South'
         ELSE 'Central' END
FROM generate_series(1, 88);

-- Q4 2024 (120 orders - 30% spike, many still processing)
INSERT INTO orders (customer_id, order_date, status, total_amount, region) 
SELECT 
    (random() * 119 + 1)::int,
    ('2024-10-01'::date + (random() * 92)::int),
    CASE WHEN random() < 0.60 THEN 'delivered' 
         WHEN random() < 0.80 THEN 'shipped' 
         WHEN random() < 0.95 THEN 'processing'
         ELSE 'pending' END,
    (random() * 55000 + 10000)::numeric(12,2),  -- Higher amounts in Q4
    CASE WHEN random() < 0.30 THEN 'East'
         WHEN random() < 0.55 THEN 'West'
         WHEN random() < 0.75 THEN 'North'
         WHEN random() < 0.90 THEN 'South'
         ELSE 'Central' END
FROM generate_series(1, 120);

-- ============================================================================
-- ORDER ITEMS DATA (1-5 items per order)
-- ============================================================================

INSERT INTO order_items (order_id, product_id, quantity, unit_price)
SELECT 
    o.id,
    (random() * 59 + 1)::int,
    (random() * 10 + 1)::int,
    p.price
FROM orders o
CROSS JOIN LATERAL (
    SELECT id, price 
    FROM products 
    WHERE id = (random() * 59 + 1)::int 
    LIMIT 1
) p;

-- Add additional items to some orders (60% of orders have 2+ items)
INSERT INTO order_items (order_id, product_id, quantity, unit_price)
SELECT 
    o.id,
    (random() * 59 + 1)::int,
    (random() * 5 + 1)::int,
    p.price
FROM orders o
CROSS JOIN LATERAL (
    SELECT id, price 
    FROM products 
    WHERE id = (random() * 59 + 1)::int 
    LIMIT 1
) p
WHERE random() < 0.6;

-- Add third item to some orders (30% of orders have 3+ items)
INSERT INTO order_items (order_id, product_id, quantity, unit_price)
SELECT 
    o.id,
    (random() * 59 + 1)::int,
    (random() * 3 + 1)::int,
    p.price
FROM orders o
CROSS JOIN LATERAL (
    SELECT id, price 
    FROM products 
    WHERE id = (random() * 59 + 1)::int 
    LIMIT 1
) p
WHERE random() < 0.3;

-- ============================================================================
-- INVOICES DATA (One invoice per order)
-- ============================================================================

INSERT INTO invoices (order_id, invoice_date, due_date, paid_date, amount, status)
SELECT 
    id,
    order_date,
    order_date + INTERVAL '30 days',
    CASE 
        WHEN status = 'delivered' AND random() < 0.85 
            THEN order_date + (random() * 40)::int * INTERVAL '1 day'
        WHEN status = 'shipped' AND random() < 0.40 
            THEN order_date + (random() * 25)::int * INTERVAL '1 day'
        ELSE NULL
    END,
    total_amount,
    CASE 
        WHEN status = 'cancelled' THEN 'cancelled'
        WHEN status = 'delivered' AND random() < 0.85 THEN 'paid'
        WHEN order_date + INTERVAL '30 days' < CURRENT_DATE AND random() < 0.12 THEN 'overdue'
        ELSE 'pending'
    END
FROM orders;

-- ============================================================================
-- ANOMALIES FOR INTERESTING PATTERNS
-- ============================================================================

-- Sudden inventory drop for specific products (simulating supply chain issue)
UPDATE products 
SET stock_quantity = (random() * 20)::int 
WHERE category = 'Hardware' 
  AND id IN (SELECT id FROM products WHERE category = 'Hardware' ORDER BY random() LIMIT 3);

-- Customer churn simulation (no orders in last 6 months)
-- These customers had good LTV but stopped ordering
UPDATE customers 
SET total_lifetime_value = total_lifetime_value * 1.2
WHERE id IN (
    SELECT c.id 
    FROM customers c 
    LEFT JOIN orders o ON c.id = o.customer_id AND o.order_date > '2024-06-01'
    WHERE o.id IS NULL 
      AND c.created_at < '2024-01-01'
    LIMIT 8
);

-- Create some seriously overdue invoices
UPDATE invoices 
SET status = 'overdue',
    due_date = CURRENT_DATE - (random() * 120 + 60)::int
WHERE id IN (
    SELECT id FROM invoices 
    WHERE status = 'pending' 
    ORDER BY random() 
    LIMIT 15
);

-- Update customer lifetime values based on actual order totals
UPDATE customers c
SET total_lifetime_value = COALESCE((
    SELECT SUM(o.total_amount)
    FROM orders o
    WHERE o.customer_id = c.id
      AND o.status != 'cancelled'
), 0);

-- ============================================================================
-- VERIFICATION QUERIES
-- ============================================================================

-- Check row counts
DO $$
BEGIN
    RAISE NOTICE 'Total Customers: %', (SELECT COUNT(*) FROM customers);
    RAISE NOTICE 'Total Products: %', (SELECT COUNT(*) FROM products);
    RAISE NOTICE 'Total Orders: %', (SELECT COUNT(*) FROM orders);
    RAISE NOTICE 'Total Order Items: %', (SELECT COUNT(*) FROM order_items);
    RAISE NOTICE 'Total Invoices: %', (SELECT COUNT(*) FROM invoices);
    RAISE NOTICE 'Overdue Invoices: %', (SELECT COUNT(*) FROM invoices WHERE status = 'overdue');
END $$;
