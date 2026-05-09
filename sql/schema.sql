-- Weight Tracker — Database Schema
-- Run this file to set up the database from scratch.

CREATE DATABASE IF NOT EXISTS weight_tracker
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE weight_tracker;

CREATE TABLE IF NOT EXISTS weight_log (
    id                 INT              NOT NULL AUTO_INCREMENT,
    date               DATE             NOT NULL,
    weight             FLOAT            DEFAULT NULL,
    ingested_calories  INT              DEFAULT NULL,
    protein_g          DECIMAL(5, 1)    DEFAULT NULL,
    carbs_g            DECIMAL(5, 1)    DEFAULT NULL,
    fat_g              DECIMAL(5, 1)    DEFAULT NULL,
    training_done      TINYINT(1)       DEFAULT NULL,
    steps              INT UNSIGNED     DEFAULT NULL,
    PRIMARY KEY (id),
    UNIQUE KEY uq_date (date)
);