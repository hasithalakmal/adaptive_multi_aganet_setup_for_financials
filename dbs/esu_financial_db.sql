CREATE DATABASE IF NOT EXISTS `esu_financial_db`
  DEFAULT CHARACTER SET utf8mb4
  COLLATE utf8mb4_0900_ai_ci;

USE `esu_financial_db`;

-- ── Canonical company registry ────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS `companies` (
  `id`             INT NOT NULL AUTO_INCREMENT,
  `ticker`         VARCHAR(20)  DEFAULT NULL,
  `company_name`   VARCHAR(500) NOT NULL,
  `sector`         VARCHAR(100) DEFAULT NULL,
  `sub_sector`     VARCHAR(200) DEFAULT NULL,
  `country`        VARCHAR(100) DEFAULT NULL,
  `exchange`       VARCHAR(100) DEFAULT NULL,
  `listing_status` ENUM('LISTED','PRIVATE','DELISTED','UNKNOWN') DEFAULT 'UNKNOWN',
  `currency`       VARCHAR(10)  DEFAULT 'USD',
  `created_at`     TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  `updated_at`     TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_ticker` (`ticker`),
  KEY `idx_company_name` (`company_name`(100))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ── Profile-based ingestion run tracking ──────────────────────────────────────
CREATE TABLE IF NOT EXISTS `ingestion_batches` (
  `id`                INT NOT NULL AUTO_INCREMENT,
  `profile_name`      VARCHAR(100) NOT NULL,
  `supplier_code`     VARCHAR(100) NOT NULL,
  `supplier_batch_id` INT NOT NULL,
  `version_id`        INT NOT NULL DEFAULT 1,
  `total_records`     INT DEFAULT NULL,
  `published_records` INT DEFAULT NULL,
  `status`            ENUM('PENDING','COMPLETED','PARTIAL','FAILED') DEFAULT 'PENDING',
  `started_at`        TIMESTAMP NULL,
  `completed_at`      TIMESTAMP NULL,
  `created_at`        TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_batch_version` (`supplier_batch_id`, `version_id`),
  KEY `idx_profile`  (`profile_name`),
  KEY `idx_supplier` (`supplier_code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ── Financial reporting periods ───────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS `financial_periods` (
  `id`              INT NOT NULL AUTO_INCREMENT,
  `company_id`      INT NOT NULL,
  `fiscal_year`     INT NOT NULL,
  `fiscal_year_end` DATE DEFAULT NULL,
  `period_type`     ENUM('ANNUAL','Q1','Q2','Q3','Q4') DEFAULT 'ANNUAL',
  `created_at`      TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_period` (`company_id`, `fiscal_year`, `period_type`),
  FOREIGN KEY (`company_id`) REFERENCES `companies` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ── Income Statement ──────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS `income_statement` (
  `id`                  INT NOT NULL AUTO_INCREMENT,
  `period_id`           INT NOT NULL,
  `ingestion_batch_id`  INT NOT NULL,
  `revenue`             DECIMAL(24,4) DEFAULT NULL,
  `cost_of_goods_sold`  DECIMAL(24,4) DEFAULT NULL,
  `gross_profit`        DECIMAL(24,4) DEFAULT NULL,
  `operating_expenses`  DECIMAL(24,4) DEFAULT NULL,
  `operating_income`    DECIMAL(24,4) DEFAULT NULL,
  `ebitda`              DECIMAL(24,4) DEFAULT NULL,
  `ebit`                DECIMAL(24,4) DEFAULT NULL,
  `interest_expense`    DECIMAL(24,4) DEFAULT NULL,
  `pretax_income`       DECIMAL(24,4) DEFAULT NULL,
  `tax_expense`         DECIMAL(24,4) DEFAULT NULL,
  `net_income`          DECIMAL(24,4) DEFAULT NULL,
  `eps_basic`           DECIMAL(12,4) DEFAULT NULL,
  `eps_diluted`         DECIMAL(12,4) DEFAULT NULL,
  `shares_outstanding`  DECIMAL(24,4) DEFAULT NULL,
  `dividends_per_share` DECIMAL(12,4) DEFAULT NULL,
  `gross_margin_pct`    DECIMAL(10,4) DEFAULT NULL,
  `ebitda_margin_pct`   DECIMAL(10,4) DEFAULT NULL,
  `net_margin_pct`      DECIMAL(10,4) DEFAULT NULL,
  `created_at`          TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  `updated_at`          TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_income` (`period_id`),
  FOREIGN KEY (`period_id`)          REFERENCES `financial_periods` (`id`),
  FOREIGN KEY (`ingestion_batch_id`) REFERENCES `ingestion_batches`  (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ── Balance Sheet ─────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS `balance_sheet` (
  `id`                     INT NOT NULL AUTO_INCREMENT,
  `period_id`              INT NOT NULL,
  `ingestion_batch_id`     INT NOT NULL,
  `total_assets`           DECIMAL(24,4) DEFAULT NULL,
  `current_assets`         DECIMAL(24,4) DEFAULT NULL,
  `cash_and_equivalents`   DECIMAL(24,4) DEFAULT NULL,
  `short_term_investments` DECIMAL(24,4) DEFAULT NULL,
  `accounts_receivable`    DECIMAL(24,4) DEFAULT NULL,
  `inventory`              DECIMAL(24,4) DEFAULT NULL,
  `non_current_assets`     DECIMAL(24,4) DEFAULT NULL,
  `property_plant_equip`   DECIMAL(24,4) DEFAULT NULL,
  `goodwill`               DECIMAL(24,4) DEFAULT NULL,
  `intangible_assets`      DECIMAL(24,4) DEFAULT NULL,
  `total_liabilities`      DECIMAL(24,4) DEFAULT NULL,
  `current_liabilities`    DECIMAL(24,4) DEFAULT NULL,
  `accounts_payable`       DECIMAL(24,4) DEFAULT NULL,
  `short_term_debt`        DECIMAL(24,4) DEFAULT NULL,
  `non_current_liabilities` DECIMAL(24,4) DEFAULT NULL,
  `long_term_debt`         DECIMAL(24,4) DEFAULT NULL,
  `total_equity`           DECIMAL(24,4) DEFAULT NULL,
  `common_stock`           DECIMAL(24,4) DEFAULT NULL,
  `retained_earnings`      DECIMAL(24,4) DEFAULT NULL,
  `created_at`             TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  `updated_at`             TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_balance` (`period_id`),
  FOREIGN KEY (`period_id`)          REFERENCES `financial_periods` (`id`),
  FOREIGN KEY (`ingestion_batch_id`) REFERENCES `ingestion_batches`  (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ── Cash Flow Statement ───────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS `cash_flow_statement` (
  `id`                      INT NOT NULL AUTO_INCREMENT,
  `period_id`               INT NOT NULL,
  `ingestion_batch_id`      INT NOT NULL,
  `operating_cash_flow`     DECIMAL(24,4) DEFAULT NULL,
  `capital_expenditures`    DECIMAL(24,4) DEFAULT NULL,
  `free_cash_flow`          DECIMAL(24,4) DEFAULT NULL,
  `investing_cash_flow`     DECIMAL(24,4) DEFAULT NULL,
  `financing_cash_flow`     DECIMAL(24,4) DEFAULT NULL,
  `net_change_in_cash`      DECIMAL(24,4) DEFAULT NULL,
  `depreciation_amortization` DECIMAL(24,4) DEFAULT NULL,
  `created_at`              TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  `updated_at`              TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_cashflow` (`period_id`),
  FOREIGN KEY (`period_id`)          REFERENCES `financial_periods` (`id`),
  FOREIGN KEY (`ingestion_batch_id`) REFERENCES `ingestion_batches`  (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ── Company Metrics (derived ratios + market data) ────────────────────────────
CREATE TABLE IF NOT EXISTS `company_metrics` (
  `id`                         INT NOT NULL AUTO_INCREMENT,
  `period_id`                  INT NOT NULL,
  `ingestion_batch_id`         INT NOT NULL,
  `market_cap`                 DECIMAL(24,4) DEFAULT NULL,
  `enterprise_value`           DECIMAL(24,4) DEFAULT NULL,
  `pe_ratio`                   DECIMAL(12,4) DEFAULT NULL,
  `pb_ratio`                   DECIMAL(12,4) DEFAULT NULL,
  `ps_ratio`                   DECIMAL(12,4) DEFAULT NULL,
  `ev_ebitda`                  DECIMAL(12,4) DEFAULT NULL,
  `debt_to_equity`             DECIMAL(12,4) DEFAULT NULL,
  `current_ratio`              DECIMAL(12,4) DEFAULT NULL,
  `quick_ratio`                DECIMAL(12,4) DEFAULT NULL,
  `return_on_equity`           DECIMAL(10,4) DEFAULT NULL,
  `return_on_assets`           DECIMAL(10,4) DEFAULT NULL,
  `return_on_invested_capital` DECIMAL(10,4) DEFAULT NULL,
  `revenue_growth_yoy`         DECIMAL(10,4) DEFAULT NULL,
  `earnings_growth_yoy`        DECIMAL(10,4) DEFAULT NULL,
  `created_at`                 TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  `updated_at`                 TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_metrics` (`period_id`),
  FOREIGN KEY (`period_id`)          REFERENCES `financial_periods` (`id`),
  FOREIGN KEY (`ingestion_batch_id`) REFERENCES `ingestion_batches`  (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
