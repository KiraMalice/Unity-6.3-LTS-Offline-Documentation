---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Reporting.BuildReport.SummarizeErrors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Reporting.BuildReport.SummarizeErrors.html"
source_sha256: 336e81f8abf7f785ea91396c9e81dff958553cf245bab812a8787cc6f2ef1f79
---

# [BuildReport](Build.Reporting.BuildReport.md).SummarizeErrors

## Declaration

```csharp
public string SummarizeErrors();
```

### Description

Returns a string summarizing any errors that occurred during the build

Convenience method for summarizing errors (or exceptions) that occurred during a build into a single line of text.
If no error was logged this returns an empty string. If a single error was logged this reports the error messages. Otherwise it reports the number of errors, for example "5 errors".  
  
Note: To examine all errors, warnings and other messages recorded during a build you can enumerating through the build steps and check [BuildStep.messages](Build.Reporting.BuildStep-messages.md).
And to retrieve the count of errors call [BuildSummary.totalErrors](Build.Reporting.BuildSummary-totalErrors.md).
