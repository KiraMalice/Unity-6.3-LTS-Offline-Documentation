---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.ContentBuildInterface.GetGlobalUsageFromActiveScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.ContentBuildInterface.GetGlobalUsageFromActiveScene.html"
source_sha256: 44dabdaa87a761bf2d5bbfbc4a5961ff335fe00d2ee7592f885d9a93504fc43c
---

**Method group is Obsolete**

# [ContentBuildInterface](Build.Content.ContentBuildInterface.md).GetGlobalUsageFromActiveScene

## Declaration

```csharp
Obsolete 


public static Build.Content.BuildUsageTagGlobal GetGlobalUsageFromActiveScene(BuildTarget target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | The target platform. |

### Returns

**BuildUsageTagGlobal**
An object containing the lighting and fog settings for the active scene on the specified platform.

### Description

Gets information about the lighting and render settings in the active scene.

For internal use only. See note on [ContentBuildInterface](Build.Content.ContentBuildInterface.md).
