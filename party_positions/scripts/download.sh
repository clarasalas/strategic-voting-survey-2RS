#!/bin/sh
# Download the CHES trend file and codebook (public, chesdata.eu). Not redistributed: no licence found.
set -e
mkdir -p "$(dirname "$0")/../data_raw"
cd "$(dirname "$0")/../data_raw"
B=https://github.com/chesdata/chesdata.github.io/releases/download/ches-trend
curl -sSLO "$B/1999-2024_CHES_dataset_meansV2.csv"
curl -sSLO "$B/1999-2024_CHES_codebook.pdf"
date -u +"downloaded %Y-%m-%d from $B" > SOURCE.txt
