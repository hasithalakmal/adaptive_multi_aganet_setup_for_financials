-- Runs first (00_ prefix). Creates the MySQL user, esu_financial_db,
-- and grants all permissions to the app user across all ESU databases.

CREATE DATABASE IF NOT EXISTS `esu_financial_db`
  DEFAULT CHARACTER SET utf8mb4
  DEFAULT COLLATE utf8mb4_0900_ai_ci;

CREATE USER IF NOT EXISTS 'esu_user'@'%' IDENTIFIED BY 'esu_pass';

GRANT ALL PRIVILEGES ON `esu_file_manager_db`.* TO 'esu_user'@'%';
GRANT ALL PRIVILEGES ON `esu_data_processor_db`.* TO 'esu_user'@'%';
GRANT ALL PRIVILEGES ON `esu_validation_db`.* TO 'esu_user'@'%';
GRANT ALL PRIVILEGES ON `esu_transformation_db`.* TO 'esu_user'@'%';
GRANT ALL PRIVILEGES ON `esu_financial_db`.* TO 'esu_user'@'%';

FLUSH PRIVILEGES;
