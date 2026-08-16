# PrivacyGraph Scan Report

Repository: `C:\Users\suraj\Downloads\hounddog-test-python-app-main\hounddog-test-python-app-main`
Python files scanned: 12

## Summary

| Severity | Count |
| --- | ---: |
| Critical | 0 |
| High | 0 |
| Medium | 54 |
| Low | 0 |

## Semgrep Taint Scan

- Status: completed
- Executable: `C:\Users\suraj\OneDrive\Documents\MY_Projects\DPDP\venv\Scripts\semgrep.EXE`
- Exit code: 0
- Findings: 0
- Diagnostic: `Paths that match both --include and --exclude will be skipped by Semgrep.
               
               
┌─────────────┐
│ Scan Status │
└─────────────┘
  Scanning 12 files tracked by git with 1 Code rule:
  Scanning 12 files.
                
                
┌──────────────┐
│ Scan Summary │
└───`

## Findings

### 1. date_of_birth (Medium)

- Location: `pages/1_Patient_Management.py:34`
- Match: field_name (`da********th`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 2. date_of_birth (Medium)

- Location: `pages/1_Patient_Management.py:35`
- Match: field_name (`Da********th`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 3. phone_india (Medium)

- Location: `pages/1_Patient_Management.py:44`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 4. email (Medium)

- Location: `pages/1_Patient_Management.py:45`
- Match: value (`pa********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 5. email (Medium)

- Location: `pages/1_Patient_Management.py:45`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 6. address (Medium)

- Location: `pages/1_Patient_Management.py:46`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 7. phone_india (Medium)

- Location: `pages/1_Patient_Management.py:57`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 8. date_of_birth (Medium)

- Location: `pages/1_Patient_Management.py:68`
- Match: field_name (`da********th`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 9. date_of_birth (Medium)

- Location: `pages/1_Patient_Management.py:77`
- Match: field_name (`da********th`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 10. phone_india (Medium)

- Location: `pages/1_Patient_Management.py:79`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 11. email (Medium)

- Location: `pages/1_Patient_Management.py:80`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 12. address (Medium)

- Location: `pages/1_Patient_Management.py:81`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 13. phone_india (Medium)

- Location: `pages/1_Patient_Management.py:85`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 14. phone_india (Medium)

- Location: `pages/1_Patient_Management.py:101`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 15. date_of_birth (Medium)

- Location: `pages/1_Patient_Management.py:129`
- Match: field_name (`da********th`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 16. date_of_birth (Medium)

- Location: `pages/1_Patient_Management.py:195`
- Match: field_name (`Da********th`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 17. phone_india (Medium)

- Location: `pages/1_Patient_Management.py:197`
- Match: field_name (`Ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 18. email (Medium)

- Location: `pages/1_Patient_Management.py:198`
- Match: field_name (`Em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 19. address (Medium)

- Location: `pages/1_Patient_Management.py:202`
- Match: field_name (`Ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 20. phone_india (Medium)

- Location: `pages/1_Patient_Management.py:204`
- Match: field_name (`Ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 21. date_of_birth (Medium)

- Location: `pages/4_Analytics_Dashboard.py:547`
- Match: field_name (`Da********th`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 22. date_of_birth (Medium)

- Location: `scripts/seed_db.py:150`
- Match: field_name (`da********th`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 23. phone_india (Medium)

- Location: `scripts/seed_db.py:152`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 24. email (Medium)

- Location: `scripts/seed_db.py:153`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 25. address (Medium)

- Location: `scripts/seed_db.py:154`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 26. phone_india (Medium)

- Location: `scripts/seed_db.py:160`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 27. address (Medium)

- Location: `scripts/seed_db.py:260`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 28. date_of_birth (Medium)

- Location: `utils/data_manager.py:36`
- Match: field_name (`da********th`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 29. phone_india (Medium)

- Location: `utils/data_manager.py:38`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 30. email (Medium)

- Location: `utils/data_manager.py:39`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 31. address (Medium)

- Location: `utils/data_manager.py:40`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 32. phone_india (Medium)

- Location: `utils/data_manager.py:44`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 33. date_of_birth (Medium)

- Location: `utils/data_manager.py:286`
- Match: field_name (`da********th`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 34. date_of_birth (Medium)

- Location: `utils/data_manager.py:290`
- Match: field_name (`da********th`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 35. date_of_birth (Medium)

- Location: `utils/data_manager.py:291`
- Match: field_name (`da********th`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 36. date_of_birth (Medium)

- Location: `utils/data_manager.py:323`
- Match: field_name (`da********th`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 37. date_of_birth (Medium)

- Location: `utils/data_manager.py:327`
- Match: field_name (`da********th`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 38. date_of_birth (Medium)

- Location: `utils/data_manager.py:328`
- Match: field_name (`da********th`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 39. date_of_birth (Medium)

- Location: `utils/data_manager.py:419`
- Match: field_name (`da********th`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 40. phone_india (Medium)

- Location: `utils/data_manager.py:421`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 41. email (Medium)

- Location: `utils/data_manager.py:422`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 42. date_of_birth (Medium)

- Location: `utils/data_manager.py:520`
- Match: field_name (`da********th`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 43. phone_india (Medium)

- Location: `utils/data_manager.py:522`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 44. email (Medium)

- Location: `utils/data_manager.py:523`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 45. date_of_birth (Medium)

- Location: `utils/database.py:28`
- Match: field_name (`da********th`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 46. phone_india (Medium)

- Location: `utils/database.py:30`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 47. email (Medium)

- Location: `utils/database.py:31`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 48. address (Medium)

- Location: `utils/database.py:32`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 49. phone_india (Medium)

- Location: `utils/database.py:36`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 50. date_of_birth (Medium)

- Location: `utils/database.py:50`
- Match: field_name (`da********th`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 51. phone_india (Medium)

- Location: `utils/database.py:52`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 52. email (Medium)

- Location: `utils/database.py:53`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 53. address (Medium)

- Location: `utils/database.py:54`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 54. phone_india (Medium)

- Location: `utils/database.py:58`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

