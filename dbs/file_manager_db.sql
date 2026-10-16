CREATE DATABASE  IF NOT EXISTS `esu_file_manager_db` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;
USE `esu_file_manager_db`;
-- MySQL dump 10.13  Distrib 8.0.38, for macos14 (arm64)
--
-- Host: 127.0.0.1    Database: esu_file_manager_db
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
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `supplier_batch_id_UNIQUE` (`supplier_batch_id`),
  KEY `fk_supplier_id_idx` (`supplier_id`),
  CONSTRAINT `fk_supplier_id` FOREIGN KEY (`supplier_id`) REFERENCES `suppliers` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `supplier_batch`
--

-- (supplier_batch seed data inserted after suppliers table below)

--
-- Table structure for table `supplier_batch_input`
--

DROP TABLE IF EXISTS `supplier_batch_input`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `supplier_batch_input` (
  `id` int NOT NULL AUTO_INCREMENT,
  `supplier_batch_id` int NOT NULL,
  `version_id` int NOT NULL DEFAULT '1',
  `input_file_type` enum('csv','xlsx','xls','xml','pdf','jpeg') NOT NULL,
  `input_file_path` varchar(1000) NOT NULL,
  `output_file_path` varchar(1000) NOT NULL,
  `notes` text,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_supplier_batch_and_version` (`supplier_batch_id`,`version_id`) USING BTREE,
  CONSTRAINT `fk_supplier_batch` FOREIGN KEY (`supplier_batch_id`) REFERENCES `supplier_batch` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `supplier_batch_input`
--

LOCK TABLES `supplier_batch_input` WRITE;
/*!40000 ALTER TABLE `supplier_batch_input` DISABLE KEYS */;
/*!40000 ALTER TABLE `supplier_batch_input` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `supplier_batch_output`
--

DROP TABLE IF EXISTS `supplier_batch_output`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `supplier_batch_output` (
  `id` int NOT NULL AUTO_INCREMENT,
  `supplier_batch_id` int NOT NULL,
  `version_id` int NOT NULL,
  `clean_file_path` varchar(1000) NOT NULL,
  `qurantine_file_path` varchar(1000) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_batch_and_version` (`supplier_batch_id`,`version_id`) USING BTREE,
  CONSTRAINT `fk_batch_id` FOREIGN KEY (`supplier_batch_id`) REFERENCES `supplier_batch` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `supplier_batch_output`
--

LOCK TABLES `supplier_batch_output` WRITE;
/*!40000 ALTER TABLE `supplier_batch_output` DISABLE KEYS */;
/*!40000 ALTER TABLE `supplier_batch_output` ENABLE KEYS */;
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
  PRIMARY KEY (`id`),
  UNIQUE KEY `supplier_code_UNIQUE` (`supplier_code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `suppliers`
--

LOCK TABLES `suppliers` WRITE;
/*!40000 ALTER TABLE `suppliers` DISABLE KEYS */;
INSERT INTO `suppliers` (`id`, `supplier_code`) VALUES (1, 'keggle');
/*!40000 ALTER TABLE `suppliers` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Seed data for table `supplier_batch`
--

LOCK TABLES `supplier_batch` WRITE;
/*!40000 ALTER TABLE `supplier_batch` DISABLE KEYS */;
INSERT INTO `supplier_batch` (`supplier_batch_id`, `supplier_id`, `country`) VALUES
  ('2024_fin_data', 1, 'AUS'),
  ('2025_fin_data', 1, 'AUS'),
  ('2026_fin_data', 1, 'AUS');
/*!40000 ALTER TABLE `supplier_batch` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-08-20 12:37:24
