(venv) PS C:\Users\myxot\Downloads\test> python main.py --files math.csv physics.csv programming.csv --report median-coffee 
+-------------------+-----------------+
| student           |   median_coffee |
+===================+=================+
| Иван Кузнецов     |             700 |
+-------------------+-----------------+
| Дмитрий Морозов   |             610 |
+-------------------+-----------------+
| Михаил Павлов     |             590 |
+-------------------+-----------------+
| Никита Соловьев   |             560 |
| Алексей Смирнов   |             530 |
+-------------------+-----------------+
| Сергей Козлов     |             480 |
+-------------------+-----------------+
| Павел Новиков     |             450 |
+-------------------+-----------------+
| Артем Григорьев   |             420 |
+-------------------+-----------------+
| Елена Волкова     |             340 |
+-------------------+-----------------+
| Дарья Петрова     |             310 |
+-------------------+-----------------+
| Татьяна Васильева |             270 |
+-------------------+-----------------+
| Анна Белова       |             210 |
+-------------------+-----------------+
| Ольга Новикова    |             200 |
+-------------------+-----------------+
| Виктория Федорова |             150 |
+-------------------+-----------------+
| Мария Соколова    |             140 |
+-------------------+-----------------+
(venv) PS C:\Users\myxot\Downloads\test> pytest
============================================================================ test session starts =============================================================================
platform win32 -- Python 3.14.3, pytest-9.0.2, pluggy-1.6.0 -- C:\Users\myxot\Downloads\test\venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\myxot\Downloads\test
configfile: pyproject.toml
testpaths: tests
plugins: cov-7.0.0
collected 17 items

tests/test_reports.py::TestStudentRecord::test_create_record PASSED                                                                                                     [  5%] 
tests/test_reports.py::TestMedianCoffeeReport::test_report_name PASSED                                                                                                  [ 11%] 
tests/test_reports.py::TestMedianCoffeeReport::test_report_columns PASSED                                                                                               [ 17%] 
tests/test_reports.py::TestMedianCoffeeReport::test_generate_single_student PASSED                                                                                      [ 23%] 
tests/test_reports.py::TestMedianCoffeeReport::test_generate_multiple_students PASSED                                                                                   [ 29%] 
tests/test_reports.py::TestMedianCoffeeReport::test_generate_sorted_descending PASSED                                                                                   [ 35%] 
tests/test_reports.py::TestMedianCoffeeReport::test_generate_even_count_median PASSED                                                                                   [ 41%] 
tests/test_reports.py::TestReportRegistry::test_register_report PASSED                                                                                                  [ 47%] 
tests/test_reports.py::TestReportRegistry::test_get_existing_report PASSED                                                                                              [ 52%] 
tests/test_reports.py::TestReportRegistry::test_get_nonexistent_report PASSED                                                                                           [ 58%] 
tests/test_reports.py::TestReportRegistry::test_list_reports PASSED                                                                                                     [ 64%] 
tests/test_reports.py::TestMain::test_read_csv_files PASSED                                                                                                             [ 70%]
tests/test_reports.py::TestMain::test_read_multiple_csv_files PASSED                                                                                                    [ 76%] 
tests/test_reports.py::TestMain::test_read_nonexistent_file PASSED                                                                                                      [ 82%] 
tests/test_reports.py::TestReportRegistry::test_get_existing_report PASSED                                                                                              [ 52%] 
tests/test_reports.py::TestReportRegistry::test_get_nonexistent_report PASSED                                                                                           [ 58%] 
tests/test_reports.py::TestReportRegistry::test_list_reports PASSED                                                                                                     [ 64%] 
tests/test_reports.py::TestMain::test_read_csv_files PASSED                                                                                                             [ 70%] 
tests/test_reports.py::TestMain::test_read_multiple_csv_files PASSED                                                                                                    [ 76%] 
tests/test_reports.py::TestMain::test_read_nonexistent_file PASSED                                                                                                      [ 82%] 
tests/test_reports.py::TestReportRegistry::test_get_nonexistent_report PASSED                                                                                           [ 58%] 
tests/test_reports.py::TestReportRegistry::test_list_reports PASSED                                                                                                     [ 64%] 
tests/test_reports.py::TestMain::test_read_csv_files PASSED                                                                                                             [ 70%] 
tests/test_reports.py::TestMain::test_read_multiple_csv_files PASSED                                                                                                    [ 76%] 
tests/test_reports.py::TestMain::test_read_nonexistent_file PASSED                                                                                                      [ 82%] 
tests/test_reports.py::TestReportRegistry::test_list_reports PASSED                                                                                                     [ 64%] 
tests/test_reports.py::TestMain::test_read_csv_files PASSED                                                                                                             [ 70%] 
tests/test_reports.py::TestMain::test_read_multiple_csv_files PASSED                                                                                                    [ 76%] 
tests/test_reports.py::TestMain::test_read_nonexistent_file PASSED                                                                                                      [ 82%] 
tests/test_reports.py::TestMain::test_display_report_empty PASSED                                                                                                       [ 88%] 
tests/test_reports.py::TestMain::test_display_report_with_data PASSED                                                                                                   [ 94%] 
tests/test_reports.py::TestMain::test_read_multiple_csv_files PASSED                                                                                                    [ 76%] 
tests/test_reports.py::TestMain::test_read_nonexistent_file PASSED                                                                                                      [ 82%] 
tests/test_reports.py::TestMain::test_display_report_empty PASSED                                                                                                       [ 88%] 
tests/test_reports.py::TestMain::test_display_report_with_data PASSED                                                                                                   [ 94%] 
tests/test_reports.py::TestIntegration::test_full_pipeline PASSED                                                                                                       [100%] 
tests/test_reports.py::TestMain::test_display_report_empty PASSED                                                                                                       [ 88%] 
tests/test_reports.py::TestMain::test_display_report_with_data PASSED                                                                                                   [ 94%] 
tests/test_reports.py::TestIntegration::test_full_pipeline PASSED                                                                                                       [100%] 

tests/test_reports.py::TestIntegration::test_full_pipeline PASSED                                                                                                       [100%] 

=============================================================================== tests coverage =============================================================================== 

=============================================================================== tests coverage =============================================================================== 
______________________________________________________________ coverage: platform win32, python 3.14.3-final-0 _______________________________________________________________ 
=============================================================================== tests coverage =============================================================================== 
______________________________________________________________ coverage: platform win32, python 3.14.3-final-0 _______________________________________________________________ 

______________________________________________________________ coverage: platform win32, python 3.14.3-final-0 _______________________________________________________________ 

Name                       Stmts   Miss  Cover

Name                       Stmts   Miss  Cover
----------------------------------------------
Name                       Stmts   Miss  Cover
----------------------------------------------
----------------------------------------------
main.py                       57     27    53%
main.py                       57     27    53%
reports\__init__.py            3      0   100%
reports\base.py               29      3    90%
reports\median_coffee.py      20      0   100%
reports\median_coffee.py      20      0   100%
----------------------------------------------
TOTAL                        109     30    72%
============================================================================= 17 passed in 0.16s ============================================================================= 
(venv) PS C:\Users\myxot\Downloads\test>
