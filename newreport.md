# PrivacyGraph Scan Report

Repository: `C:\Users\suraj\Downloads\django-DefectDojo-master\django-DefectDojo-master`
Python files scanned: 1762

## Summary

| Severity | Count |
| --- | ---: |
| Critical | 0 |
| High | 22 |
| Medium | 772 |
| Low | 754 |

## Semgrep Taint Scan

- Status: completed
- Executable: `C:\Users\suraj\OneDrive\Documents\MY_Projects\DPDP\venv\Scripts\semgrep.EXE`
- Exit code: 0
- Findings: 0
- Diagnostic: `Paths that match both --include and --exclude will be skipped by Semgrep.
               
               
┌─────────────┐
│ Scan Status │
└─────────────┘
  Scanning 1686 files tracked by git with 1 Code rule:
  Scanning 1686 files.
                
                
┌──────────────┐
│ Scan Summary │
`

## Findings

### 1. address (High)

- Location: `dojo/forms.py:278`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: Propagated flow: `dojo/forms.py:278` -> `dojo/forms.py:478`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 2. aadhaar (High)

- Location: `dojo/importers/default_reimporter.py:650`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: Propagated flow: `dojo/importers/default_reimporter.py:650` -> `dojo/importers/default_reimporter.py:896`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 3. full_name (High)

- Location: `dojo/jira/helper.py:462`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `dojo/jira/helper.py:462` -> `dojo/jira/helper.py:1992`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 4. full_name (High)

- Location: `dojo/jira/views.py:272`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `dojo/jira/views.py:272`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 5. full_name (High)

- Location: `dojo/jira/views.py:357`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `dojo/jira/views.py:357` -> `dojo/jira/views.py:520`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 6. address (High)

- Location: `dojo/notifications/helper.py:396`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: Propagated flow: `dojo/notifications/helper.py:396` -> `dojo/notifications/helper.py:398`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 7. address (High)

- Location: `dojo/notifications/helper.py:398`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: Direct exposure at `dojo/notifications/helper.py:398`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 8. email (High)

- Location: `dojo/notifications/helper.py:398`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: Direct exposure at `dojo/notifications/helper.py:398`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 9. email (High)

- Location: `dojo/notifications/helper.py:405`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: Propagated flow: `dojo/notifications/helper.py:405` -> `dojo/notifications/helper.py:414`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 10. email (High)

- Location: `dojo/notifications/helper.py:413`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: Direct exposure at `dojo/notifications/helper.py:413`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 11. email (High)

- Location: `dojo/notifications/helper.py:414`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: Direct exposure at `dojo/notifications/helper.py:414`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 12. email (High)

- Location: `dojo/notifications/helper.py:417`
- Match: field_name (`Em*il`)
- Validator confirmed: no
- Flow trace: Direct exposure at `dojo/notifications/helper.py:417`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 13. email (High)

- Location: `dojo/notifications/helper.py:873`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: Direct exposure at `dojo/notifications/helper.py:873`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 14. email (High)

- Location: `dojo/notifications/helper.py:877`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: Direct exposure at `dojo/notifications/helper.py:877`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 15. address (High)

- Location: `dojo/product_announcements.py:19`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: Propagated flow: `dojo/product_announcements.py:19` -> `dojo/product_announcements.py:62`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 16. email (High)

- Location: `dojo/settings/settings.dist.py:848`
- Match: field_name (`EM*IL`)
- Validator confirmed: no
- Flow trace: Propagated flow: `dojo/settings/settings.dist.py:848` -> `dojo/settings/settings.dist.py:851`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 17. email (High)

- Location: `dojo/settings/settings.dist.py:851`
- Match: field_name (`EM*IL`)
- Validator confirmed: no
- Flow trace: Direct exposure at `dojo/settings/settings.dist.py:851`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 18. full_name (High)

- Location: `dojo/user/ui/views.py:65`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `dojo/user/ui/views.py:65` -> `dojo/user/ui/views.py:572`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 19. full_name (High)

- Location: `dojo/utils.py:1941`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `dojo/utils.py:1941`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 20. full_name (High)

- Location: `dojo/utils.py:1947`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `dojo/utils.py:1947`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 21. full_name (High)

- Location: `dojo/utils.py:1954`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `dojo/utils.py:1954`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 22. full_name (High)

- Location: `dojo/utils.py:1956`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `dojo/utils.py:1956`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 23. full_name (Medium)

- Location: `dojo/api_v2/views.py:537`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 24. address (Medium)

- Location: `dojo/auditlog/filters.py:51`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 25. address (Medium)

