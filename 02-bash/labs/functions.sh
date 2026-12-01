#!/bin/bash

get_file_count() {
    local directory="$1"
    local file_count

    file_count=$(ls "$directory" | wc -l)

    echo "Number of files in $directory: $file"
}

get_file_count "./"