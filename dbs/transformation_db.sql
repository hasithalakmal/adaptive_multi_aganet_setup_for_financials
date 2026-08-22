CREATE DATABASE  IF NOT EXISTS `esu_transformation_db` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;
USE `esu_transformation_db`;
-- MySQL dump 10.13  Distrib 8.0.38, for macos14 (arm64)
--
-- Host: 127.0.0.1    Database: esu_transformation_db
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
-- Table structure for table `transformation_inputs`
--

DROP TABLE IF EXISTS `transformation_inputs`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `transformation_inputs` (
  `transformation_id` int NOT NULL,
  `param_id` int NOT NULL,
  `index_number` int NOT NULL,
  `is_required` tinyint NOT NULL DEFAULT '1',
  PRIMARY KEY (`transformation_id`,`param_id`,`index_number`),
  UNIQUE KEY `uk_input_index` (`transformation_id`,`param_id`,`index_number`) USING BTREE,
  KEY `fk_param_id_idx` (`param_id`),
  CONSTRAINT `fk_param_id` FOREIGN KEY (`param_id`) REFERENCES `method_params` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `fk_rule_id` FOREIGN KEY (`transformation_id`) REFERENCES `transformations` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `transformation_inputs`
--

LOCK TABLES `transformation_inputs` WRITE;
/*!40000 ALTER TABLE `transformation_inputs` DISABLE KEYS */;
/*!40000 ALTER TABLE `transformation_inputs` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `transformation_outputs`
--

DROP TABLE IF EXISTS `transformation_outputs`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `transformation_outputs` (
  `transformation_id` int NOT NULL,
  `param_id` int NOT NULL,
  `index_number` int NOT NULL,
  PRIMARY KEY (`transformation_id`,`param_id`,`index_number`),
  KEY `fk_output_param_idx` (`param_id`),
  CONSTRAINT `fk_output_param` FOREIGN KEY (`param_id`) REFERENCES `method_params` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `fk_transformation_id` FOREIGN KEY (`transformation_id`) REFERENCES `transformations` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `transformation_outputs`
--

LOCK TABLES `transformation_outputs` WRITE;
/*!40000 ALTER TABLE `transformation_outputs` DISABLE KEYS */;
/*!40000 ALTER TABLE `transformation_outputs` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `transformations`
--

DROP TABLE IF EXISTS `transformations`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `transformations` (
  `id` int NOT NULL AUTO_INCREMENT,
  `transformation_key` varchar(500) NOT NULL,
  `descrtiption` text,
  `transfomation_file_path` varchar(1000) NOT NULL,
  `type` enum('SINGLE_FIELD','MULTI_FIELD') NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `transformations`
--

LOCK TABLES `transformations` WRITE;
/*!40000 ALTER TABLE `transformations` DISABLE KEYS */;
INSERT INTO `transformations` (`id`, `transformation_key`, `descrtiption`, `transfomation_file_path`, `type`) VALUES
(1, 'trim',          'Strips leading and trailing whitespace from a string value.',                                          '/app/transform_scripts/trim.py',          'SINGLE_FIELD'),
(2, 'uppercase',     'Converts a string value to UPPERCASE.',                                                               '/app/transform_scripts/uppercase.py',     'SINGLE_FIELD'),
(3, 'lowercase',     'Converts a string value to lowercase.',                                                               '/app/transform_scripts/lowercase.py',     'SINGLE_FIELD'),
(4, 'make_null',     'Replaces blank strings, NaN, null, NULL, NA, N/A sentinels with a true NULL.',                       '/app/transform_scripts/make_null.py',     'SINGLE_FIELD'),
(5, 'make_number',   'Converts formatted number strings (e.g. "2,024" → 2024) to a numeric value.',                       '/app/transform_scripts/make_number.py',   'SINGLE_FIELD'),
(6, 'date_normalise','Normalises various date formats (DD/MM/YYYY, MM-DD-YYYY, etc.) to ISO 8601 (YYYY-MM-DD).',           '/app/transform_scripts/date_normalise.py','SINGLE_FIELD'),
(7, 'concat_fields', 'Concatenates two field values with a space separator (args: field_a, field_b).',                     '/app/transform_scripts/concat_fields.py', 'MULTI_FIELD'),
(8, 'round_decimal', 'Rounds a numeric value to 2 decimal places.',                                                        '/app/transform_scripts/round_decimal.py', 'SINGLE_FIELD');
/*!40000 ALTER TABLE `transformations` ENABLE KEYS */;
UNLOCK TABLES;

LOCK TABLES `method_params` WRITE;
/*!40000 ALTER TABLE `method_params` DISABLE KEYS */;
INSERT INTO `method_params` (`id`, `name`, `data_type`) VALUES
(1, 'text_input',    'TEXT'),
(2, 'text_output',   'TEXT'),
(3, 'decimal_output','DECIMAL'),
(4, 'text_field_a',  'TEXT'),
(5, 'text_field_b',  'TEXT'),
(6, 'decimal_input', 'DECIMAL');
/*!40000 ALTER TABLE `method_params` ENABLE KEYS */;
UNLOCK TABLES;

LOCK TABLES `transformation_inputs` WRITE;
/*!40000 ALTER TABLE `transformation_inputs` DISABLE KEYS */;
INSERT INTO `transformation_inputs` (`transformation_id`, `param_id`, `index_number`, `is_required`) VALUES
(1, 1, 0, 1),   -- trim:          text_input
(2, 1, 0, 1),   -- uppercase:     text_input
(3, 1, 0, 1),   -- lowercase:     text_input
(4, 1, 0, 1),   -- make_null:     text_input
(5, 1, 0, 1),   -- make_number:   text_input
(6, 1, 0, 1),   -- date_normalise:text_input
(7, 4, 0, 1),   -- concat_fields: text_field_a
(7, 5, 1, 1),   -- concat_fields: text_field_b
(8, 6, 0, 1);   -- round_decimal: decimal_input
/*!40000 ALTER TABLE `transformation_inputs` ENABLE KEYS */;
UNLOCK TABLES;

LOCK TABLES `transformation_outputs` WRITE;
/*!40000 ALTER TABLE `transformation_outputs` DISABLE KEYS */;
INSERT INTO `transformation_outputs` (`transformation_id`, `param_id`, `index_number`) VALUES
(1, 2, 0),   -- trim:          text_output
(2, 2, 0),   -- uppercase:     text_output
(3, 2, 0),   -- lowercase:     text_output
(4, 2, 0),   -- make_null:     text_output
(5, 3, 0),   -- make_number:   decimal_output
(6, 2, 0),   -- date_normalise:text_output
(7, 2, 0),   -- concat_fields: text_output
(8, 3, 0);   -- round_decimal: decimal_output
/*!40000 ALTER TABLE `transformation_outputs` ENABLE KEYS */;
UNLOCK TABLES;

/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-08-20 12:37:48
