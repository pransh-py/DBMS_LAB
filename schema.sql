-- ============================================================
-- Student Event Registration and Management System
-- SQL Schema (DDL) - Table Creation
-- ============================================================

CREATE TABLE student (
    student_id      INT PRIMARY KEY AUTO_INCREMENT,
    name            VARCHAR(100) NOT NULL,
    email           VARCHAR(100) NOT NULL,
    phone           VARCHAR(15) NOT NULL,
    department      VARCHAR(50) NOT NULL,
    year            INT NOT NULL
);

CREATE TABLE organizer (
    organizer_id    INT PRIMARY KEY AUTO_INCREMENT,
    organizer_name  VARCHAR(100) NOT NULL,
    phone           VARCHAR(15),
    email           VARCHAR(100)
);

CREATE TABLE event_category (
    category_id     INT PRIMARY KEY AUTO_INCREMENT,
    category_name   VARCHAR(50) NOT NULL
);

CREATE TABLE event (
    event_id        INT PRIMARY KEY AUTO_INCREMENT,
    event_name      VARCHAR(100) NOT NULL,
    event_date      DATE NOT NULL,
    venue           VARCHAR(100) NOT NULL,
    event_fee       DECIMAL(8,2) NOT NULL,
    category_id     INT,
    organizer_id    INT,
    CONSTRAINT fk_event_category
        FOREIGN KEY (category_id) REFERENCES event_category(category_id)
        ON DELETE SET NULL,
    CONSTRAINT fk_event_organizer
        FOREIGN KEY (organizer_id) REFERENCES organizer(organizer_id)
        ON DELETE SET NULL
);

CREATE TABLE registration (
    registration_id     INT PRIMARY KEY AUTO_INCREMENT,
    registration_date   DATE NOT NULL,
    status              VARCHAR(20) NOT NULL,
    student_id          INT NOT NULL,
    event_id            INT NOT NULL,
    CONSTRAINT fk_reg_student
        FOREIGN KEY (student_id) REFERENCES student(student_id)
        ON DELETE CASCADE,
    CONSTRAINT fk_reg_event
        FOREIGN KEY (event_id) REFERENCES event(event_id)
        ON DELETE CASCADE
);

CREATE TABLE attendance (
    attendance_id       INT PRIMARY KEY AUTO_INCREMENT,
    attendance_status   VARCHAR(10) NOT NULL,
    registration_id     INT NOT NULL UNIQUE,
    CONSTRAINT fk_att_registration
        FOREIGN KEY (registration_id) REFERENCES registration(registration_id)
        ON DELETE CASCADE
);

CREATE TABLE payment (
    payment_id      INT PRIMARY KEY AUTO_INCREMENT,
    payment_date    DATE NOT NULL,
    amount          DECIMAL(8,2) NOT NULL,
    payment_mode    VARCHAR(20) NOT NULL,
    registration_id INT NOT NULL UNIQUE,
    CONSTRAINT fk_pay_registration
        FOREIGN KEY (registration_id) REFERENCES registration(registration_id)
        ON DELETE CASCADE
);

CREATE TABLE certificate (
    certificate_id  INT PRIMARY KEY AUTO_INCREMENT,
    issue_date      DATE NOT NULL,
    student_id      INT NOT NULL,
    event_id        INT NOT NULL,
    CONSTRAINT fk_cert_student
        FOREIGN KEY (student_id) REFERENCES student(student_id)
        ON DELETE CASCADE,
    CONSTRAINT fk_cert_event
        FOREIGN KEY (event_id) REFERENCES event(event_id)
        ON DELETE CASCADE
);


-- ============================================================
-- Sample Data (DML) - INSERT Statements
-- ============================================================

