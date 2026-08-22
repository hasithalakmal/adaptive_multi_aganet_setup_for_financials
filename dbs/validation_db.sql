CREATE DATABASE  IF NOT EXISTS `esu_validation_db` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;
USE `esu_validation_db`;
-- MySQL dump 10.13  Distrib 8.0.38, for macos14 (arm64)
--
-- Host: 127.0.0.1    Database: esu_validation_db
-- ------------------------------------------------------
-- Server version	8.4.1

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `method_params`
--

DROP TABLE IF EXISTS `method_params`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `method_params` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) NOT NULL,
  `data_type` enum('INT','DECIMAL','TEXT','BOOLEAN','DATA_FRAME') NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `method_params`
--

LOCK TABLES `method_params` WRITE;
/*!40000 ALTER TABLE `method_params` DISABLE KEYS */;
/*!40000 ALTER TABLE `method_params` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `rule_inputs`
--

DROP TABLE IF EXISTS `rule_inputs`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `rule_inputs` (
  `rule_id` int NOT NULL,
  `input_param_id` int NOT NULL,
  `is_required` tinyint NOT NULL DEFAULT '1',
  `index_number` int NOT NULL DEFAULT '0',
  PRIMARY KEY (`rule_id`,`input_param_id`,`is_required`),
  UNIQUE KEY `uk_input_index` (`input_param_id`,`rule_id`,`index_number`) USING BTREE,
  KEY `fk_input_param_id_idx` (`input_param_id`),
  CONSTRAINT `fk_input_param_id` FOREIGN KEY (`input_param_id`) REFERENCES `method_params` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `fk_rule_id` FOREIGN KEY (`rule_id`) REFERENCES `rules` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `rule_inputs`
--

LOCK TABLES `rule_inputs` WRITE;
/*!40000 ALTER TABLE `rule_inputs` DISABLE KEYS */;
/*!40000 ALTER TABLE `rule_inputs` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `rules`
--

DROP TABLE IF EXISTS `rules`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `rules` (
  `id` int NOT NULL AUTO_INCREMENT,
  `rule_key` varchar(500) NOT NULL,
  `rule_descrtiption` text,
  `rule_file_path` varchar(2000) NOT NULL,
  `type` enum('SINGLE_FIELD','MULTI_FIELD','MULTI_RAW') NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `rule_key_UNIQUE` (`rule_key`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `rules`
--

LOCK TABLES `rules` WRITE;
/*!40000 ALTER TABLE `rules` DISABLE KEYS */;
INSERT INTO `rules` (`id`, `rule_key`, `rule_descrtiption`, `rule_file_path`, `type`) VALUES
(1,  'not_null_check',       'Fails if the value is null, empty, NaN, or a blank string.',                                '/app/rule_scripts/not_null_check.py',       'SINGLE_FIELD'),
(2,  'non_negative_check',   'Fails if the numeric value is less than zero.',                                             '/app/rule_scripts/non_negative_check.py',   'SINGLE_FIELD'),
(3,  'positive_number_check','Fails if the numeric value is zero or negative (strictly positive required).',              '/app/rule_scripts/positive_number_check.py','SINGLE_FIELD'),
(4,  'numeric_format_check', 'Fails if the value cannot be parsed as a number (supports comma-formatted numbers).',       '/app/rule_scripts/numeric_format_check.py', 'SINGLE_FIELD'),
(5,  'date_format_check',    'Fails if the value does not match a recognised date format (YYYY-MM-DD, DD/MM/YYYY etc.).', '/app/rule_scripts/date_format_check.py',    'SINGLE_FIELD'),
(6,  'email_format_check',   'Fails if the value is not a valid email address format.',                                   '/app/rule_scripts/email_format_check.py',   'SINGLE_FIELD'),
(7,  'min_length_check',     'Fails if the string length is less than the specified minimum (args: value, min_length).',  '/app/rule_scripts/min_length_check.py',     'MULTI_FIELD'),
(8,  'range_check',          'Fails if the numeric value is outside [min, max] (args: value, min, max).',                '/app/rule_scripts/range_check.py',          'MULTI_FIELD'),
(9,  'sum_equals_check',     'Fails if field_a + field_b ≠ field_c within ±0.01 tolerance (args: a, b, c).',            '/app/rule_scripts/sum_equals_check.py',     'MULTI_FIELD'),
(10, 'ratio_check',          'Fails if field_a / field_b ≠ expected_ratio within 1% tolerance (args: a, b, ratio).',    '/app/rule_scripts/ratio_check.py',          'MULTI_FIELD');
/*!40000 ALTER TABLE `rules` ENABLE KEYS */;
UNLOCK TABLES;

LOCK TABLES `method_params` WRITE;
/*!40000 ALTER TABLE `method_params` DISABLE KEYS */;
INSERT INTO `method_params` (`id`, `name`, `data_type`) VALUES
(1,  'text_value',    'TEXT'),
(2,  'decimal_value', 'DECIMAL'),
(3,  'decimal_a',     'DECIMAL'),
(4,  'decimal_b',     'DECIMAL'),
(5,  'decimal_c',     'DECIMAL'),
(6,  'int_min_length','INT'),
(7,  'decimal_min',   'DECIMAL'),
(8,  'decimal_max',   'DECIMAL'),
(9,  'decimal_ratio', 'DECIMAL');
/*!40000 ALTER TABLE `method_params` ENABLE KEYS */;
UNLOCK TABLES;

LOCK TABLES `rule_inputs` WRITE;
/*!40000 ALTER TABLE `rule_inputs` DISABLE KEYS */;
-- SINGLE_FIELD rules: one text or decimal input each
INSERT INTO `rule_inputs` (`rule_id`, `input_param_id`, `is_required`, `index_number`) VALUES
(1,  1, 1, 0),   -- not_null_check:        text_value
(2,  2, 1, 0),   -- non_negative_check:    decimal_value
(3,  2, 1, 0),   -- positive_number_check: decimal_value
(4,  1, 1, 0),   -- numeric_format_check:  text_value
(5,  1, 1, 0),   -- date_format_check:     text_value
(6,  1, 1, 0),   -- email_format_check:    text_value
-- MULTI_FIELD rules
(7,  1, 1, 0),   -- min_length_check: value
(7,  6, 1, 1),   -- min_length_check: int_min_length
(8,  2, 1, 0),   -- range_check: decimal_value
(8,  7, 1, 1),   -- range_check: decimal_min
(8,  8, 1, 2),   -- range_check: decimal_max
(9,  3, 1, 0),   -- sum_equals_check: decimal_a
(9,  4, 1, 1),   -- sum_equals_check: decimal_b
(9,  5, 1, 2),   -- sum_equals_check: decimal_c (expected sum)
(10, 3, 1, 0),   -- ratio_check: decimal_a (numerator)
(10, 4, 1, 1),   -- ratio_check: decimal_b (denominator)
(10, 9, 1, 2);   -- ratio_check: decimal_ratio (expected ratio)
/*!40000 ALTER TABLE `rule_inputs` ENABLE KEYS */;
UNLOCK TABLES;

/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-08-20 12:38:03
