---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildPipeline.BuildCanBeAppended.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildPipeline.BuildCanBeAppended.html"
source_sha256: d5635220608935fca8a1d442c428143a07f89682fc6ce9db71a59f6e368d1230
---

# [BuildPipeline](BuildPipeline.md).BuildCanBeAppended

## Declaration

```csharp
public static CanAppendBuild BuildCanBeAppended(BuildTarget target,
string location);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | The [BuildTarget](BuildTarget.md) to build. |
| location | The path where Unity builds the application. |

### Returns

**CanAppendBuild**
Returns a UnityEditor.CanAppendBuild enum that indicates whether Unity can append the build.

### Description

Checks if Unity can append the build.
