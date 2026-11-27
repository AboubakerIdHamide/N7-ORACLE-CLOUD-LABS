# Java Spark application lab

This Maven project contains the two applications from the workshop:

- `com.example.SparkApplication` counts one million generated records.
- `com.example.SalesAnalysis` reads `sales.csv` and totals sales by city.

## Version used

The shared Oracle cluster runs Spark 4.3.0 on Java 17. This project matches that cluster with Spark 4.3.0 and Scala 2.13 dependencies. The workshop handout's sample configuration uses Spark 3.5.9; the project was matched to the Spark version already installed on the shared VMs.

Spark dependencies use Maven's `provided` scope because the cluster supplies them at runtime.

## Build

From this directory, run:

```bash
mvn clean package
```

The JAR is generated at `target/spark-java-app-1.0.jar`.
