#ifndef STUDENT_H
#define STUDENT_H
#endif

#include <iostream>
#include <string>
using namespace std;

struct Student {
    int    id;
    string name;
    string course;
};

void addStudent();
void displayStudents();
void searchStudent();
void deleteStudent();
