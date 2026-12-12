<?php

use Illuminate\Support\Facades\Schema;

try {
    if (Schema::hasTable('questions')) {
        echo "Table questions exists.\n";
    } else {
        echo "Table questions does NOT exist.\n";
    }
} catch (\Exception $e) {
    echo "Error: " . $e->getMessage() . "\n";
}
