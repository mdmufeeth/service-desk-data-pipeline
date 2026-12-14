USE service_desk_db;

-- 1. Total tickets
SELECT COUNT(*) AS total_tickets
FROM service_tickets;


-- 2. Tickets by category
SELECT category, COUNT(*) AS total_tickets
FROM service_tickets
GROUP BY category
ORDER BY total_tickets DESC;


-- 3. Tickets by urgency
SELECT urgency, COUNT(*) AS total_tickets
FROM service_tickets
GROUP BY urgency
ORDER BY urgency;