- Location: `dojo/auditlog/filters.py:78`
- Match: field_name (`Ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 26. full_name (Medium)

- Location: `dojo/auditlog/helpers.py:45`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 27. full_name (Medium)

- Location: `dojo/auditlog/helpers.py:46`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 28. full_name (Medium)

- Location: `dojo/auditlog/helpers.py:57`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 29. full_name (Medium)

- Location: `dojo/auditlog/helpers.py:128`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 30. phone_india (Medium)

- Location: `dojo/benchmark/models.py:10`
- Match: field_name (`Mo**le`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 31. full_name (Medium)

- Location: `dojo/benchmark/ui/views.py:72`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 32. full_name (Medium)

- Location: `dojo/context_processors.py:17`
- Match: field_name (`US****ME`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 33. full_name (Medium)

- Location: `dojo/db_migrations/0001_initial.py:19`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 34. phone_india (Medium)

- Location: `dojo/db_migrations/0001_initial.py:116`
- Match: field_name (`Mo**le`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 35. email (Medium)

- Location: `dojo/db_migrations/0001_initial.py:159`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 36. full_name (Medium)

- Location: `dojo/db_migrations/0001_initial.py:179`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 37. address (Medium)

- Location: `dojo/db_migrations/0001_initial.py:223`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 38. address (Medium)

- Location: `dojo/db_migrations/0001_initial.py:391`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 39. full_name (Medium)

- Location: `dojo/db_migrations/0001_initial.py:408`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 40. email (Medium)

- Location: `dojo/db_migrations/0001_initial.py:495`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 41. email (Medium)

- Location: `dojo/db_migrations/0001_initial.py:496`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 42. email (Medium)

- Location: `dojo/db_migrations/0001_initial.py:497`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 43. email (Medium)

- Location: `dojo/db_migrations/0001_initial.py:498`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 44. email (Medium)

- Location: `dojo/db_migrations/0001_initial.py:499`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 45. email (Medium)

- Location: `dojo/db_migrations/0001_initial.py:500`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 46. email (Medium)

- Location: `dojo/db_migrations/0001_initial.py:501`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 47. email (Medium)

- Location: `dojo/db_migrations/0001_initial.py:502`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 48. email (Medium)

- Location: `dojo/db_migrations/0001_initial.py:503`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 49. email (Medium)

- Location: `dojo/db_migrations/0001_initial.py:504`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 50. email (Medium)

- Location: `dojo/db_migrations/0001_initial.py:505`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 51. email (Medium)

- Location: `dojo/db_migrations/0001_initial.py:506`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 52. email (Medium)

- Location: `dojo/db_migrations/0001_initial.py:507`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 53. phone_india (Medium)

- Location: `dojo/db_migrations/0001_initial.py:556`
- Match: field_name (`mo**le`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 54. email (Medium)

- Location: `dojo/db_migrations/0001_initial.py:676`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 55. full_name (Medium)

- Location: `dojo/db_migrations/0001_initial.py:708`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 56. email (Medium)

- Location: `dojo/db_migrations/0001_initial.py:713`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 57. email (Medium)

- Location: `dojo/db_migrations/0001_initial.py:714`
- Match: value (`fr********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 58. email (Medium)

- Location: `dojo/db_migrations/0001_initial.py:714`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 59. email (Medium)

- Location: `dojo/db_migrations/0001_initial.py:715`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 60. address (Medium)

- Location: `dojo/db_migrations/0001_initial.py:720`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 61. full_name (Medium)

- Location: `dojo/db_migrations/0001_initial.py:801`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 62. full_name (Medium)

- Location: `dojo/db_migrations/0001_initial.py:802`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 63. phone_india (Medium)

- Location: `dojo/db_migrations/0001_initial.py:853`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 64. phone_india (Medium)

- Location: `dojo/db_migrations/0001_initial.py:854`
- Match: field_name (`Ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 65. full_name (Medium)

- Location: `dojo/db_migrations/0001_initial.py:855`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 66. full_name (Medium)

- Location: `dojo/db_migrations/0001_initial.py:856`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 67. address (Medium)

- Location: `dojo/db_migrations/0001_initial.py:857`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 68. email (Medium)

- Location: `dojo/db_migrations/0001_initial.py:857`
- Match: field_name (`Em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 69. full_name (Medium)

- Location: `dojo/db_migrations/0001_initial.py:857`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 70. full_name (Medium)

- Location: `dojo/db_migrations/0001_initial.py:859`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 71. address (Medium)

- Location: `dojo/db_migrations/0001_initial.py:867`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 72. address (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:59`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 73. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:59`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 74. full_name (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:65`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 75. phone_india (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:92`
- Match: field_name (`Mo**le`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 76. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:103`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 77. address (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:131`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 78. full_name (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:268`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 79. phone_india (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:372`
- Match: field_name (`mo**le`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 80. full_name (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:493`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 81. full_name (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:494`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 82. address (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:549`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 83. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:598`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 84. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:688`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 85. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:689`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 86. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:690`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 87. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:691`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 88. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:692`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 89. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:693`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 90. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:694`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 91. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:695`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 92. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:696`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 93. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:697`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 94. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:698`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 95. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:699`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 96. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:700`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 97. address (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:708`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 98. full_name (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:869`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 99. address (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:1076`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 100. phone_india (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:1119`
- Match: field_name (`mo**le`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 101. phone_india (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:1146`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 102. phone_india (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:1147`
- Match: field_name (`Ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 103. full_name (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:1148`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 104. full_name (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:1149`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 105. address (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:1150`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 106. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:1150`
- Match: field_name (`Em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 107. full_name (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:1150`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 108. full_name (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:1152`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 109. full_name (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:1231`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 110. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:1236`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 111. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:1237`
- Match: value (`fr********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 112. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:1237`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 113. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:1238`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 114. address (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:1243`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 115. address (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:1611`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 116. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:1611`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 117. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:1636`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 118. address (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:1641`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 119. full_name (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:1859`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 120. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:1906`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 121. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:1970`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 122. full_name (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:1994`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 123. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:2009`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 124. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:2014`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 125. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:2019`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 126. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:2024`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 127. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:2029`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 128. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:2034`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 129. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:2039`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 130. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:2044`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 131. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:2049`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 132. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:2054`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 133. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:2059`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 134. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:2064`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 135. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:2069`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 136. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:2074`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 137. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:2079`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 138. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:2802`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 139. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:2872`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 140. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:2917`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 141. email (Medium)

- Location: `dojo/db_migrations/0001_squashed_0090_index_duplicate_finding.py:2988`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 142. address (Medium)

- Location: `dojo/db_migrations/0006_django2_upgrade.py:29`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 143. phone_india (Medium)

- Location: `dojo/db_migrations/0006_django2_upgrade.py:124`
- Match: field_name (`mo**le`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 144. address (Medium)

- Location: `dojo/db_migrations/0006_django2_upgrade.py:184`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 145. phone_india (Medium)

- Location: `dojo/db_migrations/0006_django2_upgrade.py:199`
- Match: field_name (`Ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 146. phone_india (Medium)

- Location: `dojo/db_migrations/0006_django2_upgrade.py:203`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 147. phone_india (Medium)

- Location: `dojo/db_migrations/0006_django2_upgrade.py:204`
- Match: field_name (`Ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 148. address (Medium)

- Location: `dojo/db_migrations/0036_system_settings_email_address.py:15`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 149. email (Medium)

- Location: `dojo/db_migrations/0036_system_settings_email_address.py:15`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 150. address (Medium)

- Location: `dojo/db_migrations/0037_email_notification_overhaul.py:11`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 151. email (Medium)

- Location: `dojo/db_migrations/0037_email_notification_overhaul.py:11`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 152. email (Medium)

- Location: `dojo/db_migrations/0037_email_notification_overhaul.py:37`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 153. email (Medium)

- Location: `dojo/db_migrations/0038_timezone_update.py:8`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 154. address (Medium)

- Location: `dojo/db_migrations/0038_timezone_update.py:15`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 155. full_name (Medium)

- Location: `dojo/db_migrations/0045_slack_help_text.py:20`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 156. email (Medium)

- Location: `dojo/db_migrations/0048_sla_notifications.py:22`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 157. email (Medium)

- Location: `dojo/db_migrations/0055_notifications_jira_update_verbose_name.py:15`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 158. full_name (Medium)

- Location: `dojo/db_migrations/0057_ms_teams.py:30`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 159. email (Medium)

- Location: `dojo/db_migrations/0057_ms_teams.py:45`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 160. email (Medium)

- Location: `dojo/db_migrations/0057_ms_teams.py:50`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 161. email (Medium)

- Location: `dojo/db_migrations/0057_ms_teams.py:55`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 162. email (Medium)

- Location: `dojo/db_migrations/0057_ms_teams.py:60`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 163. email (Medium)

- Location: `dojo/db_migrations/0057_ms_teams.py:65`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 164. email (Medium)

- Location: `dojo/db_migrations/0057_ms_teams.py:70`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 165. email (Medium)

- Location: `dojo/db_migrations/0057_ms_teams.py:75`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 166. email (Medium)

- Location: `dojo/db_migrations/0057_ms_teams.py:80`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 167. email (Medium)

- Location: `dojo/db_migrations/0057_ms_teams.py:85`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 168. email (Medium)

- Location: `dojo/db_migrations/0057_ms_teams.py:90`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 169. email (Medium)

- Location: `dojo/db_migrations/0057_ms_teams.py:95`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 170. email (Medium)

- Location: `dojo/db_migrations/0057_ms_teams.py:100`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 171. email (Medium)

- Location: `dojo/db_migrations/0057_ms_teams.py:105`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 172. email (Medium)

- Location: `dojo/db_migrations/0057_ms_teams.py:110`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 173. email (Medium)

- Location: `dojo/db_migrations/0057_ms_teams.py:115`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 174. email (Medium)

- Location: `dojo/db_migrations/0069_risk_acceptance.py:62`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 175. email (Medium)

- Location: `dojo/db_migrations/0069_risk_acceptance.py:132`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 176. email (Medium)

- Location: `dojo/db_migrations/0071_product_type_enhancement.py:24`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 177. email (Medium)

- Location: `dojo/db_migrations/0074_notifications_close_engagement.py:17`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 178. address (Medium)

- Location: `dojo/db_migrations/0104_endpoint_userinfo_creation.py:38`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 179. email (Medium)

- Location: `dojo/db_migrations/0119_default_group_is_staff.py:26`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 180. address (Medium)

- Location: `dojo/db_migrations/0119_default_group_is_staff.py:27`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 181. email (Medium)

- Location: `dojo/db_migrations/0119_default_group_is_staff.py:27`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 182. address (Medium)

- Location: `dojo/db_migrations/0128_pytz_update.py:16`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 183. email (Medium)

- Location: `dojo/db_migrations/0135_email_from.py:13`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 184. email (Medium)

- Location: `dojo/db_migrations/0135_email_from.py:14`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 185. email (Medium)

- Location: `dojo/db_migrations/0135_email_from.py:18`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 186. email (Medium)

- Location: `dojo/db_migrations/0135_email_from.py:19`
- Match: value (`no********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 187. email (Medium)

- Location: `dojo/db_migrations/0136_default_group_help_text.py:10`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 188. email (Medium)

- Location: `dojo/db_migrations/0145_system_settings_default_group_email_pattern.py:15`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 189. address (Medium)

- Location: `dojo/db_migrations/0145_system_settings_default_group_email_pattern.py:16`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 190. email (Medium)

- Location: `dojo/db_migrations/0145_system_settings_default_group_email_pattern.py:16`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 191. email (Medium)

- Location: `dojo/db_migrations/0146_lead_optional.py:10`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 192. email (Medium)

- Location: `dojo/db_migrations/0148_default_notifications.py:17`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 193. email (Medium)

- Location: `dojo/db_migrations/0148_default_notifications.py:22`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 194. email (Medium)

- Location: `dojo/db_migrations/0148_default_notifications.py:27`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 195. email (Medium)

- Location: `dojo/db_migrations/0148_default_notifications.py:32`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 196. email (Medium)

- Location: `dojo/db_migrations/0148_default_notifications.py:37`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 197. email (Medium)

- Location: `dojo/db_migrations/0148_default_notifications.py:42`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 198. email (Medium)

- Location: `dojo/db_migrations/0148_default_notifications.py:47`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 199. email (Medium)

- Location: `dojo/db_migrations/0148_default_notifications.py:52`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 200. email (Medium)

- Location: `dojo/db_migrations/0148_default_notifications.py:57`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 201. email (Medium)

- Location: `dojo/db_migrations/0148_default_notifications.py:62`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 202. email (Medium)

- Location: `dojo/db_migrations/0148_default_notifications.py:67`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 203. email (Medium)

- Location: `dojo/db_migrations/0148_default_notifications.py:72`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 204. email (Medium)

- Location: `dojo/db_migrations/0148_default_notifications.py:77`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 205. email (Medium)

- Location: `dojo/db_migrations/0148_default_notifications.py:82`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 206. email (Medium)

- Location: `dojo/db_migrations/0148_default_notifications.py:87`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 207. email (Medium)

- Location: `dojo/db_migrations/0164_remove_system_settings_staff_user_email_pattern.py:15`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 208. email (Medium)

- Location: `dojo/db_migrations/0165_custom_sla.py:35`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 209. address (Medium)

- Location: `dojo/db_migrations/0168_alter_system_settings_time_zone.py:16`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 210. address (Medium)

- Location: `dojo/db_migrations/0177_alter_system_settings_time_zone.py:16`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 211. address (Medium)

- Location: `dojo/db_migrations/0184_remove_child_rule_parent_rule_delete_fieldrule_and_more.py:38`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 212. email (Medium)

- Location: `dojo/db_migrations/0184_remove_child_rule_parent_rule_delete_fieldrule_and_more.py:38`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 213. email (Medium)

- Location: `dojo/db_migrations/0191_alter_notifications_risk_acceptance_expiration.py:17`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 214. email (Medium)

- Location: `dojo/db_migrations/0192_notifications_scan_added_empty.py:17`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 215. email (Medium)

- Location: `dojo/db_migrations/0196_notifications_sla_breach_combined.py:17`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 216. email (Medium)

- Location: `dojo/db_migrations/0215_webhooks_notifications.py:28`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 217. email (Medium)

- Location: `dojo/db_migrations/0215_webhooks_notifications.py:33`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 218. email (Medium)

- Location: `dojo/db_migrations/0215_webhooks_notifications.py:38`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 219. email (Medium)

- Location: `dojo/db_migrations/0215_webhooks_notifications.py:43`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 220. email (Medium)

- Location: `dojo/db_migrations/0215_webhooks_notifications.py:48`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 221. email (Medium)

- Location: `dojo/db_migrations/0215_webhooks_notifications.py:53`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 222. email (Medium)

- Location: `dojo/db_migrations/0215_webhooks_notifications.py:58`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 223. email (Medium)

- Location: `dojo/db_migrations/0215_webhooks_notifications.py:63`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 224. email (Medium)

- Location: `dojo/db_migrations/0215_webhooks_notifications.py:68`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 225. email (Medium)

- Location: `dojo/db_migrations/0215_webhooks_notifications.py:73`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 226. email (Medium)

- Location: `dojo/db_migrations/0215_webhooks_notifications.py:78`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 227. email (Medium)

- Location: `dojo/db_migrations/0215_webhooks_notifications.py:83`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 228. email (Medium)

- Location: `dojo/db_migrations/0215_webhooks_notifications.py:88`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 229. email (Medium)

- Location: `dojo/db_migrations/0215_webhooks_notifications.py:93`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 230. email (Medium)

- Location: `dojo/db_migrations/0215_webhooks_notifications.py:98`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 231. email (Medium)

- Location: `dojo/db_migrations/0215_webhooks_notifications.py:103`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 232. email (Medium)

- Location: `dojo/db_migrations/0215_webhooks_notifications.py:108`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 233. email (Medium)

- Location: `dojo/db_migrations/0215_webhooks_notifications.py:113`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 234. full_name (Medium)

- Location: `dojo/db_migrations/0228_alter_jira_username_password.py:20`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 235. address (Medium)

- Location: `dojo/db_migrations/0228_alter_jira_username_password.py:21`
- Match: field_name (`Ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 236. email (Medium)

- Location: `dojo/db_migrations/0228_alter_jira_username_password.py:21`
- Match: field_name (`Em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 237. full_name (Medium)

- Location: `dojo/db_migrations/0228_alter_jira_username_password.py:21`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 238. full_name (Medium)

- Location: `dojo/db_migrations/0229_alter_finding_unique_id_from_tool.py:9`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 239. full_name (Medium)

- Location: `dojo/db_migrations/0243_pghistory_models.py:33`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 240. full_name (Medium)

- Location: `dojo/db_migrations/0243_pghistory_models.py:56`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 241. address (Medium)

- Location: `dojo/db_migrations/0243_pghistory_models.py:59`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 242. email (Medium)

- Location: `dojo/db_migrations/0243_pghistory_models.py:59`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 243. address (Medium)

- Location: `dojo/db_migrations/0243_pghistory_models.py:77`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 244. phone_india (Medium)

- Location: `dojo/db_migrations/0243_pghistory_models.py:288`
- Match: field_name (`mo**le`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 245. full_name (Medium)

- Location: `dojo/db_migrations/0243_pghistory_models.py:357`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 246. full_name (Medium)

- Location: `dojo/db_migrations/0243_pghistory_models.py:361`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 247. full_name (Medium)

- Location: `dojo/db_migrations/0243_pghistory_models.py:365`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 248. email (Medium)

- Location: `dojo/db_migrations/0243_pghistory_models.py:369`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 249. full_name (Medium)

- Location: `dojo/db_migrations/0243_pghistory_models.py:369`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 250. email (Medium)

- Location: `dojo/db_migrations/0243_pghistory_models.py:373`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 251. full_name (Medium)

- Location: `dojo/db_migrations/0243_pghistory_models.py:373`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 252. email (Medium)

- Location: `dojo/db_migrations/0243_pghistory_models.py:377`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 253. full_name (Medium)

- Location: `dojo/db_migrations/0243_pghistory_models.py:377`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 254. address (Medium)

- Location: `dojo/db_migrations/0244_pghistory_indices.py:29`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 255. address (Medium)

- Location: `dojo/db_migrations/0259_locations.py:115`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 256. address (Medium)

- Location: `dojo/db_migrations/0259_locations.py:137`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 257. email (Medium)

- Location: `dojo/db_migrations/0268_release_authorization_to_pro.py:7`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 258. email (Medium)

- Location: `dojo/db_migrations/0268_release_authorization_to_pro.py:50`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 259. email (Medium)

- Location: `dojo/db_migrations/0268_release_authorization_to_pro.py:265`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 260. full_name (Medium)

- Location: `dojo/decorators.py:159`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 261. full_name (Medium)

- Location: `dojo/decorators.py:160`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 262. full_name (Medium)

- Location: `dojo/decorators.py:161`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 263. address (Medium)

- Location: `dojo/endpoint/models.py:9`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 264. address (Medium)

- Location: `dojo/endpoint/models.py:93`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 265. address (Medium)

- Location: `dojo/endpoint/models.py:236`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 266. address (Medium)

- Location: `dojo/endpoint/ui/forms.py:90`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 267. address (Medium)

- Location: `dojo/endpoint/ui/forms.py:143`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 268. address (Medium)

- Location: `dojo/endpoint/utils.py:8`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 269. address (Medium)

- Location: `dojo/endpoint/utils.py:102`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 270. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:92`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 271. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:94`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 272. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:95`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 273. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:97`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 274. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:99`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 275. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:100`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 276. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:195`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 277. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:197`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 278. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:198`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 279. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:203`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 280. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:205`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 281. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:206`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 282. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:208`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 283. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:210`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 284. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:211`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 285. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:277`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 286. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:279`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 287. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:280`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 288. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:282`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 289. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:284`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 290. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:285`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 291. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:347`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 292. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:349`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 293. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:350`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 294. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:352`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 295. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:354`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 296. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:355`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 297. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:360`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 298. full_name (Medium)

- Location: `dojo/engagement/ui/filters.py:365`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 299. full_name (Medium)

- Location: `dojo/engagement/ui/views.py:1333`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 300. aadhaar (Medium)

- Location: `dojo/engagement/ui/views.py:1544`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 301. aadhaar (Medium)

- Location: `dojo/engagement/ui/views.py:1553`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 302. full_name (Medium)

- Location: `dojo/finding/api/views.py:539`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 303. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:91`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 304. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:112`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 305. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:113`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 306. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:424`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 307. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:426`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 308. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:429`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 309. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:430`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 310. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:433`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 311. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:455`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 312. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:456`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 313. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:465`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 314. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:470`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 315. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:473`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 316. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:475`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 317. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:574`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 318. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:578`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 319. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:582`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 320. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:590`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 321. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:591`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 322. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:592`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 323. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:594`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 324. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:595`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 325. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:598`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 326. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:607`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 327. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:610`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 328. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:759`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 329. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:760`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 330. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:764`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 331. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:770`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 332. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:771`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 333. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:775`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 334. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:776`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 335. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:782`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 336. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:826`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 337. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:840`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 338. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:863`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 339. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:864`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 340. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:869`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 341. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:880`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 342. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:885`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 343. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:886`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 344. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:894`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 345. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:951`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 346. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:1034`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 347. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:1048`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 348. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:1053`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 349. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:1054`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 350. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:1106`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 351. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:1107`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 352. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:1109`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 353. aadhaar (Medium)

- Location: `dojo/finding/deduplication.py:1111`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 354. aadhaar (Medium)

- Location: `dojo/finding/models.py:66`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 355. aadhaar (Medium)

- Location: `dojo/finding/models.py:67`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 356. full_name (Medium)

- Location: `dojo/finding/models.py:1181`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 357. full_name (Medium)

- Location: `dojo/finding/models.py:1219`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 358. full_name (Medium)

- Location: `dojo/finding/models.py:1221`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 359. full_name (Medium)

- Location: `dojo/finding/models.py:1252`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 360. full_name (Medium)

- Location: `dojo/finding/models.py:1254`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 361. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:320`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 362. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:322`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 363. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:325`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 364. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:327`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 365. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:330`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 366. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:332`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 367. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:335`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 368. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:337`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 369. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:613`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 370. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:615`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 371. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:616`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 372. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:618`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 373. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:620`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 374. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:621`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 375. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:954`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 376. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:956`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 377. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:959`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 378. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:961`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 379. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:964`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 380. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:966`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 381. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:969`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 382. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:971`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 383. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:974`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 384. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:976`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 385. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:979`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 386. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:981`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 387. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:984`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 388. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:986`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 389. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:989`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 390. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:991`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 391. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:994`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 392. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:996`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 393. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:999`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 394. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:1001`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 395. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:1004`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 396. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:1006`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 397. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:1009`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 398. full_name (Medium)

- Location: `dojo/finding/ui/filters.py:1011`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 399. address (Medium)

- Location: `dojo/finding/ui/forms.py:208`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 400. address (Medium)

- Location: `dojo/finding/ui/forms.py:316`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 401. address (Medium)

- Location: `dojo/finding/ui/forms.py:420`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 402. address (Medium)

- Location: `dojo/finding/ui/forms.py:507`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 403. full_name (Medium)

- Location: `dojo/finding/ui/forms.py:1041`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 404. full_name (Medium)

- Location: `dojo/finding/ui/views.py:1592`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 405. full_name (Medium)

- Location: `dojo/finding/ui/views.py:1603`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 406. full_name (Medium)

- Location: `dojo/finding/ui/views.py:2093`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 407. aadhaar (Medium)

- Location: `dojo/finding/ui/views.py:2575`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 408. aadhaar (Medium)

- Location: `dojo/finding/ui/views.py:2576`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 409. aadhaar (Medium)

- Location: `dojo/finding/ui/views.py:2579`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 410. email (Medium)

- Location: `dojo/forms.py:778`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 411. full_name (Medium)

- Location: `dojo/forms.py:778`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 412. aadhaar (Medium)

- Location: `dojo/importers/default_reimporter.py:12`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 413. aadhaar (Medium)

- Location: `dojo/importers/default_reimporter.py:188`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 414. aadhaar (Medium)

- Location: `dojo/importers/default_reimporter.py:192`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 415. aadhaar (Medium)

- Location: `dojo/importers/default_reimporter.py:202`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 416. aadhaar (Medium)

- Location: `dojo/importers/default_reimporter.py:208`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 417. aadhaar (Medium)

- Location: `dojo/importers/default_reimporter.py:216`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 418. aadhaar (Medium)

- Location: `dojo/importers/default_reimporter.py:222`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 419. aadhaar (Medium)

- Location: `dojo/importers/default_reimporter.py:237`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 420. aadhaar (Medium)

- Location: `dojo/importers/default_reimporter.py:250`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 421. aadhaar (Medium)

- Location: `dojo/importers/default_reimporter.py:363`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 422. aadhaar (Medium)

- Location: `dojo/importers/default_reimporter.py:375`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 423. aadhaar (Medium)

- Location: `dojo/importers/default_reimporter.py:409`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 424. aadhaar (Medium)

- Location: `dojo/importers/default_reimporter.py:622`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 425. aadhaar (Medium)

- Location: `dojo/importers/default_reimporter.py:632`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 426. aadhaar (Medium)

- Location: `dojo/importers/default_reimporter.py:648`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 427. aadhaar (Medium)

- Location: `dojo/importers/default_reimporter.py:654`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 428. aadhaar (Medium)

- Location: `dojo/importers/default_reimporter.py:669`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 429. aadhaar (Medium)

- Location: `dojo/importers/default_reimporter.py:670`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 430. full_name (Medium)

- Location: `dojo/jira/forms.py:59`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 431. full_name (Medium)

- Location: `dojo/jira/forms.py:64`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 432. full_name (Medium)

- Location: `dojo/jira/forms.py:66`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 433. full_name (Medium)

- Location: `dojo/jira/helper.py:432`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 434. full_name (Medium)

- Location: `dojo/jira/helper.py:438`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 435. full_name (Medium)

- Location: `dojo/jira/helper.py:459`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 436. full_name (Medium)

- Location: `dojo/jira/helper.py:476`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 437. full_name (Medium)

- Location: `dojo/jira/helper.py:484`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 438. full_name (Medium)

- Location: `dojo/jira/helper.py:497`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 439. full_name (Medium)

- Location: `dojo/jira/helper.py:1434`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 440. full_name (Medium)

- Location: `dojo/jira/helper.py:1645`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 441. full_name (Medium)

- Location: `dojo/jira/helper.py:1962`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 442. full_name (Medium)

- Location: `dojo/jira/helper.py:1972`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 443. full_name (Medium)

- Location: `dojo/jira/helper.py:1980`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 444. full_name (Medium)

- Location: `dojo/jira/helper.py:1988`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 445. full_name (Medium)

- Location: `dojo/jira/helper.py:1997`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 446. address (Medium)

- Location: `dojo/jira/models.py:12`
- Match: field_name (`Ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 447. email (Medium)

- Location: `dojo/jira/models.py:12`
- Match: field_name (`Em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 448. full_name (Medium)

- Location: `dojo/jira/models.py:12`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 449. full_name (Medium)

- Location: `dojo/jira/models.py:52`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 450. full_name (Medium)

- Location: `dojo/jira/services.py:424`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 451. full_name (Medium)

- Location: `dojo/jira/services.py:430`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 452. full_name (Medium)

- Location: `dojo/jira/views.py:215`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 453. full_name (Medium)

- Location: `dojo/jira/views.py:230`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 454. full_name (Medium)

- Location: `dojo/jira/views.py:270`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 455. full_name (Medium)

- Location: `dojo/jira/views.py:274`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 456. full_name (Medium)

- Location: `dojo/jira/views.py:290`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 457. full_name (Medium)

- Location: `dojo/jira/views.py:353`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 458. full_name (Medium)

- Location: `dojo/jira/views.py:406`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 459. full_name (Medium)

- Location: `dojo/jira/views.py:457`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 460. full_name (Medium)

- Location: `dojo/jira/views.py:462`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 461. full_name (Medium)

- Location: `dojo/jira/views.py:506`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 462. full_name (Medium)

- Location: `dojo/jira/views.py:514`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 463. full_name (Medium)

- Location: `dojo/management/commands/clear_alerts.py:28`
- Match: field_name (`us*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 464. full_name (Medium)

- Location: `dojo/management/commands/clear_alerts.py:30`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 465. full_name (Medium)

- Location: `dojo/management/commands/clear_alerts.py:32`
- Match: field_name (`us*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 466. full_name (Medium)

- Location: `dojo/management/commands/clear_alerts.py:34`
- Match: field_name (`us*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 467. full_name (Medium)

- Location: `dojo/management/commands/complete_initialization.py:115`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 468. full_name (Medium)

- Location: `dojo/management/commands/complete_initialization.py:116`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 469. full_name (Medium)

- Location: `dojo/management/commands/complete_initialization.py:121`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 470. full_name (Medium)

- Location: `dojo/management/commands/complete_initialization.py:147`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 471. full_name (Medium)

- Location: `dojo/management/commands/complete_initialization.py:149`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 472. full_name (Medium)

- Location: `dojo/management/commands/complete_initialization.py:150`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 473. full_name (Medium)

- Location: `dojo/management/commands/complete_initialization.py:154`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 474. email (Medium)

- Location: `dojo/management/commands/complete_initialization.py:155`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 475. full_name (Medium)

- Location: `dojo/management/commands/force_token_reset.py:11`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 476. full_name (Medium)

- Location: `dojo/management/commands/force_token_reset.py:12`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 477. full_name (Medium)

- Location: `dojo/management/commands/force_token_reset.py:18`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 478. full_name (Medium)

- Location: `dojo/management/commands/force_token_reset.py:19`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 479. full_name (Medium)

- Location: `dojo/management/commands/force_token_reset.py:22`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 480. full_name (Medium)

- Location: `dojo/management/commands/force_token_reset.py:23`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 481. full_name (Medium)

- Location: `dojo/management/commands/force_token_reset.py:27`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 482. full_name (Medium)

- Location: `dojo/management/commands/force_token_reset.py:29`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 483. full_name (Medium)

- Location: `dojo/management/commands/force_token_reset.py:33`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 484. full_name (Medium)

- Location: `dojo/management/commands/force_token_reset.py:34`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 485. full_name (Medium)

- Location: `dojo/management/commands/jira_async_updates.py:55`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 486. full_name (Medium)

- Location: `dojo/management/commands/jira_async_updates.py:60`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 487. full_name (Medium)

- Location: `dojo/management/commands/risk_acceptance_handle_expiration.py:13`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 488. full_name (Medium)

- Location: `dojo/metrics/views.py:679`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 489. full_name (Medium)

- Location: `dojo/metrics/views.py:706`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 490. full_name (Medium)

- Location: `dojo/metrics/views.py:811`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 491. full_name (Medium)

- Location: `dojo/metrics/views.py:854`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 492. address (Medium)

- Location: `dojo/middleware.py:208`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 493. email (Medium)

- Location: `dojo/models.py:483`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 494. full_name (Medium)

- Location: `dojo/notes/ui/views.py:62`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 495. full_name (Medium)

- Location: `dojo/notes/ui/views.py:83`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 496. full_name (Medium)

- Location: `dojo/notes/ui/views.py:142`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 497. email (Medium)

- Location: `dojo/notifications/helper.py:12`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 498. full_name (Medium)

- Location: `dojo/notifications/helper.py:230`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 499. full_name (Medium)

- Location: `dojo/notifications/helper.py:235`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 500. address (Medium)

- Location: `dojo/notifications/helper.py:249`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 501. email (Medium)

- Location: `dojo/notifications/helper.py:249`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 502. email (Medium)

- Location: `dojo/notifications/helper.py:274`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 503. email (Medium)

- Location: `dojo/notifications/helper.py:279`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 504. email (Medium)

- Location: `dojo/notifications/helper.py:290`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 505. email (Medium)

- Location: `dojo/notifications/helper.py:291`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 506. email (Medium)

- Location: `dojo/notifications/helper.py:298`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 507. full_name (Medium)

- Location: `dojo/notifications/helper.py:319`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 508. email (Medium)

- Location: `dojo/notifications/helper.py:382`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 509. email (Medium)

- Location: `dojo/notifications/helper.py:384`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 510. address (Medium)

- Location: `dojo/notifications/helper.py:390`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 511. address (Medium)

- Location: `dojo/notifications/helper.py:392`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 512. address (Medium)

- Location: `dojo/notifications/helper.py:394`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 513. email (Medium)

- Location: `dojo/notifications/helper.py:394`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 514. email (Medium)

- Location: `dojo/notifications/helper.py:396`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 515. email (Medium)

- Location: `dojo/notifications/helper.py:407`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 516. email (Medium)

- Location: `dojo/notifications/helper.py:408`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 517. address (Medium)

- Location: `dojo/notifications/helper.py:409`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 518. email (Medium)

- Location: `dojo/notifications/helper.py:410`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 519. email (Medium)

- Location: `dojo/notifications/helper.py:412`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 520. email (Medium)

- Location: `dojo/notifications/helper.py:420`
- Match: field_name (`Em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 521. email (Medium)

- Location: `dojo/notifications/helper.py:648`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 522. email (Medium)

- Location: `dojo/notifications/helper.py:655`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 523. full_name (Medium)

- Location: `dojo/notifications/helper.py:670`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 524. email (Medium)

- Location: `dojo/notifications/helper.py:797`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 525. email (Medium)

- Location: `dojo/notifications/helper.py:868`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 526. email (Medium)

- Location: `dojo/notifications/helper.py:875`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 527. full_name (Medium)

- Location: `dojo/notifications/helper.py:897`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 528. full_name (Medium)

- Location: `dojo/notifications/helper.py:898`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 529. full_name (Medium)

- Location: `dojo/notifications/helper.py:899`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 530. email (Medium)

- Location: `dojo/notifications/helper.py:1135`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 531. email (Medium)

- Location: `dojo/notifications/models.py:7`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 532. email (Medium)

- Location: `dojo/notifications/models.py:14`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 533. email (Medium)

- Location: `dojo/notifications/tasks.py:134`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 534. email (Medium)

- Location: `dojo/notifications/tasks.py:136`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 535. phone_india (Medium)

- Location: `dojo/product/models.py:27`
- Match: field_name (`MO**LE`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 536. phone_india (Medium)

- Location: `dojo/product/models.py:33`
- Match: field_name (`MO**LE`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 537. full_name (Medium)

- Location: `dojo/product/ui/views.py:245`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 538. full_name (Medium)

- Location: `dojo/product/ui/views.py:1700`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 539. email (Medium)

- Location: `dojo/product_announcements.py:16`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 540. address (Medium)

- Location: `dojo/product_announcements.py:17`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 541. email (Medium)

- Location: `dojo/product_announcements.py:17`
- Match: value (`he********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 542. email (Medium)

- Location: `dojo/product_announcements.py:17`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 543. email (Medium)

- Location: `dojo/product_announcements.py:19`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 544. address (Medium)

- Location: `dojo/product_announcements.py:21`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 545. email (Medium)

- Location: `dojo/product_announcements.py:21`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 546. full_name (Medium)

- Location: `dojo/product_type/ui/views.py:115`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 547. full_name (Medium)

- Location: `dojo/product_type/ui/views.py:227`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 548. email (Medium)

- Location: `dojo/risk_acceptance/api/mixins.py:27`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 549. full_name (Medium)

- Location: `dojo/risk_acceptance/helper.py:133`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 550. full_name (Medium)

- Location: `dojo/risk_acceptance/helper.py:159`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 551. full_name (Medium)

- Location: `dojo/risk_acceptance/helper.py:344`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 552. full_name (Medium)

- Location: `dojo/risk_acceptance/helper.py:376`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 553. email (Medium)

- Location: `dojo/settings/settings.dist.py:14`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 554. full_name (Medium)

- Location: `dojo/settings/settings.dist.py:159`
- Match: field_name (`US****ME`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 555. full_name (Medium)

- Location: `dojo/settings/settings.dist.py:489`
- Match: field_name (`US****ME`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 556. full_name (Medium)

- Location: `dojo/settings/settings.dist.py:521`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 557. email (Medium)

- Location: `dojo/settings/settings.dist.py:638`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 558. email (Medium)

- Location: `dojo/settings/settings.dist.py:849`
- Match: field_name (`EM*IL`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 559. address (Medium)

- Location: `dojo/settings/settings.dist.py:985`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 560. email (Medium)

- Location: `dojo/settings/settings.dist.py:1503`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 561. email (Medium)

- Location: `dojo/settings/settings.dist.py:1519`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 562. pan (Medium)

- Location: `dojo/settings/settings.dist.py:1675`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 563. email (Medium)

- Location: `dojo/system_settings/models.py:26`
- Match: value (`no********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 564. email (Medium)

- Location: `dojo/system_settings/models.py:26`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 565. full_name (Medium)

- Location: `dojo/system_settings/models.py:75`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 566. email (Medium)

- Location: `dojo/system_settings/models.py:84`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 567. email (Medium)

- Location: `dojo/system_settings/models.py:85`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 568. phone_india (Medium)

- Location: `dojo/templatetags/display_tags.py:616`
- Match: field_name (`MO**LE`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 569. phone_india (Medium)

- Location: `dojo/templatetags/display_tags.py:617`
- Match: field_name (`mo**le`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 570. full_name (Medium)

- Location: `dojo/templatetags/display_tags.py:1074`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 571. full_name (Medium)

- Location: `dojo/templatetags/display_tags.py:1077`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 572. full_name (Medium)

- Location: `dojo/tool_config/models.py:14`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 573. full_name (Medium)

- Location: `dojo/tool_config/models.py:19`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 574. address (Medium)

- Location: `dojo/tool_config/ui/forms.py:24`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 575. address (Medium)

- Location: `dojo/tool_product/ui/forms.py:34`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 576. address (Medium)

- Location: `dojo/tools/alertlogic/parser.py:75`
- Match: field_name (`Ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 577. full_name (Medium)

- Location: `dojo/tools/api_sonarqube/api_client.py:50`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 578. address (Medium)

- Location: `dojo/tools/appcheck_web_application_scanner/engines/base.py:276`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 579. address (Medium)

- Location: `dojo/tools/asff/parser.py:94`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 580. address (Medium)

- Location: `dojo/tools/asff/parser.py:99`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 581. full_name (Medium)

- Location: `dojo/tools/auditjs/parser.py:65`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 582. full_name (Medium)

- Location: `dojo/tools/auditjs/parser.py:71`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 583. address (Medium)

- Location: `dojo/tools/aws_inspector2/parser.py:249`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 584. bank_account (Medium)

- Location: `dojo/tools/aws_prowler/parser.py:137`
- Match: field_name (`Ac********er`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 585. aadhaar (Medium)

- Location: `dojo/tools/aws_prowler_v3plus/prowler_v4.py:23`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 586. aadhaar (Medium)

- Location: `dojo/tools/aws_prowler_v3plus/prowler_v4.py:42`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 587. aadhaar (Medium)

- Location: `dojo/tools/aws_prowler_v3plus/prowler_v4.py:44`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 588. full_name (Medium)

- Location: `dojo/tools/bugcrowd/parser.py:69`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 589. full_name (Medium)

- Location: `dojo/tools/bugcrowd/parser.py:70`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 590. address (Medium)

- Location: `dojo/tools/checkov/parser.py:78`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 591. full_name (Medium)

- Location: `dojo/tools/fortify/fpr_parser.py:105`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 592. full_name (Medium)

- Location: `dojo/tools/fortify/fpr_parser.py:108`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 593. full_name (Medium)

- Location: `dojo/tools/gcloud_artifact_scan/parser.py:50`
- Match: field_name (`fu****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 594. email (Medium)

- Location: `dojo/tools/ggshield/parser.py:35`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 595. email (Medium)

- Location: `dojo/tools/ggshield/parser.py:88`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 596. email (Medium)

- Location: `dojo/tools/ggshield/parser.py:89`
- Match: field_name (`Em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 597. full_name (Medium)

- Location: `dojo/tools/github_secrets_detection_report/parser.py:45`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 598. full_name (Medium)

- Location: `dojo/tools/github_secrets_detection_report/parser.py:46`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 599. full_name (Medium)

- Location: `dojo/tools/github_secrets_detection_report/parser.py:47`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 600. email (Medium)

- Location: `dojo/tools/gitleaks/parser.py:99`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 601. email (Medium)

- Location: `dojo/tools/gitleaks/parser.py:157`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 602. email (Medium)

- Location: `dojo/tools/gitleaks/parser.py:159`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 603. full_name (Medium)

- Location: `dojo/tools/h1/parser.py:141`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 604. full_name (Medium)

- Location: `dojo/tools/hydra/parser.py:66`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 605. full_name (Medium)

- Location: `dojo/tools/hydra/parser.py:72`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 606. full_name (Medium)

- Location: `dojo/tools/hydra/parser.py:80`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 607. full_name (Medium)

- Location: `dojo/tools/hydra/parser.py:88`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 608. full_name (Medium)

- Location: `dojo/tools/hydra/parser.py:89`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 609. full_name (Medium)

- Location: `dojo/tools/jfrog_xray_api_summary_artifact/parser.py:198`
- Match: field_name (`fu****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 610. full_name (Medium)

- Location: `dojo/tools/jfrog_xray_api_summary_artifact/parser.py:204`
- Match: field_name (`fu****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 611. full_name (Medium)

- Location: `dojo/tools/jfrog_xray_api_summary_artifact/parser.py:205`
- Match: field_name (`fu****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 612. full_name (Medium)

- Location: `dojo/tools/jfrog_xray_api_summary_artifact/parser.py:208`
- Match: field_name (`fu****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 613. full_name (Medium)

- Location: `dojo/tools/jfrog_xray_api_summary_artifact/parser.py:211`
- Match: field_name (`fu****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 614. full_name (Medium)

- Location: `dojo/tools/jfrog_xray_api_summary_artifact/parser.py:212`
- Match: field_name (`fu****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 615. full_name (Medium)

- Location: `dojo/tools/jfrog_xray_api_summary_artifact/parser.py:215`
- Match: field_name (`fu****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 616. full_name (Medium)

- Location: `dojo/tools/jfrog_xray_api_summary_artifact/parser.py:218`
- Match: field_name (`fu****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 617. full_name (Medium)

- Location: `dojo/tools/jfrog_xray_api_summary_artifact/parser.py:219`
- Match: field_name (`fu****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 618. full_name (Medium)

- Location: `dojo/tools/jfrog_xray_api_summary_artifact/parser.py:222`
- Match: field_name (`fu****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 619. full_name (Medium)

- Location: `dojo/tools/jfrog_xray_api_summary_artifact/parser.py:226`
- Match: field_name (`fu****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 620. phone_india (Medium)

- Location: `dojo/tools/mobsf/api_report_json.py:72`
- Match: field_name (`Mo**le`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 621. phone_india (Medium)

- Location: `dojo/tools/mobsf/api_report_json.py:78`
- Match: field_name (`Mo**le`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 622. phone_india (Medium)

- Location: `dojo/tools/mobsf/api_report_json.py:88`
- Match: field_name (`Mo**le`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 623. phone_india (Medium)

- Location: `dojo/tools/mobsf/api_report_json.py:209`
- Match: field_name (`mo**le`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 624. phone_india (Medium)

- Location: `dojo/tools/mobsf/api_report_json.py:227`
- Match: field_name (`mo**le`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 625. phone_india (Medium)

- Location: `dojo/tools/mobsf/api_report_json.py:257`
- Match: field_name (`mo**le`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 626. phone_india (Medium)

- Location: `dojo/tools/mobsf/api_report_json.py:325`
- Match: field_name (`Mo**le`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 627. phone_india (Medium)

- Location: `dojo/tools/mobsf/report.py:27`
- Match: field_name (`mo**le`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 628. phone_india (Medium)

- Location: `dojo/tools/mobsf/report.py:32`
- Match: field_name (`Mo**le`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 629. phone_india (Medium)

- Location: `dojo/tools/mobsf/report.py:68`
- Match: field_name (`mo**le`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 630. phone_india (Medium)

- Location: `dojo/tools/mobsf_scorecard/parser.py:93`
- Match: field_name (`Mo**le`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 631. address (Medium)

- Location: `dojo/tools/nexpose/parser.py:214`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 632. address (Medium)

- Location: `dojo/tools/nmap/parser.py:39`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 633. address (Medium)

- Location: `dojo/tools/nmap/parser.py:41`
- Match: field_name (`Ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 634. email (Medium)

- Location: `dojo/tools/noseyparker/parser.py:70`
- Match: field_name (`Em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 635. email (Medium)

- Location: `dojo/tools/noseyparker/parser.py:121`
- Match: field_name (`Em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 636. aadhaar (Medium)

- Location: `dojo/tools/openreports/parser.py:137`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 637. aadhaar (Medium)

- Location: `dojo/tools/openreports/parser.py:154`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 638. aadhaar (Medium)

- Location: `dojo/tools/openreports/parser.py:167`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 639. aadhaar (Medium)

- Location: `dojo/tools/openreports/parser.py:189`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 640. aadhaar (Medium)

- Location: `dojo/tools/openreports/parser.py:195`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 641. address (Medium)

- Location: `dojo/tools/openscap/parser.py:7`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 642. address (Medium)

- Location: `dojo/tools/openscap/parser.py:47`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 643. address (Medium)

- Location: `dojo/tools/openscap/parser.py:107`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 644. address (Medium)

- Location: `dojo/tools/openscap/parser.py:117`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 645. address (Medium)

- Location: `dojo/tools/qualys/parser.py:100`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 646. address (Medium)

- Location: `dojo/tools/qualys/parser.py:119`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 647. address (Medium)

- Location: `dojo/tools/qualys/parser.py:207`
- Match: field_name (`AD***SS`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 648. address (Medium)

- Location: `dojo/tools/qualys/parser.py:208`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 649. address (Medium)

- Location: `dojo/tools/qualys/parser.py:358`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 650. address (Medium)

- Location: `dojo/tools/qualys/parser.py:362`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 651. address (Medium)

- Location: `dojo/tools/qualys_infrascan_webgui/parser.py:25`
- Match: field_name (`AD***SS`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 652. address (Medium)

- Location: `dojo/tools/qualys_infrascan_webgui/parser.py:26`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 653. address (Medium)

- Location: `dojo/tools/qualys_infrascan_webgui/parser.py:105`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 654. address (Medium)

- Location: `dojo/tools/qualys_infrascan_webgui/parser.py:109`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 655. address (Medium)

- Location: `dojo/tools/qualys_webapp/parser.py:80`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 656. address (Medium)

- Location: `dojo/tools/qualys_webapp/parser.py:81`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 657. address (Medium)

- Location: `dojo/tools/qualys_webapp/parser.py:83`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 658. address (Medium)

- Location: `dojo/tools/risk_recon/parser.py:52`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 659. address (Medium)

- Location: `dojo/tools/tenable/csv_format.py:274`
- Match: field_name (`Ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 660. email (Medium)

- Location: `dojo/tools/trufflehog/parser.py:119`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 661. email (Medium)

- Location: `dojo/tools/trufflehog/parser.py:143`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 662. address (Medium)

- Location: `dojo/tools/twistlock/parser.py:322`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 663. address (Medium)

- Location: `dojo/url/models.py:151`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 664. address (Medium)

- Location: `dojo/url/models.py:269`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 665. address (Medium)

- Location: `dojo/url/models.py:270`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 666. address (Medium)

- Location: `dojo/url/validators.py:7`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 667. address (Medium)

- Location: `dojo/url/validators.py:32`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 668. address (Medium)

- Location: `dojo/url/validators.py:33`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 669. address (Medium)

- Location: `dojo/url/validators.py:69`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 670. address (Medium)

- Location: `dojo/url/validators.py:70`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 671. full_name (Medium)

- Location: `dojo/user/api/filters.py:15`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 672. email (Medium)

- Location: `dojo/user/api/filters.py:18`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 673. full_name (Medium)

- Location: `dojo/user/api/filters.py:24`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 674. email (Medium)

- Location: `dojo/user/api/filters.py:27`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 675. full_name (Medium)

- Location: `dojo/user/api/filters.py:37`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 676. email (Medium)

- Location: `dojo/user/api/filters.py:40`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 677. email (Medium)

- Location: `dojo/user/api/serializer.py:18`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 678. full_name (Medium)

- Location: `dojo/user/api/serializer.py:41`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 679. email (Medium)

- Location: `dojo/user/api/serializer.py:44`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 680. full_name (Medium)

- Location: `dojo/user/api/serializer.py:187`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 681. full_name (Medium)

- Location: `dojo/user/api/serializer.py:193`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 682. full_name (Medium)

- Location: `dojo/user/authentication.py:41`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 683. full_name (Medium)

- Location: `dojo/user/authentication.py:46`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 684. full_name (Medium)

- Location: `dojo/user/models.py:37`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 685. full_name (Medium)

- Location: `dojo/user/models.py:38`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 686. full_name (Medium)

- Location: `dojo/user/models.py:41`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 687. full_name (Medium)

- Location: `dojo/user/models.py:86`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 688. full_name (Medium)

- Location: `dojo/user/models.py:88`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 689. full_name (Medium)

- Location: `dojo/user/models.py:89`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 690. phone_india (Medium)

- Location: `dojo/user/models.py:95`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 691. phone_india (Medium)

- Location: `dojo/user/models.py:96`
- Match: field_name (`Ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 692. phone_india (Medium)

- Location: `dojo/user/models.py:98`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 693. phone_india (Medium)

- Location: `dojo/user/models.py:100`
- Match: field_name (`Ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 694. phone_india (Medium)

- Location: `dojo/user/models.py:102`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 695. phone_india (Medium)

- Location: `dojo/user/models.py:104`
- Match: field_name (`Ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 696. full_name (Medium)

- Location: `dojo/user/models.py:106`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 697. full_name (Medium)

- Location: `dojo/user/models.py:107`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 698. address (Medium)

- Location: `dojo/user/models.py:108`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 699. email (Medium)

- Location: `dojo/user/models.py:108`
- Match: field_name (`Em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 700. full_name (Medium)

- Location: `dojo/user/models.py:108`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 701. email (Medium)

- Location: `dojo/user/models.py:139`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 702. full_name (Medium)

- Location: `dojo/user/ui/filters.py:10`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 703. email (Medium)

- Location: `dojo/user/ui/filters.py:11`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 704. full_name (Medium)

- Location: `dojo/user/ui/filters.py:16`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 705. email (Medium)

- Location: `dojo/user/ui/filters.py:19`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 706. full_name (Medium)

- Location: `dojo/user/ui/filters.py:27`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 707. email (Medium)

- Location: `dojo/user/ui/filters.py:36`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 708. full_name (Medium)

- Location: `dojo/user/ui/filters.py:36`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 709. full_name (Medium)

- Location: `dojo/user/ui/forms.py:22`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 710. email (Medium)

- Location: `dojo/user/ui/forms.py:27`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 711. email (Medium)

- Location: `dojo/user/ui/forms.py:35`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 712. full_name (Medium)

- Location: `dojo/user/ui/forms.py:35`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 713. email (Medium)

- Location: `dojo/user/ui/forms.py:47`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 714. email (Medium)

- Location: `dojo/user/ui/forms.py:51`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 715. full_name (Medium)

- Location: `dojo/user/ui/forms.py:51`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 716. full_name (Medium)

- Location: `dojo/user/ui/forms.py:82`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 717. phone_india (Medium)

- Location: `dojo/user/ui/forms.py:82`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 718. full_name (Medium)

- Location: `dojo/user/ui/forms.py:83`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 719. aadhaar (Medium)

- Location: `dojo/user/ui/urls.py:21`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 720. aadhaar (Medium)

- Location: `dojo/user/ui/urls.py:22`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 721. aadhaar (Medium)

- Location: `dojo/user/ui/urls.py:23`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 722. aadhaar (Medium)

- Location: `dojo/user/ui/urls.py:24`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 723. aadhaar (Medium)

- Location: `dojo/user/ui/urls.py:26`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 724. aadhaar (Medium)

- Location: `dojo/user/ui/urls.py:28`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 725. aadhaar (Medium)

- Location: `dojo/user/ui/urls.py:30`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 726. aadhaar (Medium)

- Location: `dojo/user/ui/urls.py:32`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 727. full_name (Medium)

- Location: `dojo/user/ui/urls.py:50`
- Match: field_name (`US****ME`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 728. full_name (Medium)

- Location: `dojo/user/ui/urls.py:52`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 729. full_name (Medium)

- Location: `dojo/user/ui/urls.py:53`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 730. full_name (Medium)

- Location: `dojo/user/ui/urls.py:54`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 731. full_name (Medium)

- Location: `dojo/user/ui/urls.py:55`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 732. full_name (Medium)

- Location: `dojo/user/ui/urls.py:56`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 733. full_name (Medium)

- Location: `dojo/user/ui/urls.py:57`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 734. full_name (Medium)

- Location: `dojo/user/ui/urls.py:58`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 735. email (Medium)

- Location: `dojo/user/ui/views.py:16`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 736. email (Medium)

- Location: `dojo/user/ui/views.py:17`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 737. full_name (Medium)

- Location: `dojo/user/ui/views.py:64`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 738. full_name (Medium)

- Location: `dojo/user/ui/views.py:68`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 739. full_name (Medium)

- Location: `dojo/user/ui/views.py:120`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 740. full_name (Medium)

- Location: `dojo/user/ui/views.py:147`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 741. full_name (Medium)

- Location: `dojo/user/ui/views.py:148`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 742. full_name (Medium)

- Location: `dojo/user/ui/views.py:234`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 743. full_name (Medium)

- Location: `dojo/user/ui/views.py:274`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 744. aadhaar (Medium)

- Location: `dojo/user/ui/views.py:335`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 745. aadhaar (Medium)

- Location: `dojo/user/ui/views.py:336`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 746. aadhaar (Medium)

- Location: `dojo/user/ui/views.py:355`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 747. aadhaar (Medium)

- Location: `dojo/user/ui/views.py:357`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 748. aadhaar (Medium)

- Location: `dojo/user/ui/views.py:430`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 749. aadhaar (Medium)

- Location: `dojo/user/ui/views.py:431`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 750. aadhaar (Medium)

- Location: `dojo/user/ui/views.py:480`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 751. aadhaar (Medium)

- Location: `dojo/user/ui/views.py:483`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 752. full_name (Medium)

- Location: `dojo/user/ui/views.py:493`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 753. full_name (Medium)

- Location: `dojo/user/ui/views.py:494`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 754. aadhaar (Medium)

- Location: `dojo/user/ui/views.py:498`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 755. aadhaar (Medium)

- Location: `dojo/user/ui/views.py:506`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 756. aadhaar (Medium)

- Location: `dojo/user/ui/views.py:509`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 757. full_name (Medium)

- Location: `dojo/user/ui/views.py:519`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 758. full_name (Medium)

- Location: `dojo/user/ui/views.py:520`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 759. aadhaar (Medium)

- Location: `dojo/user/ui/views.py:524`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 760. aadhaar (Medium)

- Location: `dojo/user/ui/views.py:532`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 761. aadhaar (Medium)

- Location: `dojo/user/ui/views.py:536`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 762. full_name (Medium)

- Location: `dojo/user/ui/views.py:541`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 763. full_name (Medium)

- Location: `dojo/user/ui/views.py:542`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 764. aadhaar (Medium)

- Location: `dojo/user/ui/views.py:546`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 765. aadhaar (Medium)

- Location: `dojo/user/ui/views.py:550`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 766. aadhaar (Medium)

- Location: `dojo/user/ui/views.py:554`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 767. full_name (Medium)

- Location: `dojo/user/ui/views.py:559`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 768. full_name (Medium)

- Location: `dojo/user/ui/views.py:560`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 769. aadhaar (Medium)

- Location: `dojo/user/ui/views.py:564`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 770. aadhaar (Medium)

- Location: `dojo/user/ui/views.py:567`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 771. aadhaar (Medium)

- Location: `dojo/user/ui/views.py:568`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 772. aadhaar (Medium)

- Location: `dojo/user/ui/views.py:577`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 773. email (Medium)

- Location: `dojo/user/ui/views.py:581`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 774. email (Medium)

- Location: `dojo/user/ui/views.py:582`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 775. email (Medium)

- Location: `dojo/user/ui/views.py:584`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 776. full_name (Medium)

- Location: `dojo/user/ui/views.py:587`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 777. email (Medium)

- Location: `dojo/user/ui/views.py:588`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 778. full_name (Medium)

- Location: `dojo/user/ui/views.py:588`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 779. email (Medium)

- Location: `dojo/user/ui/views.py:593`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 780. email (Medium)

- Location: `dojo/user/ui/views.py:607`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 781. email (Medium)

- Location: `dojo/user/ui/views.py:608`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 782. email (Medium)

- Location: `dojo/user/ui/views.py:610`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 783. email (Medium)

- Location: `dojo/user/ui/views.py:613`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 784. email (Medium)

- Location: `dojo/user/ui/views.py:619`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 785. aadhaar (Medium)

- Location: `dojo/utils.py:805`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 786. aadhaar (Medium)

- Location: `dojo/utils.py:814`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 787. address (Medium)

- Location: `dojo/utils.py:1939`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 788. full_name (Medium)

- Location: `dojo/utils.py:1953`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 789. address (Medium)

- Location: `dojo/utils_ssrf.py:38`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 790. address (Medium)

- Location: `dojo/utils_ssrf.py:40`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 791. address (Medium)

- Location: `dojo/utils_ssrf.py:42`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 792. address (Medium)

- Location: `dojo/utils_ssrf.py:49`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 793. address (Medium)

- Location: `dojo/utils_ssrf.py:57`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 794. address (Medium)

- Location: `dojo/utils_ssrf.py:80`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 795. full_name (Low)

- Location: `dojo/management/commands/import_all_unittest_scans.py:50`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 796. full_name (Low)

- Location: `dojo/management/commands/import_unittest_scan.py:80`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 797. full_name (Low)

- Location: `dojo/management/commands/reimport_unittest_scan.py:73`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 798. full_name (Low)

- Location: `dojo/test/ui/views.py:169`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 799. aadhaar (Low)

- Location: `dojo/test/ui/views.py:390`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 800. aadhaar (Low)

- Location: `dojo/test/ui/views.py:406`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 801. full_name (Low)

- Location: `tests/base_test_class.py:126`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 802. full_name (Low)

- Location: `tests/base_test_class.py:127`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 803. full_name (Low)

- Location: `tests/base_test_class.py:136`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 804. full_name (Low)

- Location: `tests/base_test_class.py:144`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 805. full_name (Low)

- Location: `tests/base_test_class.py:145`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 806. full_name (Low)

- Location: `tests/base_test_class.py:152`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 807. card_number (Low)

- Location: `tests/base_test_class.py:415`
- Match: value (`15********10`)
- Validator confirmed: yes
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 808. card_number (Low)

- Location: `tests/base_test_class.py:416`
- Match: value (`15********10`)
- Validator confirmed: yes
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 809. card_number (Low)

- Location: `tests/base_test_class.py:417`
- Match: value (`15********10`)
- Validator confirmed: yes
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 810. card_number (Low)

- Location: `tests/base_test_class.py:418`
- Match: value (`15********10`)
- Validator confirmed: yes
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 811. full_name (Low)

- Location: `tests/dedupe_test.py:557`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 812. full_name (Low)

- Location: `tests/endpoint_test.py:14`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 813. full_name (Low)

- Location: `tests/environment_test.py:14`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 814. full_name (Low)

- Location: `tests/environment_test.py:15`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 815. full_name (Low)

- Location: `tests/ibm_appscan_test.py:18`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 816. full_name (Low)

- Location: `tests/login_test.py:16`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 817. full_name (Low)

- Location: `tests/login_test.py:24`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 818. full_name (Low)

- Location: `tests/login_test.py:25`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 819. full_name (Low)

- Location: `tests/login_test.py:32`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 820. full_name (Low)

- Location: `tests/login_test.py:40`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 821. full_name (Low)

- Location: `tests/login_test.py:41`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 822. full_name (Low)

- Location: `tests/login_test.py:48`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 823. full_name (Low)

- Location: `tests/login_test.py:53`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 824. full_name (Low)

- Location: `tests/login_test.py:56`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 825. full_name (Low)

- Location: `tests/login_test.py:57`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 826. full_name (Low)

- Location: `tests/login_test.py:64`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 827. full_name (Low)

- Location: `tests/login_test.py:72`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 828. full_name (Low)

- Location: `tests/login_test.py:76`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 829. full_name (Low)

- Location: `tests/login_test.py:94`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 830. email (Low)

- Location: `tests/notifications_test.py:22`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 831. email (Low)

- Location: `tests/notifications_test.py:23`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 832. email (Low)

- Location: `tests/notifications_test.py:24`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 833. email (Low)

- Location: `tests/notifications_test.py:31`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 834. email (Low)

- Location: `tests/notifications_test.py:32`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 835. email (Low)

- Location: `tests/notifications_test.py:33`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 836. email (Low)

- Location: `tests/notifications_test.py:124`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 837. email (Low)

- Location: `tests/notifications_test.py:137`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 838. email (Low)

- Location: `tests/notifications_test.py:138`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 839. email (Low)

- Location: `tests/notifications_test.py:141`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 840. email (Low)

- Location: `tests/notifications_test.py:142`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 841. email (Low)

- Location: `tests/notifications_test.py:148`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 842. email (Low)

- Location: `tests/notifications_test.py:150`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 843. email (Low)

- Location: `tests/notifications_test.py:158`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 844. email (Low)

- Location: `tests/notifications_test.py:163`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 845. email (Low)

- Location: `tests/notifications_test.py:168`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 846. email (Low)

- Location: `tests/notifications_test.py:173`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 847. email (Low)

- Location: `tests/notifications_test.py:178`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 848. email (Low)

- Location: `tests/notifications_test.py:180`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 849. full_name (Low)

- Location: `tests/product_member_test.py:85`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 850. full_name (Low)

- Location: `tests/product_member_test.py:100`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 851. email (Low)

- Location: `tests/product_test.py:492`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 852. email (Low)

- Location: `tests/product_test.py:499`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 853. email (Low)

- Location: `tests/product_test.py:503`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 854. email (Low)

- Location: `tests/product_test.py:504`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 855. email (Low)

- Location: `tests/product_test.py:505`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 856. email (Low)

- Location: `tests/product_test.py:507`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 857. email (Low)

- Location: `tests/product_test.py:510`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 858. email (Low)

- Location: `tests/product_test.py:511`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 859. email (Low)

- Location: `tests/product_test.py:512`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 860. full_name (Low)

- Location: `tests/product_type_member_test.py:81`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 861. full_name (Low)

- Location: `tests/product_type_member_test.py:93`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 862. full_name (Low)

- Location: `tests/product_type_member_test.py:104`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 863. full_name (Low)

- Location: `tests/regulations_test.py:14`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 864. full_name (Low)

- Location: `tests/regulations_test.py:15`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 865. full_name (Low)

- Location: `tests/test_test.py:51`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 866. email (Low)

- Location: `tests/user_test.py:21`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 867. full_name (Low)

- Location: `tests/user_test.py:21`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 868. full_name (Low)

- Location: `tests/user_test.py:23`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 869. full_name (Low)

- Location: `tests/user_test.py:24`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 870. full_name (Low)

- Location: `tests/user_test.py:25`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 871. address (Low)

- Location: `tests/user_test.py:35`
- Match: field_name (`Ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 872. email (Low)

- Location: `tests/user_test.py:35`
- Match: field_name (`Em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 873. email (Low)

- Location: `tests/user_test.py:36`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 874. email (Low)

- Location: `tests/user_test.py:37`
- Match: value (`pr********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 875. email (Low)

- Location: `tests/user_test.py:37`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 876. full_name (Low)

- Location: `tests/user_test.py:44`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 877. email (Low)

- Location: `tests/user_test.py:56`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 878. full_name (Low)

- Location: `tests/user_test.py:56`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 879. full_name (Low)

- Location: `tests/user_test.py:58`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 880. full_name (Low)

- Location: `tests/user_test.py:59`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 881. full_name (Low)

- Location: `tests/user_test.py:60`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 882. address (Low)

- Location: `tests/user_test.py:70`
- Match: field_name (`Ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 883. email (Low)

- Location: `tests/user_test.py:70`
- Match: field_name (`Em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 884. email (Low)

- Location: `tests/user_test.py:71`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 885. email (Low)

- Location: `tests/user_test.py:72`
- Match: value (`pe********al`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 886. email (Low)

- Location: `tests/user_test.py:72`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 887. full_name (Low)

- Location: `tests/user_test.py:82`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 888. full_name (Low)

- Location: `tests/user_test.py:111`
- Match: field_name (`Us*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 889. full_name (Low)

- Location: `tests/user_test.py:114`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 890. full_name (Low)

- Location: `tests/user_test.py:115`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 891. full_name (Low)

- Location: `tests/user_test.py:116`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 892. full_name (Low)

- Location: `tests/user_test.py:138`
- Match: field_name (`Us*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 893. full_name (Low)

- Location: `tests/user_test.py:141`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 894. full_name (Low)

- Location: `tests/user_test.py:142`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 895. full_name (Low)

- Location: `tests/user_test.py:143`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 896. full_name (Low)

- Location: `tests/user_test.py:166`
- Match: field_name (`Us*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 897. full_name (Low)

- Location: `tests/user_test.py:169`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 898. full_name (Low)

- Location: `tests/user_test.py:170`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 899. full_name (Low)

- Location: `tests/user_test.py:171`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 900. email (Low)

- Location: `tests/user_test.py:214`
- Match: value (`pr********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 901. email (Low)

- Location: `tests/user_test.py:214`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 902. full_name (Low)

- Location: `tests/user_test.py:232`
- Match: field_name (`Us*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 903. full_name (Low)

- Location: `tests/user_test.py:235`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 904. full_name (Low)

- Location: `tests/user_test.py:236`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 905. full_name (Low)

- Location: `tests/user_test.py:237`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 906. full_name (Low)

- Location: `tests/user_test.py:253`
- Match: field_name (`Us*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 907. full_name (Low)

- Location: `tests/user_test.py:256`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 908. full_name (Low)

- Location: `tests/user_test.py:257`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 909. full_name (Low)

- Location: `tests/user_test.py:258`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 910. address (Low)

- Location: `tests/zap.py:19`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: Propagated flow: `tests/zap.py:19` -> `tests/zap.py:22`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 911. address (Low)

- Location: `tests/zap.py:22`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: Direct exposure at `tests/zap.py:22`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 912. address (Low)

- Location: `tests/zap.py:26`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 913. full_name (Low)

- Location: `unittests/authorization/test_authorization.py:76`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/authorization/test_authorization.py:76`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 914. full_name (Low)

- Location: `unittests/authorization/test_authorization.py:77`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/authorization/test_authorization.py:77`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 915. full_name (Low)

- Location: `unittests/authorization/test_authorization.py:78`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/authorization/test_authorization.py:78`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 916. full_name (Low)

- Location: `unittests/authorization/test_authorization.py:79`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/authorization/test_authorization.py:79`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 917. full_name (Low)

- Location: `unittests/authorization/test_authorization.py:80`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/authorization/test_authorization.py:80`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 918. full_name (Low)

- Location: `unittests/dojo_test_case.py:126`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 919. full_name (Low)

- Location: `unittests/test_adminsite.py:49`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 920. full_name (Low)

- Location: `unittests/test_adminsite.py:56`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 921. email (Low)

- Location: `unittests/test_adminsite.py:66`
- Match: value (`i@********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 922. email (Low)

- Location: `unittests/test_adminsite.py:66`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 923. full_name (Low)

- Location: `unittests/test_adminsite.py:66`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 924. email (Low)

- Location: `unittests/test_adminsite.py:76`
- Match: value (`r@********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 925. email (Low)

- Location: `unittests/test_adminsite.py:76`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 926. full_name (Low)

- Location: `unittests/test_adminsite.py:76`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 927. full_name (Low)

- Location: `unittests/test_api_finding_filter_no_multiply.py:32`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_api_finding_filter_no_multiply.py:32`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 928. full_name (Low)

- Location: `unittests/test_api_finding_filter_no_multiply.py:33`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_api_finding_filter_no_multiply.py:33`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 929. full_name (Low)

- Location: `unittests/test_api_finding_filter_no_multiply.py:34`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_api_finding_filter_no_multiply.py:34`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 930. full_name (Low)

- Location: `unittests/test_apiv2_endpoint.py:17`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 931. full_name (Low)

- Location: `unittests/test_apiv2_limit_reqresp.py:14`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 932. full_name (Low)

- Location: `unittests/test_apiv2_metadata.py:13`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 933. full_name (Low)

- Location: `unittests/test_apiv2_notifications.py:16`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 934. full_name (Low)

- Location: `unittests/test_apiv2_notifications.py:36`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 935. email (Low)

- Location: `unittests/test_apiv2_notifications.py:37`
- Match: value (`ad********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 936. email (Low)

- Location: `unittests/test_apiv2_notifications.py:37`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 937. full_name (Low)

- Location: `unittests/test_apiv2_prefetch_rbac.py:47`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 938. full_name (Low)

- Location: `unittests/test_apiv2_prefetch_rbac.py:53`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 939. full_name (Low)

- Location: `unittests/test_apiv2_prefetch_rbac.py:112`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 940. full_name (Low)

- Location: `unittests/test_apiv2_prefetch_rbac.py:190`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 941. full_name (Low)

- Location: `unittests/test_apiv2_scan_import_options.py:27`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 942. full_name (Low)

- Location: `unittests/test_apiv2_user.py:20`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_apiv2_user.py:20` -> `unittests/test_apiv2_user.py:359`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 943. email (Low)

- Location: `unittests/test_apiv2_user.py:30`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 944. full_name (Low)

- Location: `unittests/test_apiv2_user.py:30`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 945. full_name (Low)

- Location: `unittests/test_apiv2_user.py:39`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 946. email (Low)

- Location: `unittests/test_apiv2_user.py:40`
- Match: value (`ad********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 947. email (Low)

- Location: `unittests/test_apiv2_user.py:40`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 948. full_name (Low)

- Location: `unittests/test_apiv2_user.py:47`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 949. full_name (Low)

- Location: `unittests/test_apiv2_user.py:54`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 950. email (Low)

- Location: `unittests/test_apiv2_user.py:55`
- Match: value (`ad********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 951. email (Low)

- Location: `unittests/test_apiv2_user.py:55`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 952. full_name (Low)

- Location: `unittests/test_apiv2_user.py:64`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 953. email (Low)

- Location: `unittests/test_apiv2_user.py:65`
- Match: value (`ad********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 954. email (Low)

- Location: `unittests/test_apiv2_user.py:65`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 955. full_name (Low)

- Location: `unittests/test_apiv2_user.py:72`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 956. email (Low)

- Location: `unittests/test_apiv2_user.py:74`
- Match: value (`ad********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 957. email (Low)

- Location: `unittests/test_apiv2_user.py:74`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 958. email (Low)

- Location: `unittests/test_apiv2_user.py:80`
- Match: value (`ad********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 959. email (Low)

- Location: `unittests/test_apiv2_user.py:80`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 960. full_name (Low)

- Location: `unittests/test_apiv2_user.py:85`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 961. email (Low)

- Location: `unittests/test_apiv2_user.py:86`
- Match: value (`ad********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 962. email (Low)

- Location: `unittests/test_apiv2_user.py:86`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 963. email (Low)

- Location: `unittests/test_apiv2_user.py:94`
- Match: value (`ad********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 964. email (Low)

- Location: `unittests/test_apiv2_user.py:94`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 965. full_name (Low)

- Location: `unittests/test_apiv2_user.py:103`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 966. email (Low)

- Location: `unittests/test_apiv2_user.py:104`
- Match: value (`ad********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 967. email (Low)

- Location: `unittests/test_apiv2_user.py:104`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 968. full_name (Low)

- Location: `unittests/test_apiv2_user.py:112`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 969. email (Low)

- Location: `unittests/test_apiv2_user.py:113`
- Match: value (`ad********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 970. email (Low)

- Location: `unittests/test_apiv2_user.py:113`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 971. full_name (Low)

- Location: `unittests/test_apiv2_user.py:132`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 972. full_name (Low)

- Location: `unittests/test_apiv2_user.py:139`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 973. email (Low)

- Location: `unittests/test_apiv2_user.py:140`
- Match: value (`ad********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 974. email (Low)

- Location: `unittests/test_apiv2_user.py:140`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 975. full_name (Low)

- Location: `unittests/test_apiv2_user.py:162`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 976. full_name (Low)

- Location: `unittests/test_apiv2_user.py:175`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 977. email (Low)

- Location: `unittests/test_apiv2_user.py:176`
- Match: value (`ad********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 978. email (Low)

- Location: `unittests/test_apiv2_user.py:176`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 979. full_name (Low)

- Location: `unittests/test_apiv2_user.py:185`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 980. email (Low)

- Location: `unittests/test_apiv2_user.py:186`
- Match: value (`ad********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 981. email (Low)

- Location: `unittests/test_apiv2_user.py:186`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 982. full_name (Low)

- Location: `unittests/test_apiv2_user.py:192`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 983. full_name (Low)

- Location: `unittests/test_apiv2_user.py:215`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 984. email (Low)

- Location: `unittests/test_apiv2_user.py:216`
- Match: value (`ad********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 985. email (Low)

- Location: `unittests/test_apiv2_user.py:216`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 986. full_name (Low)

- Location: `unittests/test_apiv2_user.py:220`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 987. full_name (Low)

- Location: `unittests/test_apiv2_user.py:227`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 988. full_name (Low)

- Location: `unittests/test_apiv2_user.py:248`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 989. email (Low)

- Location: `unittests/test_apiv2_user.py:249`
- Match: value (`ad********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 990. email (Low)

- Location: `unittests/test_apiv2_user.py:249`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 991. full_name (Low)

- Location: `unittests/test_apiv2_user.py:264`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 992. email (Low)

- Location: `unittests/test_apiv2_user.py:265`
- Match: value (`ad********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 993. email (Low)

- Location: `unittests/test_apiv2_user.py:265`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 994. full_name (Low)

- Location: `unittests/test_apiv2_user.py:270`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 995. full_name (Low)

- Location: `unittests/test_apiv2_user.py:280`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 996. email (Low)

- Location: `unittests/test_apiv2_user.py:281`
- Match: value (`ad********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 997. email (Low)

- Location: `unittests/test_apiv2_user.py:281`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 998. full_name (Low)

- Location: `unittests/test_apiv2_user.py:285`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 999. full_name (Low)

- Location: `unittests/test_apiv2_user.py:289`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1000. full_name (Low)

- Location: `unittests/test_apiv2_user.py:304`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1001. email (Low)

- Location: `unittests/test_apiv2_user.py:305`
- Match: value (`ad********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1002. email (Low)

- Location: `unittests/test_apiv2_user.py:305`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1003. full_name (Low)

- Location: `unittests/test_apiv2_user.py:325`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1004. email (Low)

- Location: `unittests/test_apiv2_user.py:326`
- Match: value (`ad********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1005. email (Low)

- Location: `unittests/test_apiv2_user.py:326`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1006. full_name (Low)

- Location: `unittests/test_apiv2_user.py:330`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1007. full_name (Low)

- Location: `unittests/test_apiv2_user.py:340`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1008. email (Low)

- Location: `unittests/test_apiv2_user.py:341`
- Match: value (`ad********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1009. email (Low)

- Location: `unittests/test_apiv2_user.py:341`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1010. full_name (Low)

- Location: `unittests/test_apiv2_user.py:349`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1011. full_name (Low)

- Location: `unittests/test_apply_finding_template.py:105`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1012. full_name (Low)

- Location: `unittests/test_apply_finding_template.py:121`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1013. full_name (Low)

- Location: `unittests/test_async_delete.py:40`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1014. full_name (Low)

- Location: `unittests/test_authorization_queries.py:72`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1015. full_name (Low)

- Location: `unittests/test_authorization_queries.py:79`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1016. full_name (Low)

- Location: `unittests/test_authorization_queries.py:83`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1017. full_name (Low)

- Location: `unittests/test_authorization_queries.py:87`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1018. full_name (Low)

- Location: `unittests/test_authorization_queries.py:91`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1019. full_name (Low)

- Location: `unittests/test_authorization_queries.py:95`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1020. full_name (Low)

- Location: `unittests/test_authorization_queries.py:99`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1021. full_name (Low)

- Location: `unittests/test_authorization_queryset_coverage.py:47`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_authorization_queryset_coverage.py:47`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1022. full_name (Low)

- Location: `unittests/test_authorization_queryset_coverage.py:49`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_authorization_queryset_coverage.py:49`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1023. full_name (Low)

- Location: `unittests/test_authorization_queryset_coverage.py:50`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_authorization_queryset_coverage.py:50`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1024. full_name (Low)

- Location: `unittests/test_authorization_queryset_coverage.py:138`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_authorization_queryset_coverage.py:138`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1025. full_name (Low)

- Location: `unittests/test_authorized_users_ui.py:35`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1026. full_name (Low)

- Location: `unittests/test_authorized_users_ui.py:38`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1027. full_name (Low)

- Location: `unittests/test_authorized_users_ui.py:41`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1028. full_name (Low)

- Location: `unittests/test_authorized_users_ui.py:92`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1029. full_name (Low)

- Location: `unittests/test_authorized_users_ui.py:169`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1030. full_name (Low)

- Location: `unittests/test_bulk_edit_validation.py:32`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1031. full_name (Low)

- Location: `unittests/test_bulk_finding_authorization.py:24`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_bulk_finding_authorization.py:24`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1032. full_name (Low)

- Location: `unittests/test_bulk_locations.py:42`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1033. full_name (Low)

- Location: `unittests/test_bulk_risk_acceptance_api.py:30`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_bulk_risk_acceptance_api.py:30`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1034. full_name (Low)

- Location: `unittests/test_bulk_risk_acceptance_api.py:172`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_bulk_risk_acceptance_api.py:172`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1035. full_name (Low)

- Location: `unittests/test_bulk_risk_acceptance_api.py:188`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_bulk_risk_acceptance_api.py:188`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1036. full_name (Low)

- Location: `unittests/test_cascade_delete.py:36`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1037. full_name (Low)

- Location: `unittests/test_cleanup_alerts.py:17`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_cleanup_alerts.py:17` -> `unittests/test_cleanup_alerts.py:21`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1038. full_name (Low)

- Location: `unittests/test_cleanup_alerts.py:25`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1039. full_name (Low)

- Location: `unittests/test_cleanup_alerts.py:33`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1040. full_name (Low)

- Location: `unittests/test_cleanup_alerts.py:40`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1041. full_name (Low)

- Location: `unittests/test_copy_model.py:17`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1042. full_name (Low)

- Location: `unittests/test_copy_model.py:34`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1043. full_name (Low)

- Location: `unittests/test_copy_model.py:54`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1044. full_name (Low)

- Location: `unittests/test_copy_model.py:73`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1045. full_name (Low)

- Location: `unittests/test_copy_model.py:92`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1046. full_name (Low)

- Location: `unittests/test_copy_model.py:116`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1047. full_name (Low)

- Location: `unittests/test_copy_model.py:146`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1048. full_name (Low)

- Location: `unittests/test_copy_model.py:179`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1049. full_name (Low)

- Location: `unittests/test_copy_model.py:200`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1050. full_name (Low)

- Location: `unittests/test_copy_model.py:224`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1051. full_name (Low)

- Location: `unittests/test_copy_model.py:243`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1052. full_name (Low)

- Location: `unittests/test_copy_model.py:262`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1053. full_name (Low)

- Location: `unittests/test_copy_model.py:290`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1054. full_name (Low)

- Location: `unittests/test_copy_model.py:315`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1055. full_name (Low)

- Location: `unittests/test_copy_model.py:336`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1056. full_name (Low)

- Location: `unittests/test_copy_model.py:355`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1057. full_name (Low)

- Location: `unittests/test_copy_model.py:374`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1058. full_name (Low)

- Location: `unittests/test_copy_model.py:402`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1059. full_name (Low)

- Location: `unittests/test_dashboard.py:208`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1060. full_name (Low)

- Location: `unittests/test_dashboard.py:209`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_dashboard.py:209` -> `unittests/test_dashboard.py:216`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1061. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:72`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1062. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:73`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1063. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:74`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1064. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:75`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1065. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:76`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1066. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:77`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1067. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:104`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1068. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:105`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1069. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:122`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1070. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:123`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1071. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:142`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1072. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:143`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1073. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:144`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1074. full_name (Low)

- Location: `unittests/test_deduplication_logic.py:164`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_deduplication_logic.py:164` -> `unittests/test_deduplication_logic.py:166`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1075. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1112`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1076. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1116`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1077. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1136`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1078. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1157`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1079. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1197`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1080. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1207`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1081. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1210`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1082. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1211`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1083. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1223`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1084. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1225`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1085. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1234`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1086. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1240`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1087. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1241`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1088. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1253`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1089. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1263`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1090. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1269`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1091. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1270`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1092. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1283`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1093. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1293`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1094. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1352`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1095. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1481`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1096. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1494`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1097. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1521`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1098. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1534`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1099. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1558`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1100. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1572`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1101. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1579`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1102. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1593`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1103. aadhaar (Low)

- Location: `unittests/test_deduplication_logic.py:1786`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1104. full_name (Low)

- Location: `unittests/test_delete_with_endpoints_v3.py:58`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1105. full_name (Low)

- Location: `unittests/test_duplication_loops.py:21`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_duplication_loops.py:21` -> `unittests/test_duplication_loops.py:23`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1106. full_name (Low)

- Location: `unittests/test_edit_finding_endpoints.py:62`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1107. full_name (Low)

- Location: `unittests/test_edit_finding_endpoints.py:143`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1108. full_name (Low)

- Location: `unittests/test_edit_finding_endpoints.py:279`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1109. full_name (Low)

- Location: `unittests/test_endpoint_meta_import.py:172`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1110. full_name (Low)

- Location: `unittests/test_endpoint_meta_import.py:192`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1111. full_name (Low)

- Location: `unittests/test_endpoint_meta_import.py:378`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1112. full_name (Low)

- Location: `unittests/test_endpoint_meta_import.py:399`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1113. email (Low)

- Location: `unittests/test_endpoint_model.py:30`
- Match: value (`al********ar`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1114. email (Low)

- Location: `unittests/test_endpoint_model.py:43`
- Match: value (`al********ar`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_endpoint_model.py:43` -> `unittests/test_endpoint_model.py:228`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1115. full_name (Low)

- Location: `unittests/test_endpoint_status_cross_product_authz.py:49`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1116. aadhaar (Low)

- Location: `unittests/test_false_positive_history_logic.py:45`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1117. aadhaar (Low)

- Location: `unittests/test_false_positive_history_logic.py:46`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1118. aadhaar (Low)

- Location: `unittests/test_false_positive_history_logic.py:47`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1119. aadhaar (Low)

- Location: `unittests/test_false_positive_history_logic.py:48`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1120. aadhaar (Low)

- Location: `unittests/test_false_positive_history_logic.py:49`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1121. aadhaar (Low)

- Location: `unittests/test_false_positive_history_logic.py:50`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1122. aadhaar (Low)

- Location: `unittests/test_false_positive_history_logic.py:77`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1123. aadhaar (Low)

- Location: `unittests/test_false_positive_history_logic.py:78`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1124. aadhaar (Low)

- Location: `unittests/test_false_positive_history_logic.py:95`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1125. aadhaar (Low)

- Location: `unittests/test_false_positive_history_logic.py:96`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1126. aadhaar (Low)

- Location: `unittests/test_false_positive_history_logic.py:115`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1127. aadhaar (Low)

- Location: `unittests/test_false_positive_history_logic.py:116`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1128. aadhaar (Low)

- Location: `unittests/test_false_positive_history_logic.py:117`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1129. full_name (Low)

- Location: `unittests/test_false_positive_history_logic.py:133`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_false_positive_history_logic.py:133` -> `unittests/test_false_positive_history_logic.py:135`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1130. aadhaar (Low)

- Location: `unittests/test_false_positive_history_logic.py:1861`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1131. full_name (Low)

- Location: `unittests/test_filter_finding_mitigation.py:48`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1132. email (Low)

- Location: `unittests/test_filter_finding_mitigation.py:49`
- Match: value (`mi********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1133. email (Low)

- Location: `unittests/test_filter_finding_mitigation.py:49`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1134. full_name (Low)

- Location: `unittests/test_filter_finding_mitigation.py:172`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1135. email (Low)

- Location: `unittests/test_filter_finding_mitigation.py:173`
- Match: value (`mi********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1136. email (Low)

- Location: `unittests/test_filter_finding_mitigation.py:173`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1137. full_name (Low)

- Location: `unittests/test_finding_group_filter_context.py:30`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1138. full_name (Low)

- Location: `unittests/test_finding_helper.py:258`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1139. full_name (Low)

- Location: `unittests/test_finding_list_location_breadcrumb.py:71`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1140. full_name (Low)

- Location: `unittests/test_finding_list_location_breadcrumb.py:126`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1141. full_name (Low)

- Location: `unittests/test_finding_model.py:388`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1142. full_name (Low)

- Location: `unittests/test_finding_model.py:513`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1143. full_name (Low)

- Location: `unittests/test_finding_model.py:560`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_finding_model.py:560` -> `unittests/test_finding_model.py:562`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1144. full_name (Low)

- Location: `unittests/test_finding_model.py:575`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1145. full_name (Low)

- Location: `unittests/test_finding_model.py:600`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1146. full_name (Low)

- Location: `unittests/test_finding_model.py:632`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1147. full_name (Low)

- Location: `unittests/test_finding_model.py:671`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1148. full_name (Low)

- Location: `unittests/test_finding_model.py:704`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1149. full_name (Low)

- Location: `unittests/test_finding_template_merge_endpoints_v3.py:54`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1150. full_name (Low)

- Location: `unittests/test_fk_reassignment_authorization.py:89`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1151. full_name (Low)

- Location: `unittests/test_fk_reassignment_authorization.py:357`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1152. full_name (Low)

- Location: `unittests/test_generic_meta_import.py:18`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1153. full_name (Low)

- Location: `unittests/test_import_execution_mode.py:29`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1154. full_name (Low)

- Location: `unittests/test_import_reimport.py:2030`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1155. full_name (Low)

- Location: `unittests/test_import_reimport.py:2041`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1156. full_name (Low)

- Location: `unittests/test_import_reimport.py:2325`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_import_reimport.py:2325` -> `unittests/test_import_reimport.py:2327`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1157. full_name (Low)

- Location: `unittests/test_import_reimport.py:3124`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_import_reimport.py:3124` -> `unittests/test_import_reimport.py:3126`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1158. full_name (Low)

- Location: `unittests/test_importers_closeold.py:17`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1159. full_name (Low)

- Location: `unittests/test_importers_closeold.py:64`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1160. full_name (Low)

- Location: `unittests/test_importers_closeold.py:123`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1161. full_name (Low)

- Location: `unittests/test_importers_closeold.py:182`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1162. full_name (Low)

- Location: `unittests/test_importers_deduplication.py:36`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_importers_deduplication.py:36` -> `unittests/test_importers_deduplication.py:40`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1163. full_name (Low)

- Location: `unittests/test_importers_importer.py:55`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1164. full_name (Low)

- Location: `unittests/test_importers_importer.py:68`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1165. full_name (Low)

- Location: `unittests/test_importers_importer.py:97`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1166. full_name (Low)

- Location: `unittests/test_importers_importer.py:133`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1167. full_name (Low)

- Location: `unittests/test_importers_importer.py:170`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1168. full_name (Low)

- Location: `unittests/test_importers_importer.py:210`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1169. full_name (Low)

- Location: `unittests/test_importers_importer.py:271`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1170. full_name (Low)

- Location: `unittests/test_importers_importer.py:341`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1171. full_name (Low)

- Location: `unittests/test_importers_importer.py:410`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1172. full_name (Low)

- Location: `unittests/test_importers_importer.py:411`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1173. full_name (Low)

- Location: `unittests/test_importers_importer.py:575`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1174. full_name (Low)

- Location: `unittests/test_importers_importer.py:576`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1175. full_name (Low)

- Location: `unittests/test_importers_importer.py:770`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1176. full_name (Low)

- Location: `unittests/test_importers_importer.py:1046`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1177. full_name (Low)

- Location: `unittests/test_importers_performance.py:69`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1178. full_name (Low)

- Location: `unittests/test_importers_performance.py:122`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1179. full_name (Low)

- Location: `unittests/test_importers_performance.py:161`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1180. full_name (Low)

- Location: `unittests/test_importers_performance.py:191`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1181. full_name (Low)

- Location: `unittests/test_importers_performance.py:221`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1182. full_name (Low)

- Location: `unittests/test_importers_performance.py:249`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1183. full_name (Low)

- Location: `unittests/test_importers_performance.py:365`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_importers_performance.py:365` -> `unittests/test_importers_performance.py:367`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1184. full_name (Low)

- Location: `unittests/test_importers_performance.py:389`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_importers_performance.py:389` -> `unittests/test_importers_performance.py:391`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1185. full_name (Low)

- Location: `unittests/test_importers_performance.py:430`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1186. full_name (Low)

- Location: `unittests/test_importers_performance.py:458`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1187. full_name (Low)

- Location: `unittests/test_importers_performance.py:545`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_importers_performance.py:545` -> `unittests/test_importers_performance.py:547`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1188. full_name (Low)

- Location: `unittests/test_importers_performance.py:692`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_importers_performance.py:692` -> `unittests/test_importers_performance.py:694`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1189. full_name (Low)

- Location: `unittests/test_importers_performance.py:716`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_importers_performance.py:716` -> `unittests/test_importers_performance.py:718`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1190. full_name (Low)

- Location: `unittests/test_importers_performance.py:751`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1191. full_name (Low)

- Location: `unittests/test_importers_performance.py:773`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1192. full_name (Low)

- Location: `unittests/test_importers_performance.py:844`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_importers_performance.py:844` -> `unittests/test_importers_performance.py:846`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1193. full_name (Low)

- Location: `unittests/test_jira_config_product.py:24`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1194. full_name (Low)

- Location: `unittests/test_jira_config_product.py:54`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1195. full_name (Low)

- Location: `unittests/test_jira_config_product.py:55`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1196. full_name (Low)

- Location: `unittests/test_jira_config_product.py:56`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1197. full_name (Low)

- Location: `unittests/test_jira_config_product.py:92`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1198. full_name (Low)

- Location: `unittests/test_jira_finding_group_perf.py:24`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_jira_finding_group_perf.py:24` -> `unittests/test_jira_finding_group_perf.py:25`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1199. full_name (Low)

- Location: `unittests/test_jira_import_and_pushing_api.py:75`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1200. full_name (Low)

- Location: `unittests/test_jira_import_and_pushing_api.py:1044`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1201. full_name (Low)

- Location: `unittests/test_jira_import_and_pushing_api.py:1115`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1202. full_name (Low)

- Location: `unittests/test_jira_webhook.py:26`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1203. full_name (Low)

- Location: `unittests/test_jira_webhook.py:40`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1204. email (Low)

- Location: `unittests/test_jira_webhook.py:57`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1205. full_name (Low)

- Location: `unittests/test_jira_webhook.py:64`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1206. email (Low)

- Location: `unittests/test_jira_webhook.py:65`
- Match: value (`da********nl`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1207. full_name (Low)

- Location: `unittests/test_jira_webhook.py:78`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1208. email (Low)

- Location: `unittests/test_jira_webhook.py:79`
- Match: value (`da********nl`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1209. full_name (Low)

- Location: `unittests/test_jira_webhook.py:101`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1210. email (Low)

- Location: `unittests/test_jira_webhook.py:103`
- Match: value (`va********nl`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1211. full_name (Low)

- Location: `unittests/test_jira_webhook.py:192`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1212. email (Low)

- Location: `unittests/test_jira_webhook.py:194`
- Match: value (`va********nl`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1213. full_name (Low)

- Location: `unittests/test_jira_webhook.py:234`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1214. email (Low)

- Location: `unittests/test_jira_webhook.py:237`
- Match: value (`de********nl`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1215. full_name (Low)

- Location: `unittests/test_jira_webhook.py:252`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1216. email (Low)

- Location: `unittests/test_jira_webhook.py:255`
- Match: value (`de********nl`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1217. full_name (Low)

- Location: `unittests/test_jira_webhook.py:284`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1218. email (Low)

- Location: `unittests/test_jira_webhook.py:286`
- Match: value (`va********nl`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1219. full_name (Low)

- Location: `unittests/test_jira_webhook.py:299`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1220. email (Low)

- Location: `unittests/test_jira_webhook.py:301`
- Match: value (`va********nl`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1221. full_name (Low)

- Location: `unittests/test_jira_webhook.py:319`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1222. email (Low)

- Location: `unittests/test_jira_webhook.py:321`
- Match: value (`va********nl`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1223. full_name (Low)

- Location: `unittests/test_jira_webhook.py:334`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1224. email (Low)

- Location: `unittests/test_jira_webhook.py:336`
- Match: value (`va********nl`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1225. full_name (Low)

- Location: `unittests/test_jira_webhook.py:368`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1226. email (Low)

- Location: `unittests/test_jira_webhook.py:370`
- Match: value (`va********nl`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1227. full_name (Low)

- Location: `unittests/test_jira_webhook.py:383`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1228. email (Low)

- Location: `unittests/test_jira_webhook.py:385`
- Match: value (`va********nl`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1229. email (Low)

- Location: `unittests/test_jira_webhook.py:506`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1230. email (Low)

- Location: `unittests/test_jira_webhook.py:507`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1231. email (Low)

- Location: `unittests/test_jira_webhook.py:514`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1232. email (Low)

- Location: `unittests/test_jira_webhook.py:516`
- Match: value (`de********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1233. full_name (Low)

- Location: `unittests/test_jira_webhook.py:516`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1234. email (Low)

- Location: `unittests/test_jira_webhook.py:519`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1235. email (Low)

- Location: `unittests/test_jira_webhook.py:520`
- Match: value (`de********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1236. full_name (Low)

- Location: `unittests/test_jira_webhook.py:533`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1237. full_name (Low)

- Location: `unittests/test_jira_webhook.py:790`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1238. full_name (Low)

- Location: `unittests/test_location_finding_reference_authz.py:56`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1239. full_name (Low)

- Location: `unittests/test_location_finding_reference_authz.py:60`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1240. full_name (Low)

- Location: `unittests/test_location_finding_reference_authz.py:144`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1241. email (Low)

- Location: `unittests/test_location_models.py:23`
- Match: value (`al********ar`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1242. email (Low)

- Location: `unittests/test_location_models.py:36`
- Match: value (`al********ar`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1243. full_name (Low)

- Location: `unittests/test_metrics_queries.py:60`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_metrics_queries.py:60` -> `unittests/test_metrics_queries.py:62`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1244. full_name (Low)

- Location: `unittests/test_metrics_queries.py:71`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1245. full_name (Low)

- Location: `unittests/test_metrics_queries.py:276`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_metrics_queries.py:276` -> `unittests/test_metrics_queries.py:278`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1246. full_name (Low)

- Location: `unittests/test_metrics_queries.py:284`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1247. full_name (Low)

- Location: `unittests/test_middleware_login_required.py:24`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1248. full_name (Low)

- Location: `unittests/test_middleware_login_required.py:34`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1249. full_name (Low)

- Location: `unittests/test_notifications.py:54`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_notifications.py:54` -> `unittests/test_notifications.py:62`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1250. full_name (Low)

- Location: `unittests/test_notifications.py:55`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_notifications.py:55` -> `unittests/test_notifications.py:70`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1251. email (Low)

- Location: `unittests/test_notifications.py:60`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1252. email (Low)

- Location: `unittests/test_notifications.py:66`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1253. email (Low)

- Location: `unittests/test_notifications.py:67`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1254. email (Low)

- Location: `unittests/test_notifications.py:77`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1255. email (Low)

- Location: `unittests/test_notifications.py:82`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1256. email (Low)

- Location: `unittests/test_notifications.py:87`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1257. email (Low)

- Location: `unittests/test_notifications.py:92`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1258. email (Low)

- Location: `unittests/test_notifications.py:95`
- Match: field_name (`****`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1259. full_name (Low)

- Location: `unittests/test_notifications.py:103`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1260. full_name (Low)

- Location: `unittests/test_notifications.py:150`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1261. full_name (Low)

- Location: `unittests/test_notifications.py:220`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1262. full_name (Low)

- Location: `unittests/test_notifications.py:307`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_notifications.py:307`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1263. full_name (Low)

- Location: `unittests/test_notifications.py:309`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_notifications.py:309`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1264. full_name (Low)

- Location: `unittests/test_notifications.py:380`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_notifications.py:380` -> `unittests/test_notifications.py:381`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1265. full_name (Low)

- Location: `unittests/test_notifications.py:382`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_notifications.py:382` -> `unittests/test_notifications.py:383`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1266. full_name (Low)

- Location: `unittests/test_notifications.py:404`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1267. full_name (Low)

- Location: `unittests/test_notifications.py:406`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1268. full_name (Low)

- Location: `unittests/test_notifications.py:408`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1269. full_name (Low)

- Location: `unittests/test_notifications.py:447`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1270. full_name (Low)

- Location: `unittests/test_notifications.py:450`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1271. email (Low)

- Location: `unittests/test_notifications.py:510`
- Match: value (`re********om`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_notifications.py:510`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1272. email (Low)

- Location: `unittests/test_notifications.py:510`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_notifications.py:510`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1273. full_name (Low)

- Location: `unittests/test_notifications.py:510`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_notifications.py:510`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1274. full_name (Low)

- Location: `unittests/test_notifications.py:570`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1275. full_name (Low)

- Location: `unittests/test_notifications.py:645`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_notifications.py:645` -> `unittests/test_notifications.py:647`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1276. full_name (Low)

- Location: `unittests/test_notifications.py:707`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_notifications.py:707` -> `unittests/test_notifications.py:709`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1277. full_name (Low)

- Location: `unittests/test_notifications.py:735`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1278. full_name (Low)

- Location: `unittests/test_notifications.py:1295`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1279. email (Low)

- Location: `unittests/test_notifications.py:1298`
- Match: value (`us********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1280. email (Low)

- Location: `unittests/test_notifications.py:1298`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1281. full_name (Low)

- Location: `unittests/test_os_message.py:326`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1282. full_name (Low)

- Location: `unittests/test_pdf_report_rendering.py:84`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1283. full_name (Low)

- Location: `unittests/test_permissions_audit.py:111`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1284. full_name (Low)

- Location: `unittests/test_permissions_audit.py:116`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1285. full_name (Low)

- Location: `unittests/test_permissions_audit.py:217`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1286. full_name (Low)

- Location: `unittests/test_permissions_audit.py:229`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1287. full_name (Low)

- Location: `unittests/test_permissions_audit.py:298`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1288. full_name (Low)

- Location: `unittests/test_permissions_audit.py:405`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1289. full_name (Low)

- Location: `unittests/test_permissions_audit.py:447`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1290. full_name (Low)

- Location: `unittests/test_permissions_audit.py:466`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1291. full_name (Low)

- Location: `unittests/test_permissions_audit.py:483`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1292. full_name (Low)

- Location: `unittests/test_permissions_audit.py:518`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1293. full_name (Low)

- Location: `unittests/test_permissions_audit.py:542`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1294. full_name (Low)

- Location: `unittests/test_permissions_audit.py:552`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1295. full_name (Low)

- Location: `unittests/test_permissions_audit.py:581`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1296. full_name (Low)

- Location: `unittests/test_permissions_audit.py:607`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1297. full_name (Low)

- Location: `unittests/test_permissions_audit.py:617`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1298. full_name (Low)

- Location: `unittests/test_permissions_audit.py:642`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1299. full_name (Low)

- Location: `unittests/test_permissions_audit.py:688`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1300. full_name (Low)

- Location: `unittests/test_permissions_audit.py:786`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1301. full_name (Low)

- Location: `unittests/test_permissions_audit.py:791`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1302. full_name (Low)

- Location: `unittests/test_permissions_audit.py:796`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1303. full_name (Low)

- Location: `unittests/test_permissions_audit.py:894`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1304. full_name (Low)

- Location: `unittests/test_permissions_audit.py:897`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1305. full_name (Low)

- Location: `unittests/test_permissions_audit.py:1035`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1306. full_name (Low)

- Location: `unittests/test_permissions_audit.py:1055`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1307. full_name (Low)

- Location: `unittests/test_permissions_audit.py:1104`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1308. full_name (Low)

- Location: `unittests/test_permissions_audit.py:1140`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1309. full_name (Low)

- Location: `unittests/test_permissions_audit.py:1199`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1310. full_name (Low)

- Location: `unittests/test_permissions_audit.py:1209`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1311. full_name (Low)

- Location: `unittests/test_permissions_audit.py:1246`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1312. full_name (Low)

- Location: `unittests/test_permissions_audit.py:1255`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1313. full_name (Low)

- Location: `unittests/test_permissions_audit.py:1280`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1314. full_name (Low)

- Location: `unittests/test_permissions_audit.py:1285`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1315. full_name (Low)

- Location: `unittests/test_permissions_audit.py:1352`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1316. full_name (Low)

- Location: `unittests/test_permissions_audit.py:1357`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1317. full_name (Low)

- Location: `unittests/test_permissions_audit.py:1779`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1318. full_name (Low)

- Location: `unittests/test_permissions_audit.py:1804`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1319. full_name (Low)

- Location: `unittests/test_prepare_duplicates_for_delete.py:44`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_prepare_duplicates_for_delete.py:44` -> `unittests/test_prepare_duplicates_for_delete.py:501`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1320. full_name (Low)

- Location: `unittests/test_prepare_duplicates_for_delete.py:501`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_prepare_duplicates_for_delete.py:501`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1321. full_name (Low)

- Location: `unittests/test_product_endpoint_report_scoping.py:39`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1322. full_name (Low)

- Location: `unittests/test_product_endpoint_report_scoping.py:62`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1323. full_name (Low)

- Location: `unittests/test_product_grading.py:14`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_product_grading.py:14` -> `unittests/test_product_grading.py:16`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1324. full_name (Low)

- Location: `unittests/test_product_metrics_closed_count.py:33`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1325. full_name (Low)

- Location: `unittests/test_reimport_prefetch.py:74`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1326. full_name (Low)

- Location: `unittests/test_reimport_prefetch.py:92`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1327. full_name (Low)

- Location: `unittests/test_reimport_prefetch.py:109`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1328. full_name (Low)

- Location: `unittests/test_remove_endpoints_from_finding.py:38`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1329. full_name (Low)

- Location: `unittests/test_remove_endpoints_from_finding.py:40`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1330. full_name (Low)

- Location: `unittests/test_rest_framework.py:361`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1331. full_name (Low)

- Location: `unittests/test_rest_framework.py:575`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1332. full_name (Low)

- Location: `unittests/test_rest_framework.py:649`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1333. full_name (Low)

- Location: `unittests/test_rest_framework.py:655`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1334. full_name (Low)

- Location: `unittests/test_rest_framework.py:739`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1335. full_name (Low)

- Location: `unittests/test_rest_framework.py:792`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1336. full_name (Low)

- Location: `unittests/test_rest_framework.py:925`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1337. full_name (Low)

- Location: `unittests/test_rest_framework.py:995`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1338. full_name (Low)

- Location: `unittests/test_rest_framework.py:1026`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1339. full_name (Low)

- Location: `unittests/test_rest_framework.py:1096`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1340. full_name (Low)

- Location: `unittests/test_rest_framework.py:1815`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1341. full_name (Low)

- Location: `unittests/test_rest_framework.py:1841`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1342. full_name (Low)

- Location: `unittests/test_rest_framework.py:1842`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1343. full_name (Low)

- Location: `unittests/test_rest_framework.py:1902`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1344. full_name (Low)

- Location: `unittests/test_rest_framework.py:1903`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1345. full_name (Low)

- Location: `unittests/test_rest_framework.py:1966`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1346. full_name (Low)

- Location: `unittests/test_rest_framework.py:2388`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1347. full_name (Low)

- Location: `unittests/test_rest_framework.py:2474`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1348. full_name (Low)

- Location: `unittests/test_rest_framework.py:2738`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1349. full_name (Low)

- Location: `unittests/test_rest_framework.py:2831`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1350. full_name (Low)

- Location: `unittests/test_rest_framework.py:2832`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1351. full_name (Low)

- Location: `unittests/test_rest_framework.py:2849`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1352. email (Low)

- Location: `unittests/test_rest_framework.py:2852`
- Match: value (`ex********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1353. email (Low)

- Location: `unittests/test_rest_framework.py:2852`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1354. full_name (Low)

- Location: `unittests/test_rest_framework.py:2892`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1355. phone_india (Low)

- Location: `unittests/test_rest_framework.py:2908`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1356. full_name (Low)

- Location: `unittests/test_rest_framework.py:2910`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1357. full_name (Low)

- Location: `unittests/test_rest_framework.py:2923`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1358. full_name (Low)

- Location: `unittests/test_rest_framework.py:2993`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1359. full_name (Low)

- Location: `unittests/test_rest_framework.py:3024`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1360. full_name (Low)

- Location: `unittests/test_rest_framework.py:3056`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1361. full_name (Low)

- Location: `unittests/test_rest_framework.py:3088`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1362. full_name (Low)

- Location: `unittests/test_rest_framework.py:3120`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1363. full_name (Low)

- Location: `unittests/test_rest_framework.py:3123`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1364. full_name (Low)

- Location: `unittests/test_rest_framework.py:3155`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1365. full_name (Low)

- Location: `unittests/test_rest_framework.py:3187`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1366. full_name (Low)

- Location: `unittests/test_rest_framework.py:3198`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1367. full_name (Low)

- Location: `unittests/test_rest_framework.py:3254`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1368. full_name (Low)

- Location: `unittests/test_rest_framework.py:3284`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1369. full_name (Low)

- Location: `unittests/test_rest_framework.py:3317`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1370. full_name (Low)

- Location: `unittests/test_rest_framework.py:3320`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1371. full_name (Low)

- Location: `unittests/test_rest_framework.py:3353`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1372. full_name (Low)

- Location: `unittests/test_rest_framework.py:3385`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1373. full_name (Low)

- Location: `unittests/test_rest_framework.py:3410`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1374. full_name (Low)

- Location: `unittests/test_rest_framework.py:3443`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1375. full_name (Low)

- Location: `unittests/test_rest_framework.py:3475`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1376. full_name (Low)

- Location: `unittests/test_rest_framework.py:3507`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1377. full_name (Low)

- Location: `unittests/test_rest_framework.py:3534`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1378. full_name (Low)

- Location: `unittests/test_rest_framework.py:3563`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1379. full_name (Low)

- Location: `unittests/test_rest_framework.py:3601`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1380. full_name (Low)

- Location: `unittests/test_rest_framework.py:3960`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1381. full_name (Low)

- Location: `unittests/test_rest_framework.py:3971`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1382. full_name (Low)

- Location: `unittests/test_rest_framework.py:3974`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1383. full_name (Low)

- Location: `unittests/test_risk_acceptance_api.py:34`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_risk_acceptance_api.py:34`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1384. full_name (Low)

- Location: `unittests/test_system_settings.py:53`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1385. address (Low)

- Location: `unittests/test_system_settings.py:248`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1386. full_name (Low)

- Location: `unittests/test_tag_inheritance.py:55`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1387. full_name (Low)

- Location: `unittests/test_tag_inheritance.py:715`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_tag_inheritance.py:715` -> `unittests/test_tag_inheritance.py:717`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1388. full_name (Low)

- Location: `unittests/test_tag_inheritance.py:733`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_tag_inheritance.py:733` -> `unittests/test_tag_inheritance.py:735`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1389. full_name (Low)

- Location: `unittests/test_tag_inheritance_perf.py:48`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1390. full_name (Low)

- Location: `unittests/test_tag_inheritance_perf.py:178`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1391. full_name (Low)

- Location: `unittests/test_tag_inheritance_perf.py:195`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1392. full_name (Low)

- Location: `unittests/test_tag_utils_bulk.py:379`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1393. full_name (Low)

- Location: `unittests/test_tags.py:389`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_tags.py:389` -> `unittests/test_tags.py:391`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1394. full_name (Low)

- Location: `unittests/test_tags.py:406`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_tags.py:406` -> `unittests/test_tags.py:408`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1395. full_name (Low)

- Location: `unittests/test_update_import_history.py:64`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1396. full_name (Low)

- Location: `unittests/test_user_queries.py:42`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1397. full_name (Low)

- Location: `unittests/test_user_queries.py:45`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1398. full_name (Low)

- Location: `unittests/test_user_queries.py:49`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1399. full_name (Low)

- Location: `unittests/test_user_queries.py:54`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1400. full_name (Low)

- Location: `unittests/test_user_queries.py:58`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1401. full_name (Low)

- Location: `unittests/test_user_queries.py:62`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1402. full_name (Low)

- Location: `unittests/test_user_queries.py:139`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1403. full_name (Low)

- Location: `unittests/test_user_queries.py:144`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1404. full_name (Low)

- Location: `unittests/test_user_queries.py:148`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1405. full_name (Low)

- Location: `unittests/test_user_queries.py:152`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1406. full_name (Low)

- Location: `unittests/test_user_queries.py:156`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1407. full_name (Low)

- Location: `unittests/test_user_queries.py:238`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1408. full_name (Low)

- Location: `unittests/test_user_queries.py:243`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1409. full_name (Low)

- Location: `unittests/test_user_queries.py:247`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1410. full_name (Low)

- Location: `unittests/test_user_queries.py:251`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1411. full_name (Low)

- Location: `unittests/test_user_queries.py:255`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1412. full_name (Low)

- Location: `unittests/test_user_queries.py:259`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1413. full_name (Low)

- Location: `unittests/test_user_queries.py:263`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_user_queries.py:263` -> `unittests/test_user_queries.py:388`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1414. full_name (Low)

- Location: `unittests/test_user_queries.py:384`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_user_queries.py:384`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1415. full_name (Low)

- Location: `unittests/test_user_queries.py:385`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_user_queries.py:385`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1416. full_name (Low)

- Location: `unittests/test_user_queries.py:386`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_user_queries.py:386`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1417. full_name (Low)

- Location: `unittests/test_user_queries.py:388`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_user_queries.py:388`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1418. full_name (Low)

- Location: `unittests/test_user_ui_timestamps.py:23`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1419. email (Low)

- Location: `unittests/test_user_ui_timestamps.py:26`
- Match: value (`ui********om`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_user_ui_timestamps.py:26` -> `unittests/test_user_ui_timestamps.py:122`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1420. email (Low)

- Location: `unittests/test_user_ui_timestamps.py:26`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_user_ui_timestamps.py:26`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1421. full_name (Low)

- Location: `unittests/test_user_ui_timestamps.py:26`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_user_ui_timestamps.py:26`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1422. email (Low)

- Location: `unittests/test_user_ui_timestamps.py:47`
- Match: value (`pw********om`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_user_ui_timestamps.py:47` -> `unittests/test_user_ui_timestamps.py:49`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1423. email (Low)

- Location: `unittests/test_user_ui_timestamps.py:47`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_user_ui_timestamps.py:47`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1424. full_name (Low)

- Location: `unittests/test_user_ui_timestamps.py:47`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_user_ui_timestamps.py:47`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1425. email (Low)

- Location: `unittests/test_user_ui_timestamps.py:69`
- Match: value (`pw********om`)
- Validator confirmed: no
- Flow trace: Propagated flow: `unittests/test_user_ui_timestamps.py:69` -> `unittests/test_user_ui_timestamps.py:71`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1426. email (Low)

- Location: `unittests/test_user_ui_timestamps.py:69`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_user_ui_timestamps.py:69`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1427. full_name (Low)

- Location: `unittests/test_user_ui_timestamps.py:69`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_user_ui_timestamps.py:69`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1428. full_name (Low)

- Location: `unittests/test_user_ui_timestamps.py:102`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1429. full_name (Low)

- Location: `unittests/test_user_ui_timestamps.py:115`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1430. full_name (Low)

- Location: `unittests/test_user_ui_timestamps.py:123`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1431. email (Low)

- Location: `unittests/test_user_ui_timestamps.py:126`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1432. full_name (Low)

- Location: `unittests/test_user_validators.py:50`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_user_validators.py:50`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1433. email (Low)

- Location: `unittests/test_utils.py:120`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1434. address (Low)

- Location: `unittests/test_utils_ssrf.py:40`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1435. address (Low)

- Location: `unittests/test_utils_ssrf.py:44`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1436. address (Low)

- Location: `unittests/test_utils_ssrf.py:48`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1437. address (Low)

- Location: `unittests/test_utils_ssrf.py:52`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1438. address (Low)

- Location: `unittests/test_utils_ssrf.py:61`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1439. address (Low)

- Location: `unittests/test_utils_ssrf.py:62`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1440. full_name (Low)

- Location: `unittests/test_v3_endpoint_route_authz.py:64`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_v3_endpoint_route_authz.py:64`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1441. full_name (Low)

- Location: `unittests/test_v3_endpoint_route_authz.py:65`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_v3_endpoint_route_authz.py:65`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1442. full_name (Low)

- Location: `unittests/test_v3_endpoint_route_authz.py:302`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_v3_endpoint_route_authz.py:302`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1443. full_name (Low)

- Location: `unittests/test_view_engineer_metrics.py:25`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1444. full_name (Low)

- Location: `unittests/test_view_engineer_metrics.py:26`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1445. full_name (Low)

- Location: `unittests/test_view_engineer_metrics.py:27`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1446. full_name (Low)

- Location: `unittests/test_view_engineer_metrics.py:101`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1447. full_name (Low)

- Location: `unittests/test_view_engineer_metrics.py:109`
- Match: field_name (`fu*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1448. full_name (Low)

- Location: `unittests/test_view_engineer_metrics.py:276`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1449. email (Low)

- Location: `unittests/test_view_engineer_metrics.py:277`
- Match: value (`em********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1450. email (Low)

- Location: `unittests/test_view_engineer_metrics.py:277`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1451. full_name (Low)

- Location: `unittests/test_watson_async_search_index.py:22`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/test_watson_async_search_index.py:22`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1452. full_name (Low)

- Location: `unittests/test_watson_index_prefetch.py:140`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1453. address (Low)

- Location: `unittests/tools/test_alertlogic_parser.py:98`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1454. address (Low)

- Location: `unittests/tools/test_alertlogic_parser.py:116`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1455. email (Low)

- Location: `unittests/tools/test_anchore_grype_parser.py:160`
- Match: value (`pa********rg`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1456. email (Low)

- Location: `unittests/tools/test_anchore_grype_parser.py:161`
- Match: value (`pa********rg`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1457. email (Low)

- Location: `unittests/tools/test_anchore_grype_parser.py:164`
- Match: value (`pa********rg`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1458. email (Low)

- Location: `unittests/tools/test_anchore_grype_parser.py:192`
- Match: value (`pa********rg`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1459. email (Low)

- Location: `unittests/tools/test_anchore_grype_parser.py:195`
- Match: value (`pa********rg`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1460. email (Low)

- Location: `unittests/tools/test_anchore_grype_parser.py:222`
- Match: value (`pa********rg`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1461. email (Low)

- Location: `unittests/tools/test_anchore_grype_parser.py:225`
- Match: value (`pa********rg`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1462. address (Low)

- Location: `unittests/tools/test_appcheck_web_application_scanner_parser.py:374`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1463. address (Low)

- Location: `unittests/tools/test_appcheck_web_application_scanner_parser.py:375`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1464. address (Low)

- Location: `unittests/tools/test_appcheck_web_application_scanner_parser.py:376`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1465. address (Low)

- Location: `unittests/tools/test_appcheck_web_application_scanner_parser.py:378`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1466. address (Low)

- Location: `unittests/tools/test_appcheck_web_application_scanner_parser.py:406`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1467. address (Low)

- Location: `unittests/tools/test_appcheck_web_application_scanner_parser.py:408`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1468. address (Low)

- Location: `unittests/tools/test_appcheck_web_application_scanner_parser.py:411`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1469. address (Low)

- Location: `unittests/tools/test_appcheck_web_application_scanner_parser.py:414`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1470. address (Low)

- Location: `unittests/tools/test_appcheck_web_application_scanner_parser.py:431`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1471. address (Low)

- Location: `unittests/tools/test_appcheck_web_application_scanner_parser.py:432`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1472. bank_account (Low)

- Location: `unittests/tools/test_aws_prowler_parser.py:83`
- Match: value (`01********12`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1473. aadhaar (Low)

- Location: `unittests/tools/test_aws_prowler_v3plus_parser.py:24`
- Match: value (`99********99`)
- Validator confirmed: yes
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1474. aadhaar (Low)

- Location: `unittests/tools/test_aws_prowler_v3plus_parser.py:26`
- Match: value (`99********99`)
- Validator confirmed: yes
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1475. aadhaar (Low)

- Location: `unittests/tools/test_aws_prowler_v3plus_parser.py:35`
- Match: value (`99********99`)
- Validator confirmed: yes
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1476. aadhaar (Low)

- Location: `unittests/tools/test_aws_prowler_v3plus_parser.py:39`
- Match: value (`99********99`)
- Validator confirmed: yes
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1477. aadhaar (Low)

- Location: `unittests/tools/test_aws_prowler_v3plus_parser.py:43`
- Match: value (`99********99`)
- Validator confirmed: yes
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1478. bank_account (Low)

- Location: `unittests/tools/test_aws_prowler_v3plus_parser.py:43`
- Match: value (`99********99`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1479. bank_account (Low)

- Location: `unittests/tools/test_aws_prowler_v3plus_parser.py:71`
- Match: value (`12********12`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1480. bank_account (Low)

- Location: `unittests/tools/test_aws_prowler_v3plus_parser.py:94`
- Match: value (`12********12`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1481. bank_account (Low)

- Location: `unittests/tools/test_awssecurityhub_parser.py:44`
- Match: value (`01********12`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1482. bank_account (Low)

- Location: `unittests/tools/test_awssecurityhub_parser.py:144`
- Match: value (`12******90`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1483. bank_account (Low)

- Location: `unittests/tools/test_awssecurityhub_parser.py:145`
- Match: value (`12*****89`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1484. card_number (Low)

- Location: `unittests/tools/test_blackduck_binary_analysis_parser.py:35`
- Match: value (`30********23`)
- Validator confirmed: yes
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1485. full_name (Low)

- Location: `unittests/tools/test_checkmarx_cxflow_sast_parser.py:40`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1486. full_name (Low)

- Location: `unittests/tools/test_deepfence_threatmapper_parser.py:46`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1487. full_name (Low)

- Location: `unittests/tools/test_deepfence_threatmapper_parser.py:55`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1488. email (Low)

- Location: `unittests/tools/test_hydra_parser.py:43`
- Match: value (`bi********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1489. email (Low)

- Location: `unittests/tools/test_hydra_parser.py:61`
- Match: value (`bi********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1490. email (Low)

- Location: `unittests/tools/test_hydra_parser.py:79`
- Match: value (`bi********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1491. email (Low)

- Location: `unittests/tools/test_hydra_parser.py:95`
- Match: value (`bi********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1492. email (Low)

- Location: `unittests/tools/test_hydra_parser.py:103`
- Match: value (`jo********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1493. email (Low)

- Location: `unittests/tools/test_hydra_parser.py:111`
- Match: value (`ji********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1494. full_name (Low)

- Location: `unittests/tools/test_hydra_parser.py:121`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1495. full_name (Low)

- Location: `unittests/tools/test_hydra_parser.py:124`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1496. full_name (Low)

- Location: `unittests/tools/test_hydra_parser.py:127`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1497. email (Low)

- Location: `unittests/tools/test_immuniweb_parser.py:37`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1498. phone_india (Low)

- Location: `unittests/tools/test_mobsf_parser.py:64`
- Match: field_name (`PH*NE`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1499. address (Low)

- Location: `unittests/tools/test_nmap_parser.py:126`
- Match: field_name (`Ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1500. address (Low)

- Location: `unittests/tools/test_nmap_parser.py:138`
- Match: field_name (`Ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1501. address (Low)

- Location: `unittests/tools/test_nmap_parser.py:151`
- Match: field_name (`Ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1502. full_name (Low)

- Location: `unittests/tools/test_nuclei_parser.py:160`
- Match: field_name (`Us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1503. full_name (Low)

- Location: `unittests/tools/test_nuclei_parser.py:252`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1504. email (Low)

- Location: `unittests/tools/test_osv_scanner_parser.py:42`
- Match: value (`pa********rg`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1505. aadhaar (Low)

- Location: `unittests/tools/test_prowler_parser.py:35`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1506. email (Low)

- Location: `unittests/tools/test_prowler_parser.py:102`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1507. phone_india (Low)

- Location: `unittests/tools/test_prowler_parser.py:102`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1508. email (Low)

- Location: `unittests/tools/test_prowler_parser.py:136`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1509. phone_india (Low)

- Location: `unittests/tools/test_prowler_parser.py:136`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1510. address (Low)

- Location: `unittests/tools/test_prowler_parser.py:283`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1511. aadhaar (Low)

- Location: `unittests/tools/test_prowler_parser.py:330`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1512. address (Low)

- Location: `unittests/tools/test_prowler_parser.py:362`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1513. aadhaar (Low)

- Location: `unittests/tools/test_prowler_parser.py:406`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1514. aadhaar (Low)

- Location: `unittests/tools/test_prowler_parser.py:440`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1515. aadhaar (Low)

- Location: `unittests/tools/test_prowler_parser.py:474`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1516. aadhaar (Low)

- Location: `unittests/tools/test_prowler_parser.py:508`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1517. aadhaar (Low)

- Location: `unittests/tools/test_prowler_parser.py:549`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1518. aadhaar (Low)

- Location: `unittests/tools/test_prowler_parser.py:573`
- Match: field_name (`***`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1519. email (Low)

- Location: `unittests/tools/test_prowler_parser.py:610`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1520. phone_india (Low)

- Location: `unittests/tools/test_prowler_parser.py:610`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1521. email (Low)

- Location: `unittests/tools/test_prowler_parser.py:638`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1522. phone_india (Low)

- Location: `unittests/tools/test_prowler_parser.py:638`
- Match: field_name (`ph*ne`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1523. address (Low)

- Location: `unittests/tools/test_prowler_parser.py:680`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1524. email (Low)

- Location: `unittests/tools/test_prowler_parser.py:680`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1525. email (Low)

- Location: `unittests/tools/test_prowler_parser.py:682`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1526. address (Low)

- Location: `unittests/tools/test_prowler_parser.py:688`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1527. email (Low)

- Location: `unittests/tools/test_prowler_parser.py:688`
- Match: field_name (`Em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1528. email (Low)

- Location: `unittests/tools/test_prowler_parser.py:689`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1529. email (Low)

- Location: `unittests/tools/test_prowler_parser.py:703`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1530. address (Low)

- Location: `unittests/tools/test_prowler_parser.py:705`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1531. email (Low)

- Location: `unittests/tools/test_prowler_parser.py:705`
- Match: field_name (`em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1532. address (Low)

- Location: `unittests/tools/test_prowler_parser.py:805`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1533. aadhaar (Low)

- Location: `unittests/tools/test_ptart_parser.py:126`
- Match: value (`42********00`)
- Validator confirmed: yes
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1534. address (Low)

- Location: `unittests/tools/test_risk_recon_parser.py:39`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1535. address (Low)

- Location: `unittests/tools/test_rusty_hog_parser.py:38`
- Match: field_name (`ad***ss`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1536. email (Low)

- Location: `unittests/tools/test_rusty_hog_parser.py:38`
- Match: field_name (`Em*il`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1537. email (Low)

- Location: `unittests/tools/test_rusty_hog_parser.py:39`
- Match: value (`do********om`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1538. full_name (Low)

- Location: `unittests/tools/test_sarif_parser.py:542`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: Direct exposure at `unittests/tools/test_sarif_parser.py:542`
- Fix suggestion: Remove the PII from the sink, or mask/encrypt it before the sink call.

### 1539. bank_account (Low)

- Location: `unittests/tools/test_scout_suite_parser.py:67`
- Match: value (`43********94`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1540. phone_india (Low)

- Location: `unittests/tools/test_snyk_parser.py:161`
- Match: field_name (`Mo**le`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1541. phone_india (Low)

- Location: `unittests/tools/test_snyk_parser.py:164`
- Match: field_name (`Mo**le`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1542. full_name (Low)

- Location: `unittests/tools/test_sonarqube_parser.py:72`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1543. full_name (Low)

- Location: `unittests/tools/test_sonarqube_parser.py:122`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1544. full_name (Low)

- Location: `unittests/tools/test_sonarqube_parser.py:333`
- Match: field_name (`us****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

### 1545. email (Low)

- Location: `unittests/tools/test_sonarqube_parser.py:520`
- Match: value (`n@*******te`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1546. email (Low)

- Location: `unittests/tools/test_sonarqube_parser.py:523`
- Match: value (`n@********pt`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1547. email (Low)

- Location: `unittests/tools/test_sonarqube_parser.py:542`
- Match: value (`n@*******te`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Store only the minimum necessary value and protect it before logging or sharing.

### 1548. full_name (Low)

- Location: `unittests/tools/test_trivy_parser.py:95`
- Match: field_name (`us*****me`)
- Validator confirmed: no
- Flow trace: not observed
- Fix suggestion: Review the field usage and avoid sending or logging raw personal data.

