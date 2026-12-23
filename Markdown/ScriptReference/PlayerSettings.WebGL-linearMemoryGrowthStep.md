---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WebGL-linearMemoryGrowthStep.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WebGL-linearMemoryGrowthStep.html"
source_sha256: 7ed5cfce797cb56677bdf3ef38cb704d0bb7e21516121e489a9f7e47fad2879e
---

# [PlayerSettings.WebGL](PlayerSettings.WebGL.md).linearMemoryGrowthStep

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static int linearMemoryGrowthStep;
```

### Description

Heap memory growth step in MB.

Advanced tuning option to control the growth step for the heap memory in MB if linear memory growth is enabled (Recommended default: 16 MB). A growth step of 16 MB means the size of the heap is increased by 16 MB each time the heap needs to grow.
