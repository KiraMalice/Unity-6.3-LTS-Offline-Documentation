---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WebGL-memoryGeometricGrowthCap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WebGL-memoryGeometricGrowthCap.html"
source_sha256: 75e32dd179c793200898ad8f78e715b8b346fafa7bd9824fdb13afa769599e16
---

# [PlayerSettings.WebGL](PlayerSettings.WebGL.md).memoryGeometricGrowthCap

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static int memoryGeometricGrowthCap;
```

### Description

Upper limit for heap growth step in MB.

Advanced tuning option to control the upper limit for a heap growth step in MB if geometric memory growth is enabled (Recommended default: 96 MB). A growth cap of 96MB means that the size of the heap is increased by at most 96 MB.
