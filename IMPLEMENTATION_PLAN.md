# Implementation Plan

## 1. Linting & Formatting, Basic Framework

[x] Project is set up with UV dependency management
[x] Developer can call a task runner to run tests and linting
[x] Ruff is used for linting
[x] An editorconfig file is provided to enforce tabs and spacing
[x] Strict typing is enforced with pyrefly
[] Testing is provided via PyTest
[] Coverage reports are provided via PyTest-cov
[] README details how to set up the development environment

## 2. Initial Configuration

[] The user can specify a configuration
    [] the collection path can be configured
    [] the database path can be configured
[] The configuration is typed and checks itself

## 3. Initial Database

[] A database management system is supplied
    [] The database name is specified from the configuration
    [] The database stores relative path names
    [] The database stores relevant metadata about tracks
    [] The database stores when the track was last read
    [] The database allows migrations

## 4. File Ingest

[] The application can scan a folder for tracks
[] The application can look for only specified music file types
[] The application can create a new record in the database for a new file

# 5. Database Record Repair

[] The application can update a record with a new path if certain parameters match and the old file is not found
[] The application can remove a file if it is not found in the folder
[] The application can update a database record if the file has been modified after it was last read


