---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-computeSubGroupSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-computeSubGroupSize.html"
source_sha256: 7bb3bb9eee4b362eee9ef4ac16c228f890d61725cf39e706fa8029fa007c20d8
---

# [SystemInfo](SystemInfo.md).computeSubGroupSize

## Declaration

```csharp
public static int computeSubGroupSize;
```

### Description

Size of the compute thread group that supports efficient memory sharing on the GPU (Read Only).

The most efficient thread group size for a set of compute shader calls. This value takes synchronization and shared data into account.
This value is a subset of the total workgroup size. It is also known as a "warp" or a "wavefront".  
  
 Additional resources:[ComputeShader](ComputeShader.md) class, [supportsComputeShaders](SystemInfo-supportsComputeShaders.md).
