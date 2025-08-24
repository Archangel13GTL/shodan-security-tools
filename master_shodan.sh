#!/bin/bash

# Master Workflow Script
echo "Starting master download..."
shodan download --limit 1000 master-exposures.json.gz 'http.title:"Index of /" (product:"QNAP" OR product:"Synology" OR "backup") (http.html:".jpg" OR http.html:".png" OR http.html:".bak") has_screenshot:true country:US -port:80 -port:443'

echo "Processing basic stats..."
shodan parse --fields ip_str,port,country_code --separator , master-exposures.json.gz > basic-stats.csv

echo "Processing content analysis..."
shodan parse --fields ip_str,http.title,http.html --separator "|||" master-exposures.json.gz > content-analysis.txt

echo "Processing org/product stats..."
shodan parse --fields ip_str,org,product --separator , master-exposures.json.gz > org-product-stats.csv

echo "Exporting to CSV..."
shodan convert master-exposures.json.gz csv

echo "Workflow complete! Check your CSV files for statistical insights."
