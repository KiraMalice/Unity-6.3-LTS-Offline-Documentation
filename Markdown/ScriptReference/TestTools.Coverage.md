---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TestTools.Coverage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TestTools.Coverage.html"
source_sha256: 02b21a959608ac092bf059d3f3664f39391f4c9bff132fa38fc45e5ba98cf407
---

# Coverage

class in
UnityEngine.TestTools

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Describes the interface for the code coverage data exposed by mono.

Use one of the following methods to enable coverage:
  
1) Use the [Coverage.enabled](TestTools.Coverage-enabled.md) API
  
2) Use the [Command line argument](../Manual/CommandLineArguments.md) `-enableCodeCoverage` in batchmode  
  
[Code Coverage](https://en.wikipedia.org/wiki/Code_coverage) is a measure of how much of your code has been executed. It is normally associated with automated tests, but you can gather coverage data in Unity at any time when the Editor is running. It is typically presented as a [report](https://docs.unity3d.com/Packages/com.unity.testtools.codecoverage@latest/index.html?subfolder=/manual/HowToInterpretResults.html) that shows the percentage of the code that has been executed. For automated testing the report does not measure the quality of tests, only whether your code is executed by PlayMode and EditMode tests. It is especially useful to check that critical or high risk areas of your code are covered, because they should receive the most rigorous testing.  
  
You can use the [Code Coverage package](https://docs.unity3d.com/Packages/com.unity.testtools.codecoverage@latest) to gather and present code coverage information from your automated tests. Additionally, the Code Coverage package offers a Coverage Recording feature which allows capturing coverage data on demand, for manual testing or when there are no automated tests in the project.

### Static Properties

| Property | Description |
| --- | --- |
| [enabled](TestTools.Coverage-enabled.md) | Enables or disables code coverage. Note that Code Coverage can affect the performance. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetSequencePointsFor](TestTools.Coverage.GetSequencePointsFor.md) | Returns the coverage sequence points for the method you specify. See CoveredSequencePoint for more information about the coverage data this method returns. |
| [GetStatsFor](TestTools.Coverage.GetStatsFor.md) | Returns the coverage summary for the specified method. See CoveredMethodStats for more information about the coverage statistics returned by this method. |
| [GetStatsForAllCoveredMethods](TestTools.Coverage.GetStatsForAllCoveredMethods.md) | Returns the coverage summary for all methods that have been called since either the Unity process was started or Coverage.ResetAll() has been called. |
| [ResetAll](TestTools.Coverage.ResetAll.md) | Resets all coverage data. |
| [ResetFor](TestTools.Coverage.ResetFor.md) | Resets the coverage data for the specified method. |
