# Implementation Plan

## 1. Linting & Formatting, Basic Framework

[x] Project is set up with UV dependency management
[x] Developer can call a task runner to run tests and linting
[x] Ruff is used for linting
[x] An editorconfig file is provided to enforce tabs and spacing
[x] Strict typing is enforced with pyrefly
[x] Testing is provided via PyTest
[x] Coverage reports are provided via PyTest-cov
[x] README details how to set up the development environment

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

# 6. Key Reading
[] The database can convert common key annotations (flat symbols, sharps, numbers) to Hz and store that in a record with the file
[] The database can extract the tonality and store that in the database (Major / Minor)
[] The tag(s) that are checked for key annotations can be configured

# 7. BPM Reading
[] The database can read in BPM from the file
[] The database can store that in a BPM field as a float in the database

# 8. Initial UI
[] The user can see a temporary UI that lists all the tracks in the database
[] The configuration file sets the default columns


# 9. Search
[] The user can search for tracks from a selectable list of search fields
[] Certain fields are indexed by default (artist / album / album artist / label, etc)

# 10. Finding Matches
[] Find matches that are a configurable interval away (5th, min 3rd, octave, e.g. same)
[] Find matches that

# 11. Documentation
[] Investigate a documentation solution
