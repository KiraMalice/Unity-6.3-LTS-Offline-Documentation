---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/test-framework/run-tests-from-command-line.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/test-framework/run-tests-from-command-line.html"
source_sha256: e7194e1884ebccbff07bf899af08a5ba4380e4890d8ea97cdb950baf1a01cfa9
---

# Run tests from the command line

You can run a test project from the Unity Editor command line. The following example demonstrates this on Windows:

```
Unity.exe -runTests -batchmode -projectPath PATH_TO_YOUR_PROJECT -testResults C:\temp\results.xml -testPlatform PS4
```

**Note**: Use the `-batchmode` option when running tests on the command line to remove the need for manual user inputs. For more information, refer to [Unity Editor command-line arguments](../EditorCommandLineArguments.md).

For the full list of Editor command line arguments provided by Unity Test Framework, refer to [Command-line reference](reference-command-line.md).

## Additional resources

- [Command-line reference](reference-command-line.md)
- [Unity Editor command-line arguments](../EditorCommandLineArguments.md)
