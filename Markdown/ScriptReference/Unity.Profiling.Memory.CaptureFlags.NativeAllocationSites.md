---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.Memory.CaptureFlags.NativeAllocationSites.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.Memory.CaptureFlags.NativeAllocationSites.html"
source_sha256: 9b1f413e717b8b1c2fb6e618f1c653536f27b7a2f8ef6083eed790443d73bbae
---

# [CaptureFlags](Unity.Profiling.Memory.CaptureFlags.md).NativeAllocationSites

## Declaration

```csharp

```

### Description

Specifies the location that each native allocation was allocated at.

This data is needed to connect native allocations to their Memory Labels and to the native call stacks of their allocation call.
Native call stacks can only be collected from a build that supports the collection of native call stack information, which currently requires source code access.  
  
 Corresponds to the NativeAllocationSite field in a Memory Snapshot.
