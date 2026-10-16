CREATE DATABASE  IF NOT EXISTS `esu_data_processor_db` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;
USE `esu_data_processor_db`;
-- MySQL dump 10.13  Distrib 8.0.38, for macos14 (arm64)
--
-- Host: 127.0.0.1    Database: esu_data_processor_db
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
-- Table structure for table `sample_clean_data`
--

DROP TABLE IF EXISTS `sample_clean_data`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `sample_clean_data` (
  `id` int NOT NULL AUTO_INCREMENT,
  `supplier_batch_id` int NOT NULL,
  `version_id` int NOT NULL,
  `raw_data_refferance` int NOT NULL,
  `sample_field_1` int DEFAULT NULL,
  `sample_field_2` varchar(45) DEFAULT NULL,
  `sample_field_3` decimal(24,6) DEFAULT NULL,
  `status` enum('READY','PUBLISHED') NOT NULL DEFAULT 'READY',
  PRIMARY KEY (`id`),
  KEY `fk_supplier_batch_idx` (`supplier_batch_id`),
  KEY `fk_raw_ref_idx` (`raw_data_refferance`),
  CONSTRAINT `fk_raw_ref` FOREIGN KEY (`raw_data_refferance`) REFERENCES `sample_raw_data` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `fk_supplier_batch` FOREIGN KEY (`supplier_batch_id`) REFERENCES `supplier_batch` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `sample_clean_data`
--

LOCK TABLES `sample_clean_data` WRITE;
/*!40000 ALTER TABLE `sample_clean_data` DISABLE KEYS */;
/*!40000 ALTER TABLE `sample_clean_data` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `sample_error_data`
--

DROP TABLE IF EXISTS `sample_error_data`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `sample_error_data` (
  `id` int NOT NULL AUTO_INCREMENT,
  `quarantine_record_id` int NOT NULL,
  `error_note` text NOT NULL,
  `field_name` varchar(1000) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `quarantine_ids_idx` (`quarantine_record_id`),
  CONSTRAINT `quarantine_ids` FOREIGN KEY (`quarantine_record_id`) REFERENCES `sample_qurantine_data` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `sample_error_data`
--

LOCK TABLES `sample_error_data` WRITE;
/*!40000 ALTER TABLE `sample_error_data` DISABLE KEYS */;
/*!40000 ALTER TABLE `sample_error_data` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `sample_qurantine_data`
--

DROP TABLE IF EXISTS `sample_qurantine_data`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `sample_qurantine_data` (
  `id` int NOT NULL AUTO_INCREMENT,
  `supplier_batch_id` int NOT NULL,
  `version_id` int NOT NULL,
  `raw_data_refferance` int NOT NULL,
  `sample_field_1` varchar(1000) DEFAULT NULL,
  `sample_field_2` text,
  `sample_field_3` varchar(1000) DEFAULT NULL,
  `status` enum('PENDING','FIXED','DISCARD','NOT_FIXED','ACCEPTED') NOT NULL DEFAULT 'PENDING',
  `clean_data_refferance` int DEFAULT NULL,
  `new_qurantine_refferance` int DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `fk_supplier_batch_id_idx` (`supplier_batch_id`),
  KEY `fk_raw_data_ref_idx` (`raw_data_refferance`),
  KEY `fk_cleaned_data_ref_idx` (`clean_data_refferance`),
  KEY `fk_qurantine_data_ref_idx` (`new_qurantine_refferance`),
  CONSTRAINT `fk_cleaned_data_ref` FOREIGN KEY (`clean_data_refferance`) REFERENCES `sample_clean_data` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `fk_qurantine_data_ref` FOREIGN KEY (`new_qurantine_refferance`) REFERENCES `sample_qurantine_data` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `fk_raw_data_ref` FOREIGN KEY (`raw_data_refferance`) REFERENCES `sample_raw_data` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `fk_supplier_batch_id` FOREIGN KEY (`supplier_batch_id`) REFERENCES `supplier_batch` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `sample_qurantine_data`
--

LOCK TABLES `sample_qurantine_data` WRITE;
/*!40000 ALTER TABLE `sample_qurantine_data` DISABLE KEYS */;
/*!40000 ALTER TABLE `sample_qurantine_data` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `sample_raw_data`
--

DROP TABLE IF EXISTS `sample_raw_data`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `sample_raw_data` (
  `id` int NOT NULL AUTO_INCREMENT,
  `supplier_batch_id` int NOT NULL,
  `version_id` int NOT NULL DEFAULT '1',
  `sample_field_1` varchar(1000) DEFAULT NULL,
  `sample_field_2` text,
  `sample_field_3` varchar(1000) DEFAULT NULL,
  `status` enum('READY','CLEANED','QUARANTINE','DISCARD') NOT NULL DEFAULT 'READY',
  PRIMARY KEY (`id`),
  KEY `fk_batch_id_idx` (`supplier_batch_id`),
  CONSTRAINT `fk_batch_id` FOREIGN KEY (`supplier_batch_id`) REFERENCES `supplier_batch` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `sample_raw_data`
--

LOCK TABLES `sample_raw_data` WRITE;
/*!40000 ALTER TABLE `sample_raw_data` DISABLE KEYS */;
/*!40000 ALTER TABLE `sample_raw_data` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `supplier_batch`
--

DROP TABLE IF EXISTS `supplier_batch`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `supplier_batch` (
  `id` int NOT NULL AUTO_INCREMENT,
  `supplier_batch_id` varchar(100) NOT NULL,
  `supplier_id` int NOT NULL,
  `country` varchar(3) NOT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `supplier_batch`
--

LOCK TABLES `supplier_batch` WRITE;
/*!40000 ALTER TABLE `supplier_batch` DISABLE KEYS */;
/*!40000 ALTER TABLE `supplier_batch` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `supplier_rule_association`
--

DROP TABLE IF EXISTS `supplier_rule_association`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `supplier_rule_association` (
  `id` int NOT NULL AUTO_INCREMENT,
  `supplier_id` int NOT NULL,
  `country` varchar(3) NOT NULL,
  `type` enum('TRANSFORM','VALIDATE') NOT NULL,
  `key_name` varchar(500) NOT NULL,
  `index_number` int NOT NULL,
  `is_active` tinyint NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `supplier_id_idx` (`supplier_id`),
  CONSTRAINT `supplier_id` FOREIGN KEY (`supplier_id`) REFERENCES `suppliers` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `supplier_rule_association`
--

LOCK TABLES `supplier_rule_association` WRITE;
/*!40000 ALTER TABLE `supplier_rule_association` DISABLE KEYS */;
/*!40000 ALTER TABLE `supplier_rule_association` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `supplier_rule_params`
--

DROP TABLE IF EXISTS `supplier_rule_params`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `supplier_rule_params` (
  `id` int NOT NULL AUTO_INCREMENT,
  `rule_association_id` int NOT NULL,
  `type` enum('INPUT','OUTPUT') NOT NULL,
  `field_name` varchar(100) NOT NULL,
  `index_number` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `fk_rule_association_id_idx` (`rule_association_id`),
  CONSTRAINT `fk_rule_association_id` FOREIGN KEY (`rule_association_id`) REFERENCES `supplier_rule_association` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `supplier_rule_params`
--

LOCK TABLES `supplier_rule_params` WRITE;
/*!40000 ALTER TABLE `supplier_rule_params` DISABLE KEYS */;
/*!40000 ALTER TABLE `supplier_rule_params` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `suppliers`
--

DROP TABLE IF EXISTS `suppliers`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `suppliers` (
  `id` int NOT NULL AUTO_INCREMENT,
  `supplier_code` varchar(150) NOT NULL,
  `base_supplier_code` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `supplier_code_UNIQUE` (`supplier_code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `suppliers`
--

LOCK TABLES `suppliers` WRITE;
/*!40000 ALTER TABLE `suppliers` DISABLE KEYS */;
/*!40000 ALTER TABLE `suppliers` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-08-20 12:37:06

-- ── Supplier field → Gold Zone field mapping (populated during phase1 seeding) ─
CREATE TABLE IF NOT EXISTS `supplier_field_mapping` (
  `id`              INT NOT NULL AUTO_INCREMENT,
  `supplier_code`   VARCHAR(150) NOT NULL,
  `supplier_field`  VARCHAR(255) NOT NULL,
  `gold_zone_table` ENUM('companies','income_statement','balance_sheet','cash_flow_statement','company_metrics') NOT NULL,
  `gold_zone_field` VARCHAR(100) NOT NULL,
  `data_type`       ENUM('DECIMAL','VARCHAR','INTEGER','DATE') DEFAULT 'DECIMAL',
  `unit_multiplier` DECIMAL(20,4) DEFAULT 1.0000,
  `created_at`      TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_supplier_field` (`supplier_code`, `supplier_field`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ── Per-step execution audit for batch processing ─────────────────────────────
CREATE TABLE IF NOT EXISTS `batch_execution_audit` (
  `id`                INT NOT NULL AUTO_INCREMENT,
  `supplier_batch_id` INT NOT NULL,
  `version_id`        INT NOT NULL DEFAULT 1,
  `profile_name`      VARCHAR(100) DEFAULT NULL,
  `ai_model`          VARCHAR(50) DEFAULT NULL,
  `communication_pattern` VARCHAR(20) DEFAULT NULL,
  `step_name`         VARCHAR(100) NOT NULL,
  `step_status`       ENUM('STARTED','COMPLETED','FAILED') NOT NULL DEFAULT 'STARTED',
  `records_in`        INT DEFAULT NULL,
  `records_out`       INT DEFAULT NULL,
  `records_failed`    INT DEFAULT NULL,
  `started_at`        TIMESTAMP(6) NULL DEFAULT NULL,
  `completed_at`      TIMESTAMP(6) NULL DEFAULT NULL,
  `duration_ms`       INT DEFAULT NULL,
  `error_message`     TEXT DEFAULT NULL,
  `created_at`        TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `idx_batch_version` (`supplier_batch_id`, `version_id`),
  KEY `idx_profile`       (`profile_name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ── AI execution log — token/cost/timing per agent call ──────────────────────
CREATE TABLE IF NOT EXISTS `ai_execution_log` (
  `id`                       INT NOT NULL AUTO_INCREMENT,
  `supplier_code`             VARCHAR(150) NOT NULL,
  `supplier_batch_id`         INT DEFAULT NULL,
  `ai_model`                  VARCHAR(50) NOT NULL,
  `communication_pattern`     VARCHAR(20) NOT NULL,
  `agent_name`                VARCHAR(50) DEFAULT NULL,
  `tokens_in`                 INT DEFAULT 0,
  `tokens_out`                INT DEFAULT 0,
  `estimated_cost_usd`        DECIMAL(10,6) DEFAULT 0,
  `duration_ms`               INT DEFAULT NULL,
  `rules_mapped`              INT DEFAULT 0,
  `rules_created`             INT DEFAULT 0,
  `field_mappings_created`    INT DEFAULT 0,
  `status`                    ENUM('SUCCESS','FAILED') DEFAULT 'SUCCESS',
  `error_message`             TEXT DEFAULT NULL,
  `created_at`                TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `idx_supplier_code`     (`supplier_code`),
  KEY `idx_ai_model`          (`ai_model`),
  KEY `idx_pattern`           (`communication_pattern`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ── Supplier ground truth — expected error rates per base dataset ─────────────
CREATE TABLE IF NOT EXISTS `supplier_ground_truth` (
  `id`                       INT NOT NULL AUTO_INCREMENT,
  `supplier_code`             VARCHAR(150) NOT NULL,
  `file_format`               VARCHAR(50) NOT NULL,
  `expected_error_rate_pct`   DECIMAL(5,2) NOT NULL,
  `error_types`               JSON DEFAULT NULL,
  `description`               TEXT DEFAULT NULL,
  `created_at`                DATETIME DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_supplier_code` (`supplier_code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
