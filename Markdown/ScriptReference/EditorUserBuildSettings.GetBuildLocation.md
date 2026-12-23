---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUserBuildSettings.GetBuildLocation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUserBuildSettings.GetBuildLocation.html"
source_sha256: 2256833ac1cc46971610e355814b6b3131e7070b5a14d3b7c809b23df0f2f42e
---

# [EditorUserBuildSettings](EditorUserBuildSettings.md).GetBuildLocation

## Declaration

```csharp
public static string GetBuildLocation(BuildTarget target);
```

### Description

Returns the location used for the last saved build.

The location is updated when you select **Build** in the [Build Profiles](../Manual/BuildSettings.md) window and choose a build location using the UI, or call `EditorUserBuildSettings.SetBuildLocation`.
