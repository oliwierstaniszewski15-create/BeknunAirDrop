
import os

try:
    folders = [
        "src/main/java/pl/beknun/airdrop",
        "src/main/resources",
        ".github/workflows"
    ]

    for folder in folders:
        os.makedirs(folder, exist_ok=True)
        print(f"✅ Created: {folder}")

    pom = """<project xmlns="http://maven.apache.org/POM/4.0.0"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://maven.apache.org/POM/4.0.0
    https://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    <groupId>pl.beknun</groupId>
    <artifactId>BeknunAirDrop</artifactId>
    <version>1.0.0</version>
    <properties>
        <maven.compiler.release>21</maven.compiler.release>
        <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
    </properties>
    <repositories>
        <repository>
            <id>papermc</id>
            <url>https://repo.papermc.io/repository/maven-public/</url>
        </repository>
    </repositories>
    <dependencies>
        <dependency>
            <groupId>io.papermc.paper</groupId>
            <artifactId>paper-api</artifactId>
            <version>1.21.11-R0.1-SNAPSHOT</version>
            <scope>provided</scope>
        </dependency>
    </dependencies>
    </project>
    """

    with open("pom.xml", "w", encoding="utf-8") as f:
        f.write(pom)

    print("✅ Created: pom.xml")
    print("\n✅ SUCCESS! PROJECT READY")

except Exception as error:
    print(f"\n❌ ERROR: {error}")
