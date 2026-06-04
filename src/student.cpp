#include "student.h"

Student students[50];
int count = 0;

void addStudent() {
    cout << "Enter ID     : "; cin >> students[count].id;
    cout << "Enter Name   : "; cin.ignore(); getline(cin, students[count].name);
    cout << "Enter Course : "; getline(cin, students[count].course);
    count++;
    cout << "Student added successfully!" << endl;
}

void displayStudents() {
    if (count == 0) {
        cout << "No students found." << endl;
        return;
    }
    for (int i = 0; i < count; i++) {
        cout << "ID: " << students[i].id
             << "  Name: "   << students[i].name
             << "  Course: " << students[i].course << endl;
    }
}

void searchStudent() {
    int id;
    cout << "Enter ID to search: "; cin >> id;
    for (int i = 0; i < count; i++) {
        if (students[i].id == id) {
            cout << "ID: " << students[i].id
                 << "  Name: "   << students[i].name
                 << "  Course: " << students[i].course << endl;
            return;
        }
    }
    cout << "Student not found." << endl;
}

void deleteStudent() {
    int id;
    cout << "Enter ID to delete: "; cin >> id;
    for (int i = 0; i < count; i++) {
        if (students[i].id == id) {
            for (int j = i; j < count - 1; j++) {
                students[j] = students[j + 1];
            }
            count--;
            cout << "Student deleted successfully!" << endl;
            return;
        }
    }
    cout << "Student not found." << endl;
}
