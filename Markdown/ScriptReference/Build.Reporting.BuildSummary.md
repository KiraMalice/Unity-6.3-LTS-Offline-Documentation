---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Reporting.BuildSummary.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Reporting.BuildSummary.html"
source_sha256: d3dad8cf1362756b6020c0cb70ac55f2806ead19923ec39af219bed325ff2408
---

# BuildSummary

struct in
UnityEditor.Build.Reporting

## Declaration

```csharp

```

### Description

Contains overall summary information about a build.

### Properties

| Property | Description |
| --- | --- |
| [buildEndedAt](Build.Reporting.BuildSummary-buildEndedAt.md) | The time the build ended. |
| [buildStartedAt](Build.Reporting.BuildSummary-buildStartedAt.md) | The time the build was started. |
| [buildType](Build.Reporting.BuildSummary-buildType.md) | The type of build. |
| [guid](Build.Reporting.BuildSummary-guid.md) | The Application.buildGUID of the build. |
| [multiProcessEnabled](Build.Reporting.BuildSummary-multiProcessEnabled.md) | Whether the multi-process option was enabled for the build. |
| [options](Build.Reporting.BuildSummary-options.md) | The BuildOptions used for the build, as passed to BuildPipeline.BuildPlayer. |
| [outputPath](Build.Reporting.BuildSummary-outputPath.md) | The output path for the build, as provided to BuildPipeline.BuildPlayer. |
| [platform](Build.Reporting.BuildSummary-platform.md) | The platform that the build was created for. |
| [platformGroup](Build.Reporting.BuildSummary-platformGroup.md) | The platform group the build was created for. |
| [result](Build.Reporting.BuildSummary-result.md) | The outcome of the build. |
| [totalErrors](Build.Reporting.BuildSummary-totalErrors.md) | The total number of errors and exceptions recorded during the build process. |
| [totalSize](Build.Reporting.BuildSummary-totalSize.md) | The total size of the build output, in bytes. |
| [totalTime](Build.Reporting.BuildSummary-totalTime.md) | The total time taken by the build process. |
| [totalWarnings](Build.Reporting.BuildSummary-totalWarnings.md) | The total number of warnings recorded during the build process. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetSubtarget](Build.Reporting.BuildSummary.GetSubtarget.md) | The subtarget that the build was created for. |
