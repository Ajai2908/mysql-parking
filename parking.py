import mysql.connector
from mysql.connector import Error
import sys


def connect_db():
    """Create and return a MySQL database connection."""
    try:
        mydb = mysql.connector.connect(
            host="localhost",
            user="root",        # change if using a different user
            password="root",    # your MySQL password
            database="parking"  # make sure this database exists
        )
        if mydb.is_connected():
            print("✅ Connected to MySQL database.")
            return mydb
        else:
            print("❌ Unable to connect to MySQL.")
            sys.exit(1)
    except Error as err:
        print("❌ Error connecting to MySQL: {}".format(err))
        sys.exit(1)


# ----------------------------------------------------
# Add Parking Record
# ----------------------------------------------------
def Add_Record(mydb):
    try:
        cursor = mydb.cursor()
        id1 = int(input("Enter the Parking ID: "))
        pname1 = input("Enter the Parking Name: ")
        level1 = input("Enter level of parking: ")
        freespace1 = input("Is there any freespace (YES/NO): ").strip().upper()
        vehicleno1 = int(input("Enter the Vehicle Number (numeric ID): "))
        nod1 = int(input("Enter total number of days for parking: "))

        # Check if vehicle exists
        cursor.execute("SELECT vid FROM vehicle WHERE vid = %s", (vehicleno1,))
        if not cursor.fetchone():
            print("❌ Vehicle ID does not exist. Please add the vehicle first.")
            return

        payment = nod1 * 20  # ₹20 per day

        sql = """
            INSERT INTO parkmaster12(pid, pnm, level, freespace, vehicleno, nod, payment)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        cursor.execute(sql, (id1, pname1, level1, freespace1, vehicleno1, nod1, payment))
        mydb.commit()
        print("✅ Parking record added successfully!")
    except Error as e:
        print("❌ Database Error: {}".format(e))
    except ValueError:
        print("❌ Invalid numeric input.")


# ----------------------------------------------------
# View Parking Records
# ----------------------------------------------------
def Rec_View(mydb):
    cursor = mydb.cursor()
    print("\nSelect the search criteria:")
    print("1. Parking ID")
    print("2. Parking Name")
    print("3. Level")
    print("4. View All")

    try:
        ch = int(input("Enter choice: "))
    except ValueError:
        print("❌ Invalid input.")
        return

    try:
        if ch == 1:
            s = int(input("Enter Parking ID: "))
            cursor.execute("SELECT * FROM parkmaster12 WHERE pid=%s", (s,))
        elif ch == 2:
            s = input("Enter Parking Name: ")
            cursor.execute("SELECT * FROM parkmaster12 WHERE pnm=%s", (s,))
        elif ch == 3:
            s = input("Enter Level: ")
            cursor.execute("SELECT * FROM parkmaster12 WHERE level=%s", (s,))
        elif ch == 4:
            cursor.execute("SELECT * FROM parkmaster12")
        else:
            print("❌ Invalid choice!")
            return

        rows = cursor.fetchall()
        if not rows:
            print("⚠ No records found.")
        else:
            print("\n(Parking ID, Name, Level, FreeSpace, Vehicle No, Days, Payment)")
            for r in rows:
                print(r)
    except Error as e:
        print("❌ Database Error: {}".format(e))


# ----------------------------------------------------
# Add Vehicle Details
# ----------------------------------------------------
def Vehicle_Detail(mydb):
    try:
        cursor = mydb.cursor()
        vid1 = int(input("Enter Vehicle ID: "))
        vnm1 = input("Enter Vehicle Name/Model Name: ")
        dateofpur1 = input("Enter Date of Purchase (YYYY-MM-DD): ")

        sql = "INSERT INTO vehicle(vid, vnm, dateofpur) VALUES (%s, %s, %s)"
        cursor.execute(sql, (vid1, vnm1, dateofpur1))
        mydb.commit()
        print("✅ Vehicle record added successfully!")
    except Error as e:
        print("❌ Database Error: {}".format(e))
    except ValueError:
        print("❌ Invalid input for ID.")


# ----------------------------------------------------
# View Vehicle + Parking Joined Details
# ----------------------------------------------------
def Vehicle_View(mydb):
    try:
        cursor = mydb.cursor()
        vid1 = int(input("Enter Vehicle ID to view details: "))

        sql = """
            SELECT v.vid, v.vnm, v.dateofpur, p.pid, p.pnm, p.vehicleno
            FROM vehicle AS v
            LEFT JOIN parkmaster12 AS p ON v.vid = p.vehicleno
            WHERE v.vid = %s
        """
        cursor.execute(sql, (vid1,))
        rows = cursor.fetchall()

        if rows:
            print("\nVehicle Details:")
            for row in rows:
                print(row)
        else:
            print("⚠ No matching records found.")
    except Error as e:
        print("❌ Database Error: {}".format(e))
    except ValueError:
        print("❌ Invalid input for Vehicle ID.")


# ----------------------------------------------------
# Remove Vehicle Record
# ----------------------------------------------------
def remove(mydb):
    try:
        cursor = mydb.cursor()
        vid1 = int(input("Enter Vehicle ID to delete: "))
        cursor.execute("DELETE FROM vehicle WHERE vid=%s", (vid1,))
        mydb.commit()
        if cursor.rowcount > 0:
            print("✅ Vehicle record removed successfully.")
        else:
            print("⚠ No record found with that Vehicle ID.")
    except Error as e:
        print("❌ Database Error: {}".format(e))
    except ValueError:
        print("❌ Invalid input for Vehicle ID.")


# ----------------------------------------------------
# Main Menu
# ----------------------------------------------------
def Menu():
    mydb = connect_db()
    try:
        while True:
            print("\n====== 🚗 Parking Management System ======")
            print("1. Add Parking Detail")
            print("2. View Parking Detail")
            print("3. Add Vehicle Detail")
            print("4. Remove Vehicle Record")
            print("5. View Vehicle Details")
            print("6. Exit")

            try:
                choice = int(input("Enter your choice: "))
            except ValueError:
                print("❌ Please enter a valid number.")
                continue

            if choice == 1:
                Add_Record(mydb)
            elif choice == 2:
                Rec_View(mydb)
            elif choice == 3:
                Vehicle_Detail(mydb)
            elif choice == 4:
                remove(mydb)
            elif choice == 5:
                Vehicle_View(mydb)
            elif choice == 6:
                print("👋 Exiting... Goodbye!")
                break
            else:
                print("❌ Invalid choice, please try again.")
    finally:
        if mydb and mydb.is_connected():
            mydb.close()
            print("🔒 Database connection closed.")


if __name__ == "__main__":
    Menu()
