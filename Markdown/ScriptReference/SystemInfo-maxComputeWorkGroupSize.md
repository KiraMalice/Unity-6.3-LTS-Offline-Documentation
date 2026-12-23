---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-maxComputeWorkGroupSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-maxComputeWorkGroupSize.html"
source_sha256: 30c186ca7d5fc0a9addbdf221f21dda5de64ca45be95a01e603724101fa17813
---

# [SystemInfo](SystemInfo.md).maxComputeWorkGroupSize

## Declaration

```csharp
public static int maxComputeWorkGroupSize;
```

### Description

The largest total number of invocations in a single local work group that can be dispatched to a compute shader (Read Only).

The product of SystemInfo.maxComputeWorkgroupSizeX, SystemInfo.maxComputeWorkgroupSizeY and SystemInfo.maxComputeWorkgroupSizeZ cannot exceed this number on the current device.
Note that this is the theoretical maximum. The actual limit depends on the shader complexity, so it can be lower.  
  
 Additional resources:[SystemInfo.maxComputeWorkGroupSizeX](SystemInfo-maxComputeWorkGroupSizeX.md) [SystemInfo.maxComputeWorkGroupSizeY](SystemInfo-maxComputeWorkGroupSizeY.md) [SystemInfo.maxComputeWorkGroupSizeZ](SystemInfo-maxComputeWorkGroupSizeZ.md)
