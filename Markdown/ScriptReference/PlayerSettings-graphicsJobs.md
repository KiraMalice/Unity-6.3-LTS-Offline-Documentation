---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-graphicsJobs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-graphicsJobs.html"
source_sha256: b198105f147b8c55910ab9e4806171b1df619d889cd66bc95482e7d3bd0acfd5
---

# [PlayerSettings](PlayerSettings.md).graphicsJobs

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool graphicsJobs;
```

### Description

Enable graphics jobs (multi threaded rendering).

This enables rendering code to be split and run in parallel on multiple cores on multi core machines. This is stored as a platform specific property and acts upon the currently active build target.