-- Students
INSERT INTO student (name, email, phone, department, year) VALUES ('Arun Kumar', 'arun.k@vit.ac.in', '9000000001', 'CSE', 2);
INSERT INTO student (name, email, phone, department, year) VALUES ('Meena Lakshmi', 'meena.l@vit.ac.in', '9000000002', 'ECE', 3);
INSERT INTO student (name, email, phone, department, year) VALUES ('Vikram Rao', 'vikram.r@vit.ac.in', '9000000003', 'CSE', 2);
INSERT INTO student (name, email, phone, department, year) VALUES ('Sneha Iyer', 'sneha.i@vit.ac.in', '9000000004', 'IT', 1);
INSERT INTO student (name, email, phone, department, year) VALUES ('Rahul Mehta', 'rahul.m@vit.ac.in', '9000000005', 'MECH', 4);
INSERT INTO student (name, email, phone, department, year) VALUES ('Priya Singh', 'priya.s@vit.ac.in', '9000000006', 'CSE', 3);
INSERT INTO student (name, email, phone, department, year) VALUES ('Karan Shah', 'karan.sh@vit.ac.in', '9000000007', 'EEE', 2);
INSERT INTO student (name, email, phone, department, year) VALUES ('Ananya Das', 'ananya.d@vit.ac.in', '9000000008', 'IT', 1);
INSERT INTO student (name, email, phone, department, year) VALUES ('Rohit Verma', 'rohit.v@vit.ac.in', '9000000009', 'CSE', 3);
INSERT INTO student (name, email, phone, department, year) VALUES ('Divya Nair', 'divya.n@vit.ac.in', '9000000010', 'ECE', 2);

-- Organizers
INSERT INTO organizer (organizer_name, phone, email) VALUES ('Tech Club', '9111111001', 'techclub@vit.ac.in');
INSERT INTO organizer (organizer_name, phone, email) VALUES ('Cultural Committee', '9111111002', 'cultural@vit.ac.in');
INSERT INTO organizer (organizer_name, phone, email) VALUES ('Sports Council', '9111111003', 'sports@vit.ac.in');
INSERT INTO organizer (organizer_name, phone, email) VALUES ('IEEE Student Branch', '9111111004', 'ieee@vit.ac.in');
INSERT INTO organizer (organizer_name, phone, email) VALUES ('ACM Chapter', '9111111005', 'acm@vit.ac.in');
INSERT INTO organizer (organizer_name, phone, email) VALUES ('Entrepreneurship Cell', '9111111006', 'ecell@vit.ac.in');
INSERT INTO organizer (organizer_name, phone, email) VALUES ('Coding Club', '9111111007', 'codingclub@vit.ac.in');
INSERT INTO organizer (organizer_name, phone, email) VALUES ('Music Society', '9111111008', 'music@vit.ac.in');
INSERT INTO organizer (organizer_name, phone, email) VALUES ('Drama Club', '9111111009', 'drama@vit.ac.in');
INSERT INTO organizer (organizer_name, phone, email) VALUES ('Robotics Club', '9111111010', 'robotics@vit.ac.in');

-- Event Categories
INSERT INTO event_category (category_name) VALUES ('Technical');
INSERT INTO event_category (category_name) VALUES ('Cultural');
INSERT INTO event_category (category_name) VALUES ('Sports');
INSERT INTO event_category (category_name) VALUES ('Workshop');

-- Events
INSERT INTO event (event_name, event_date, venue, event_fee, category_id, organizer_id) VALUES ('Hackathon 2026', '2026-03-15', 'Anna Auditorium', 200.00, 1, 1);
INSERT INTO event (event_name, event_date, venue, event_fee, category_id, organizer_id) VALUES ('Cultural Fest', '2026-03-20', 'Main Ground', 0.00, 2, 2);
INSERT INTO event (event_name, event_date, venue, event_fee, category_id, organizer_id) VALUES ('Cricket Tournament', '2026-03-22', 'Sports Complex', 150.00, 3, 3);
INSERT INTO event (event_name, event_date, venue, event_fee, category_id, organizer_id) VALUES ('AI/ML Workshop', '2026-04-01', 'SJT Seminar Hall', 300.00, 4, 4);
INSERT INTO event (event_name, event_date, venue, event_fee, category_id, organizer_id) VALUES ('Code Sprint', '2026-04-05', 'TT Lab 1', 100.00, 1, 5);
INSERT INTO event (event_name, event_date, venue, event_fee, category_id, organizer_id) VALUES ('Startup Pitch', '2026-04-10', 'GDN Auditorium', 0.00, 4, 6);
INSERT INTO event (event_name, event_date, venue, event_fee, category_id, organizer_id) VALUES ('Web Dev Bootcamp', '2026-04-12', 'TT Lab 3', 250.00, 4, 7);
INSERT INTO event (event_name, event_date, venue, event_fee, category_id, organizer_id) VALUES ('Music Night', '2026-04-15', 'Open Air Theatre', 50.00, 2, 8);
INSERT INTO event (event_name, event_date, venue, event_fee, category_id, organizer_id) VALUES ('Drama Festival', '2026-04-18', 'Anna Auditorium', 75.00, 2, 9);
INSERT INTO event (event_name, event_date, venue, event_fee, category_id, organizer_id) VALUES ('Robo Wars', '2026-04-20', 'Tech Park', 500.00, 1, 10);

