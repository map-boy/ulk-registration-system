#include "student.h"

int main() {
    int choice;

    do {
        cout << "==============================" << endl;
        cout << "  Student Registration System " << endl;
        cout << "==============================" << endl;
        cout << "1. Add Student"                 << endl;
        cout << "2. Display All Students"        << endl;
        cout << "3. Search Student"              << endl;
        cout << "4. Delete Student"              << endl;
        cout << "5. Exit"                        << endl;
        cout << "------------------------------" << endl;
        cout << "Enter choice: ";
        cin  >> choice;

        switch (choice) {
            case 1: addStudent();      break;
            case 2: displayStudents(); break;
            case 3: searchStudent();   break;
            case 4: deleteStudent();   break;
            case 5: cout << "Goodbye!" << endl; break;
            default: cout << "Invalid choice." << endl;
        }

    } while (choice != 5);

    return 0;
}
