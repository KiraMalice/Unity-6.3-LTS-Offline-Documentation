---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WebGL-geometricMemoryGrowthStep.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WebGL-geometricMemoryGrowthStep.html"
source_sha256: 39dfddfd21a95a5b57bcc71bc292c3d89dcfd87f118930413008e2ebef902968
---

# [PlayerSettings.WebGL](PlayerSettings.WebGL.md).geometricMemoryGrowthStep

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static float geometricMemoryGrowthStep;
```

### Description

Heap memory growth factor.

Advanced tuning option to control the growth step for the heap memory if geometric memory growth is enabled (Recommended default: 0.2). A growth factor of 0.2 means that the size of the heap is increased by 0.2 \* currentHeapSize each time the heap needs to grow.