-- Registrations
INSERT INTO registration (registration_date, status, student_id, event_id) VALUES ('2026-03-10', 'Confirmed', 1, 1);
INSERT INTO registration (registration_date, status, student_id, event_id) VALUES ('2026-03-11', 'Confirmed', 2, 2);
INSERT INTO registration (registration_date, status, student_id, event_id) VALUES ('2026-03-12', 'Confirmed', 3, 3);
INSERT INTO registration (registration_date, status, student_id, event_id) VALUES ('2026-03-13', 'Confirmed', 4, 4);
INSERT INTO registration (registration_date, status, student_id, event_id) VALUES ('2026-03-14', 'Confirmed', 5, 5);
INSERT INTO registration (registration_date, status, student_id, event_id) VALUES ('2026-03-15', 'Pending', 6, 6);
INSERT INTO registration (registration_date, status, student_id, event_id) VALUES ('2026-03-16', 'Confirmed', 7, 7);
INSERT INTO registration (registration_date, status, student_id, event_id) VALUES ('2026-03-17', 'Cancelled', 8, 8);
INSERT INTO registration (registration_date, status, student_id, event_id) VALUES ('2026-03-18', 'Confirmed', 9, 9);
INSERT INTO registration (registration_date, status, student_id, event_id) VALUES ('2026-03-19', 'Confirmed', 10, 10);

-- Attendance
INSERT INTO attendance (attendance_status, registration_id) VALUES ('Present', 1);
INSERT INTO attendance (attendance_status, registration_id) VALUES ('Present', 2);
INSERT INTO attendance (attendance_status, registration_id) VALUES ('Absent', 3);
INSERT INTO attendance (attendance_status, registration_id) VALUES ('Present', 4);
INSERT INTO attendance (attendance_status, registration_id) VALUES ('Present', 5);
INSERT INTO attendance (attendance_status, registration_id) VALUES ('Absent', 6);
INSERT INTO attendance (attendance_status, registration_id) VALUES ('Present', 7);
INSERT INTO attendance (attendance_status, registration_id) VALUES ('Absent', 8);
INSERT INTO attendance (attendance_status, registration_id) VALUES ('Present', 9);
INSERT INTO attendance (attendance_status, registration_id) VALUES ('Present', 10);

-- Payments
INSERT INTO payment (payment_date, amount, payment_mode, registration_id) VALUES ('2026-03-10', 200.00, 'Online', 1);
INSERT INTO payment (payment_date, amount, payment_mode, registration_id) VALUES ('2026-03-12', 150.00, 'Cash', 3);
INSERT INTO payment (payment_date, amount, payment_mode, registration_id) VALUES ('2026-03-13', 300.00, 'Online', 4);
INSERT INTO payment (payment_date, amount, payment_mode, registration_id) VALUES ('2026-03-14', 100.00, 'Online', 5);
INSERT INTO payment (payment_date, amount, payment_mode, registration_id) VALUES ('2026-03-16', 250.00, 'Cash', 7);
INSERT INTO payment (payment_date, amount, payment_mode, registration_id) VALUES ('2026-03-17', 50.00, 'Online', 8);
INSERT INTO payment (payment_date, amount, payment_mode, registration_id) VALUES ('2026-03-18', 75.00, 'Online', 9);
INSERT INTO payment (payment_date, amount, payment_mode, registration_id) VALUES ('2026-03-19', 500.00, 'Cash', 10);

-- Certificates
INSERT INTO certificate (issue_date, student_id, event_id) VALUES ('2026-03-16', 1, 1);
INSERT INTO certificate (issue_date, student_id, event_id) VALUES ('2026-03-21', 2, 2);
INSERT INTO certificate (issue_date, student_id, event_id) VALUES ('2026-04-02', 4, 4);
INSERT INTO certificate (issue_date, student_id, event_id) VALUES ('2026-04-06', 5, 5);
INSERT INTO certificate (issue_date, student_id, event_id) VALUES ('2026-04-13', 7, 7);
INSERT INTO certificate (issue_date, student_id, event_id) VALUES ('2026-04-19', 9, 9);
INSERT INTO certificate (issue_date, student_id, event_id) VALUES ('2026-04-21', 10, 10);
