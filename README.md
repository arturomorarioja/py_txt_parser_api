# Delimited text file parsing
API that returns a parsed sample delimited text file with information about fake Danish companies.

## Usage
1. Start the Docker container: `docker compose up -d`
2. In a user agent (browser, Postman, etc.), access 
    - `http://localhost:8080/parse/` 
    - Plus the route of the text file, relative to the container root (e.g., for the test text file in `/test_data`, access `http://localhost:8080/parse/test_data/danish_companies.txt`)
    - Plus (optional) header names for each field as GET parameters (e.g., `http://localhost:8080/parse/test_data/danish_companies.txt?col=cvr&col=full_name&col=street&col=number&col=postal_code&col=city&col=email`)
3. Finalise the application by stopping the container: `docker compose down`

## Tools
Flask / Python

## Author
Arturo Mora-Rioja