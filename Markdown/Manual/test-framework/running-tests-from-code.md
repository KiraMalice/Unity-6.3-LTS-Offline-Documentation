---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/test-framework/running-tests-from-code.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/test-framework/running-tests-from-code.html"
source_sha256: 43ea7147b52a6b660b5a06a442a9bbe1a45c2b8b0419dbafd8c6bc5707063357
---

# Running tests from code

You can invoke Unity Test Framework’s test runner from code with the [`TestRunnerAPI`](https://docs.unity3d.com/Packages/com.unity.test-framework@latest/index.html?subfolder=/api/UnityEditor.TestTools.TestRunner.Api.TestRunnerApi.html) class, which lets you control which tests are run and retrieve test data and results.

| **Topic** | **Description** |
| --- | --- |
| **[Specify which tests to run](extension-run-tests.md)** | Compose [`Filter`](https://docs.unity3d.com/Packages/com.unity.test-framework@latest/index.html?subfolder=/api/UnityEditor.TestTools.TestRunner.Api.Filter.html) objects for the [`TestRunnerAPI`](https://docs.unity3d.com/Packages/com.unity.test-framework@latest/index.html?subfolder=/api/UnityEditor.TestTools.TestRunner.Api.TestRunnerApi.html) to determine which tests to include in a test run. |
| **[Retrieving test results](extension-get-test-results.md)** | Register to receive callbacks from the test runner at the start or finish of an active test run or individual test. |
| **[Retrieve the list of tests](extension-retrieve-test-list.md)** | Retrieve the test tree for a given test mode (Edit mode or Play mode) from the test runner. |

## Additional resources

- [Run tests in the Test Runner window](workflow-run-test.md)
- [Run tests from the command line](run-tests-from-command-line.md)
