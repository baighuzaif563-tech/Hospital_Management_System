import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.Statement;

public class DbSetup {
    public static void main(String[] args) throws Exception {
        Class.forName("com.mysql.cj.jdbc.Driver");
        try (Connection c = DriverManager.getConnection(
                "jdbc:mysql://127.0.0.1:3306/?allowPublicKeyRetrieval=true&useSSL=false", "root", "");
             Statement s = c.createStatement()) {
            s.executeUpdate("CREATE DATABASE IF NOT EXISTS hms_pbl_test_20261030 CHARACTER SET utf8mb4");
            System.out.println("Isolated test database is ready.");
        }
    }
}
