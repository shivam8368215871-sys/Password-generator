#include <stdio.h>
#include <stdlib.h>

struct Student
{
    int id;
    char name[50];
    int age;
    char course[50];
    float marks;

    struct Student *next;  //this is a pointer
};

struct Student *head = NULL;

void addStudent()
{
    struct Student *newStudent;

    newStudent = (struct Student *)malloc(sizeof(struct Student));

    printf("Enter Student ID: ");
    scanf("%d", &newStudent->id);

        printf("Enter Name: ");
        scanf("%s", newStudent->name);

        printf("Enter Age: ");
        scanf("%d", &newStudent->age);

        printf("Enter Course: ");
        scanf("%s", newStudent->course);

        printf("Enter Marks: ");
        scanf("%f", &newStudent->marks);

        newStudent->next = NULL;

        head = newStudent;

        printf("\nStudent Added Successfully!\n");
}

void displayStudents()
{
    struct Student *temp;

    if(head == NULL)
    {
        printf("\nNo Students Found\n");
        return;
    }

    temp = head;

    printf("\n===== STUDENT RECORDS =====\n");

    while(temp != NULL)
    {
        printf("\nID: %d\n", temp->id);
        printf("Name: %s\n", temp->name);
        printf("Age: %d\n", temp->age);
        printf("Course: %s\n", temp->course);
        printf("Marks: %.2f\n", temp->marks);

        temp = temp->next;
    }
}

void searchStudent()
    {
        int id;
        int found = 0;

        struct Student *temp = head;

        if(head == NULL)
        {
            printf("\nNo students Available\n");
            return;
        }

        printf("\nEnter Students ID to Search: "); 
        scanf("%d", &id);

        while(temp != NULL)
        {
            if(temp->id == id)
            {
                printf("\nStudent Found\n");

                printf("ID: %d\n", temp->id);
                printf("Name: %s\n", temp->name);
                printf("Age: %d\n", temp->age);
                printf("Course: %s\n", temp->course);
                printf("Marks: %.2f\n", temp->marks);

                found = 1;
                break;
            }
            
            temp = temp->next;
        }

        if(found == 0)
        {
            printf("\nStudent Not Found\n");
        }
    }

    void deleteStudent()
        {
            int id;

            struct Student *temp = head;
            struct Student *prev = NULL;

            if(head == NULL)
            {
                printf("\nNo Students Available\n");
                return;
            }

            printf("\nEnter Student ID to Delete: ");
            scanf("%d", &id);

            //FIRST NODE DELETE
            if(head->id == id)
            {
                temp = head;
                head = head->next;

                free(temp);

                printf("\nStudent Deleted successfully\n");
                return;
            }

            while(temp != NULL && temp->id != id)
            {
                prev = temp;
                temp = temp->next;
            }

            if(temp == NULL)
            {
                printf("\nStudent Not Found\n");
                return;
            }

            prev->next = temp->next;

            free(temp);

            printf("\nStudent Deleted Successfully\n");
        }
        void updateStudent()
        {
            int id;
            int found = 0;

            struct Student *temp = head;

            if(head == NULL)
            {
                printf("\nNo Students Available\n");
                return;
            }

            printf("\nEnter Student ID to Update: ");
            scanf("%d", &id);

            while(temp != NULL)
            {
                if(temp->id == id)
                {
                    printf("Enter New Name: ");
                    scanf("%s", temp->name);

                    printf("Enter New Age: ");
                    scanf("%d", &temp->age);

                    printf("Enter New Course: ");
                    scanf("%s", temp->course);

                    printf("Enter New Marks: ");
                    scanf("%f", &temp->marks);

                    printf("\nStudent Updates Successfully\n");

                    found = 1;
                    break;
                }

                temp = temp->next;
            }

            if(found == 0)
            {
                printf("\nStudent Not Found\n");
            }
            else
            {
                printf("\nStudent Updated Successfully\n");
            }
        }
        void saveToFile()
        {
            FILE *fp;
            struct Student *temp = head;

            fp = fopen("students.txt", "w");

                if(fp ==NULL)
                {
                printf("File Could Not Be Opened\n");
                return;
                }

                while(temp !=NULL)
                {
                fprintf(fp, "%d %s %d %s %.2f\n",
                temp->id,
                temp->name,
                temp->age,
                temp->course,
                temp->marks);
                
                temp = temp->next;
                }

                fclose(fp);
                
                printf("\nData Saved Successfully\n");
            }

            void loadFromFile()
            {
                FILE *fp;

                fp = fopen("students.txt", "r");

                if(fp == NULL)
                {
                    return;
                }

                while(1)
                {
                    struct Student *newStudent;

                    newStudent = (struct Student *)malloc(sizeof(struct Student));

                    if(fscanf(fp, "%d %s %d %s %f",
                        &newStudent->id,
                        newStudent->name,
                        &newStudent->age,
                        newStudent->course,
                        &newStudent->marks) !=5)
                        {
                        free(newStudent);
                        break;
                        }

                        newStudent->next = NULL;

                        if(head == NULL)
                        {
                            head = newStudent;
                        }
                        else
                        {
                            struct Student *temp = head;

                            while(temp->next != NULL)
                            {
                                temp = temp->next;
                            }

                            temp->next = newStudent;
                        }
                }

                fclose(fp);
            }

int main()
{
    int choice;

    loadFromFile();

    while(1)
    {
        printf("\n===== STUDENT MANAGEMENT SYSTEM =====\n");

        printf("1. Add Students\n");
        printf("2. Display Students\n");
        printf("3. Search Student\n");
        printf("4. Delete Student\n");
        printf("5. Update Student\n");
        printf("6. Exit\n");

        printf("Enter Your Choice: ");
        scanf("%d", &choice);

        switch(choice)
        {
            case 1:
            addStudent();
            break;

            case 2:
            displayStudents();
            break;

            case 3:
            searchStudent();
            break;

            case 4:
            deleteStudent();
            break;

            case 5:
            updateStudent();
            break;

            case 6: 
            printf("Exiting program...\n");
            return 0;

            default:
            printf("Invalid Choice\n");
        }
    }

}