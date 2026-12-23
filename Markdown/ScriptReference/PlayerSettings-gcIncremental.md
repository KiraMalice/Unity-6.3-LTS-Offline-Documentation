---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-gcIncremental.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-gcIncremental.html"
source_sha256: adf3a9f61be07989dcf2b5ad69998a441c24b5b8d46f7115b9e1acfb4b4df47a
---

# [PlayerSettings](PlayerSettings.md).gcIncremental

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool gcIncremental;
```

### Description

Allows you to enable or disable incremental mode for garbage collection.

Incremental mode is a feature which tries to reduce the interruption times caused by garbage collection. When enabled, the garbage collection task is split into smaller slices which are performed incrementally instead of all at once. Instead of fewer long interruptions you will get more shorter interruptions, which could benefit the consistency of your project's frame rate and make your content run smoother. To learn more about how to judge whether this will benefit your project, see [Memory in Unity](../Manual/performance-memory-overview.md).
