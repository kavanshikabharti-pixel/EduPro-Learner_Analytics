CREATE DATABASE EduPro;
USE EduPro;
SELECT DATABASE();
USE EduPro;

SELECT COUNT(*)
FROM EduPro_Master_Dataset;
SELECT
    Gender,
    COUNT(*) AS Total_Enrollments
FROM EduPro_Master_Dataset
GROUP BY Gender;
SELECT
    CourseCategory,
    COUNT(*) AS Total_Enrollments
FROM EduPro_Master_Dataset
GROUP BY CourseCategory
ORDER BY Total_Enrollments DESC;
SELECT
    MONTH(TransactionDate) AS Month_Number,
    MONTHNAME(TransactionDate) AS Month_Name,
    ROUND(SUM(Amount), 2) AS Total_Revenue
FROM EduPro_Master_Dataset
GROUP BY
    MONTH(TransactionDate),
    MONTHNAME(TransactionDate)
ORDER BY Month_Number;
SELECT
    CourseType,
    COUNT(*) AS Total_Enrollments,
    ROUND(SUM(Amount), 2) AS Total_Revenue,
    ROUND(AVG(Amount), 2) AS Average_Amount
FROM EduPro_Master_Dataset
GROUP BY CourseType;
SELECT
    AgeGroup,
    COUNT(*) AS Total_Enrollments
FROM EduPro_Master_Dataset
GROUP BY AgeGroup
ORDER BY AgeGroup;
SELECT
    Gender,
    COUNT(*) AS Total_Enrollments,
    ROUND(SUM(Amount), 2) AS Total_Revenue,
    ROUND(AVG(Amount), 2) AS Average_Amount
FROM EduPro_Master_Dataset
GROUP BY Gender;
SELECT
    CourseName,
    COUNT(*) AS Total_Enrollments
FROM EduPro_Master_Dataset
GROUP BY CourseName
ORDER BY Total_Enrollments DESC
LIMIT 10;
SELECT
    CourseCategory,
    COUNT(*) AS Total_Enrollments,
    ROUND(SUM(Amount), 2) AS Total_Revenue
FROM EduPro_Master_Dataset
GROUP BY CourseCategory
ORDER BY Total_Revenue DESC;
SELECT
    CourseLevel,
    COUNT(*) AS Total_Enrollments,
    ROUND(SUM(Amount), 2) AS Total_Revenue,
    ROUND(AVG(Amount), 2) AS Average_Amount
FROM EduPro_Master_Dataset
GROUP BY CourseLevel
ORDER BY Total_Enrollments DESC;
SELECT
    MONTH(TransactionDate) AS Month_Number,
    MONTHNAME(TransactionDate) AS Month_Name,
    COUNT(*) AS Total_Enrollments
FROM EduPro_Master_Dataset
GROUP BY
    MONTH(TransactionDate),
    MONTHNAME(TransactionDate)
ORDER BY Month_Number;
SELECT
    TeacherName,
    Expertise,
    COUNT(*) AS Total_Enrollments
FROM EduPro_Master_Dataset
GROUP BY TeacherID, TeacherName, Expertise
ORDER BY Total_Enrollments DESC
LIMIT 10;
SELECT
    TeacherName,
    YearsOfExperience,
    TeacherRating
FROM EduPro_Master_Dataset
GROUP BY
    TeacherID,
    TeacherName,
    YearsOfExperience,
    TeacherRating
ORDER BY YearsOfExperience DESC;
SELECT
    ROUND(AVG(YearsOfExperience), 2) AS Average_Experience,
    ROUND(AVG(TeacherRating), 2) AS Average_Teacher_Rating
FROM (
    SELECT DISTINCT
        TeacherID,
        YearsOfExperience,
        TeacherRating
    FROM EduPro_Master_Dataset
) AS TeacherData;
SELECT
    ROUND(
        (
            COUNT(*) * SUM(YearsOfExperience * TeacherRating)
            - SUM(YearsOfExperience) * SUM(TeacherRating)
        ) /
        SQRT(
            (
                COUNT(*) * SUM(YearsOfExperience * YearsOfExperience)
                - POW(SUM(YearsOfExperience), 2)
            ) *
            (
                COUNT(*) * SUM(TeacherRating * TeacherRating)
                - POW(SUM(TeacherRating), 2)
            )
        ), 3
    ) AS Experience_Rating_Correlation
FROM (
    SELECT DISTINCT
        TeacherID,
        YearsOfExperience,
        TeacherRating
    FROM EduPro_Master_Dataset
) AS TeacherData;
SELECT
    ROUND(AVG(CourseRating), 2) AS Average_Course_Rating,
    ROUND(MAX(CourseRating), 2) AS Highest_Course_Rating,
    ROUND(MIN(CourseRating), 2) AS Lowest_Course_Rating
FROM EduPro_Master_Dataset;
SELECT
    CourseName,
    ROUND(AVG(CourseRating), 2) AS Course_Rating
FROM EduPro_Master_Dataset
GROUP BY CourseID, CourseName
ORDER BY Course_Rating DESC
LIMIT 10;
SELECT
    CourseName,
    ROUND(AVG(CourseRating), 2) AS Course_Rating,
    COUNT(*) AS Total_Enrollments
FROM EduPro_Master_Dataset
GROUP BY CourseID, CourseName
ORDER BY Total_Enrollments DESC
LIMIT 10;
SELECT
    ROUND(
        (
            COUNT(*) * SUM(CourseRating * Total_Enrollments)
            - SUM(CourseRating) * SUM(Total_Enrollments)
        ) /
        SQRT(
            (
                COUNT(*) * SUM(CourseRating * CourseRating)
                - POW(SUM(CourseRating), 2)
            ) *
            (
                COUNT(*) * SUM(Total_Enrollments * Total_Enrollments)
                - POW(SUM(Total_Enrollments), 2)
            )
        ), 3
    ) AS Rating_Enrollment_Correlation
FROM (
    SELECT
        CourseID,
        AVG(CourseRating) AS CourseRating,
        COUNT(*) AS Total_Enrollments
    FROM EduPro_Master_Dataset
    GROUP BY CourseID
) AS CourseData;
SELECT
    PaymentMethod,
    COUNT(*) AS Total_Transactions,
    ROUND(SUM(Amount), 2) AS Total_Revenue,
    ROUND(AVG(Amount), 2) AS Average_Amount
FROM EduPro_Master_Dataset
GROUP BY PaymentMethod
ORDER BY Total_Revenue DESC;
SELECT
    COUNT(*) AS Total_Transactions,
    ROUND(SUM(Amount), 2) AS Total_Revenue,
    ROUND(AVG(Amount), 2) AS Average_Transaction_Amount
FROM EduPro_Master_Dataset;
SELECT
    TeacherName,
    Expertise,
    COUNT(*) AS Total_Enrollments,
    ROUND(AVG(TeacherRating), 2) AS Average_Teacher_Rating
FROM EduPro_Master_Dataset
GROUP BY TeacherName, Expertise
ORDER BY Total_Enrollments DESC;