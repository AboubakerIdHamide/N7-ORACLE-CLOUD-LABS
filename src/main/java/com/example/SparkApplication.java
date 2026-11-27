package com.example;

import org.apache.spark.sql.Dataset;
import org.apache.spark.sql.Row;
import org.apache.spark.sql.SparkSession;

public final class SparkApplication {
    private SparkApplication() {
    }

    public static void main(String[] args) {
        SparkSession spark = SparkSession.builder()
                .appName("DistributedJavaApp")
                .getOrCreate();

        try {
            Dataset<Row> data = spark.range(0, 1_000_000).toDF("id");
            System.out.println("Number of records: " + data.count());
            data.groupBy().count().show();
        } finally {
            spark.stop();
        }
    }
}
