package insurance;

import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Date;
import java.time.LocalDate;
import java.time.temporal.ChronoUnit;
import java.util.Scanner;

public class InsuranceRenewalTracker {

    // MySQL credentials
    private static final String DB_URL = "jdbc:mysql://localhost:3306/insurance_db";
    private static final String DB_USER = "root";
    private static final String DB_PASS = "Pratika@2005"; // change to your MySQL password

    public static void main(String[] args) {
        try {
            // Load MySQL JDBC Driver
            Class.forName("com.mysql.cj.jdbc.Driver");

            // Connect to database
            Connection conn = DriverManager.getConnection(DB_URL, DB_USER, DB_PASS);
            System.out.println("✅ Connected to MySQL successfully!\n");

            Scanner sc = new Scanner(System.in);
            int choice;

            do {
                System.out.println("=== INSURANCE POLICY RENEWAL TRACKER ===");
                System.out.println("1. Add Policy");
                System.out.println("2. View Policies");
                System.out.println("3. Update Payment");
                System.out.println("4. Check Renewal Reminders");
                System.out.println("5. Exit");
                System.out.print("Enter your choice: ");
                choice = sc.nextInt();
                sc.nextLine(); // consume newline

                switch (choice) {
                    case 1:
                        addPolicy(conn, sc);
                        break;
                    case 2:
                        viewPolicies(conn);
                        break;
                    case 3:
                        updatePayment(conn, sc);
                        break;
                    case 4:
                        checkRenewalReminders(conn);
                        break;
                    case 5:
                        System.out.println("Exiting... Goodbye!");
                        break;
                    default:
                        System.out.println("Invalid choice! Try again.");
                }
            } while (choice != 5);

            conn.close();
            sc.close();

        } catch (Exception e) {
            System.out.println("❌ Error: " + e.getMessage());
            e.printStackTrace();
        }
    }

    // --- Add Policy ---
    private static void addPolicy(Connection conn, Scanner sc) {
        try {
            System.out.print("Enter Policy Number: ");
            String policyNumber = sc.nextLine();

            System.out.print("Enter Holder Name: ");
            String holderName = sc.nextLine();

            System.out.print("Enter Insurer: ");
            String insurer = sc.nextLine();

            System.out.print("Enter Start Date (YYYY-MM-DD): ");
            String startDate = sc.nextLine();

            System.out.print("Enter End Date (YYYY-MM-DD): ");
            String endDate = sc.nextLine();

            System.out.print("Enter Premium Amount: ");
            double premium = sc.nextDouble();
            sc.nextLine();

            System.out.print("Enter Last Payment Date (YYYY-MM-DD): ");
            String lastPayment = sc.nextLine();

            System.out.print("Enter Status (Active/Expired/Pending): ");
            String status = sc.nextLine();

            String sql = "INSERT INTO policies (policy_number, holder_name, insurer, start_date, end_date, premium_amount, last_payment_date, status) VALUES (?, ?, ?, ?, ?, ?, ?, ?)";
            PreparedStatement ps = conn.prepareStatement(sql);
            ps.setString(1, policyNumber);
            ps.setString(2, holderName);
            ps.setString(3, insurer);
            ps.setDate(4, Date.valueOf(startDate));
            ps.setDate(5, Date.valueOf(endDate));
            ps.setDouble(6, premium);
            ps.setDate(7, Date.valueOf(lastPayment));
            ps.setString(8, status);

            ps.executeUpdate();
            System.out.println("✅ Policy added successfully!\n");

        } catch (Exception e) {
            System.out.println("❌ Error while adding policy: " + e.getMessage());
        }
    }

    // --- View Policies ---
    private static void viewPolicies(Connection conn) {
        try {
            String sql = "SELECT * FROM policies";
            PreparedStatement ps = conn.prepareStatement(sql);
            ResultSet rs = ps.executeQuery();

            System.out.println("\n--- Policy List ---");
            while (rs.next()) {
                System.out.println("Policy Number: " + rs.getString("policy_number"));
                System.out.println("Holder Name: " + rs.getString("holder_name"));
                System.out.println("Insurer: " + rs.getString("insurer"));
                System.out.println("Start Date: " + rs.getDate("start_date"));
                System.out.println("End Date: " + rs.getDate("end_date"));
                System.out.println("Premium: " + rs.getDouble("premium_amount"));
                System.out.println("Last Payment: " + rs.getDate("last_payment_date"));
                System.out.println("Status: " + rs.getString("status"));
                System.out.println("---------------------------");
            }

        } catch (SQLException e) {
            System.out.println("❌ Error while viewing policies: " + e.getMessage());
        }
    }

    // --- Update Payment ---
    private static void updatePayment(Connection conn, Scanner sc) {
        try {
            System.out.print("Enter Policy Number to update payment: ");
            String policyNumber = sc.nextLine();

            System.out.print("Enter New Payment Date (YYYY-MM-DD): ");
            String newPaymentDate = sc.nextLine();

            String sql = "UPDATE policies SET last_payment_date=?, status='Active' WHERE policy_number=?";
            PreparedStatement ps = conn.prepareStatement(sql);
            ps.setDate(1, Date.valueOf(newPaymentDate));
            ps.setString(2, policyNumber);

            int rows = ps.executeUpdate();
            if (rows > 0) {
                System.out.println("✅ Payment updated successfully!\n");
            } else {
                System.out.println("⚠️ Policy not found.\n");
            }

        } catch (SQLException e) {
            System.out.println("❌ Error while updating payment: " + e.getMessage());
        }
    }

    // --- Check Renewal Reminders ---
    private static void checkRenewalReminders(Connection conn) {
        try {
            String sql = "SELECT policy_number, holder_name, end_date FROM policies";
            PreparedStatement ps = conn.prepareStatement(sql);
            ResultSet rs = ps.executeQuery();

            LocalDate today = LocalDate.now();
            boolean found = false;

            System.out.println("\n--- Renewal Reminders ---");
            while (rs.next()) {
                LocalDate endDate = rs.getDate("end_date").toLocalDate();
                long daysLeft = ChronoUnit.DAYS.between(today, endDate);

                if (daysLeft <= 30 && daysLeft >= 0) {
                    System.out.println("Policy: " + rs.getString("policy_number") + " | Holder: " + rs.getString("holder_name") + " | Days Left: " + daysLeft);
                    found = true;
                }
            }

            if (!found)
                System.out.println("✅ No renewals due within 30 days.\n");

        } catch (SQLException e) {
            System.out.println("❌ Error while checking reminders: " + e.getMessage());
        }
    }
}
