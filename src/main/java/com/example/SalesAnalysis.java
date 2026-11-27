package com.example;

import org.apache.spark.sql.Dataset;
import org.apache.spark.sql.Row;
import org.apache.spark.sql.SparkSession;

import static org.apache.spark.sql.functions.sum;

public final class SalesAnalysis {
    private static final String DEFAULT_INPUT = "file:///home/ubuntu/sales.csv";

    private SalesAnalysis() {
    }

    public static void main(String[] args) {
        String input = args.length > 0 ? args[0] : DEFAULT_INPUT;
        SparkSession spark = SparkSession.builder()
                .appName("SalesAnalysis")
                .getOrCreate();

        try {
            Dataset<Row> sales = spark.read()
                    .option("header", true)
                    .option("inferSchema", true)
                    .csv(input);

            sales.show(false);
            Dataset<Row> totalsByCity = sales.groupBy("CITY")
                    .agg(sum("PRICE").alias("TOTAL_SALES"));
            totalsByCity.show(false);
        } finally {
            spark.stop();
        }
    }
}
