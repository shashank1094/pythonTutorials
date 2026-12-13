# DevsSecOps  Tutorials




### Software Composition Analysis (SCA) 

https://pypi.org/project/pip-audit/

```
(.venv) PS C:\Users\Shashank\PycharmProjects\pythonTutorials> pip-audit
Found 15 known vulnerabilities in 2 packages
Name       Version ID                  Fix Versions
---------- ------- ------------------- ------------
...
pip        25.1.1  PYSEC-2026-3721     26.2.0
...
setuptools 82.0.0  GHSA-xmj3-9gf7-h52w 84.1.0
...
```


---

### Static Application Security Testing (SAST)

https://bandit.readthedocs.io/en/latest/index.html

```
(.venv) PS C:\Users\Shashank\PycharmProjects\pythonTutorials\SASTpython> bandit -r ..
[main]  INFO    Found project level .bandit file: ..\.bandit
[main]  INFO    Using command line arg for selected targets
[main]  INFO    profile include tests: None
[main]  INFO    profile exclude tests: None
[main]  INFO    cli include tests: None
[main]  INFO    cli exclude tests: None
[main]  INFO    running on Python 3.14.0
Working... ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 100% 0:00:00
Run started:2026-12-13 00:18:45.666399+00:00

Test results:
>> Issue: [B110:try_except_pass] Try, Except, Pass detected.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b110_try_except_pass.html
   Location: ..\InterviewBit\byjus2.py:53:16
52                          _start = other_str.index(sub_str)
53                      except:
54                          pass
55                      if _start is not None:

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: ..\tutorials\InternationalSpaceStationApi.py:8:11
7       # Make a get request to get the latest position of the international space station from the opennotify api.
8       response = requests.get("http://api.open-notify.org/iss-now.json")
9       # Print the status code of the response.

--------------------------------------------------
>> Issue: [B608:hardcoded_sql_expressions] Possible SQL injection vector through string-based query construction.
   Severity: Medium   Confidence: Medium
   CWE: CWE-89 (https://cwe.mitre.org/data/definitions/89.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b608_hardcoded_sql_expressions.html
   Location: ..\tutorials\firstServer.py:34:29
33              conn = db_connect.connect()
34              query = conn.execute("select * from employees where EmployeeId =%d " % int(employee_id))
35              result = {'data': [dict(zip(tuple(query.keys()), i)) for i in query.cursor]}

--------------------------------------------------
>> Issue: [B403:blacklist] Consider possible security implications associated with pickle module.
   Severity: Low   Confidence: High
   CWE: CWE-502 (https://cwe.mitre.org/data/definitions/502.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b403-import-pickle
   Location: ..\tutorials\getstateSETSTATE.py:1:0
1       import pickle

Code scanned:
        Total lines of code: 6472
        Total lines skipped (#nosec): 0

Run metrics:
        Total issues (by severity):
                Undefined: 0
                Low: 13
                Medium: 8
                High: 0
        Total issues (by confidence):
                Undefined: 0
                Low: 6
                Medium: 2
                High: 13
Files skipped (0):
```