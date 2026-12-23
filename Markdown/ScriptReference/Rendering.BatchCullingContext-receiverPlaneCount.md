---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchCullingContext-receiverPlaneCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchCullingContext-receiverPlaneCount.html"
source_sha256: 6e799fbeb591010d7c6339123e502bfd45161a46672d222930fb0375b9cca4d6
---

# [BatchCullingContext](Rendering.BatchCullingContext.md).receiverPlaneCount

## Declaration

```csharp
public int receiverPlaneCount;
```

### Description

The number of receiver planes.

The number of receiver planes in the [BatchCullingContext.cullingPlanes](Rendering.BatchCullingContext-cullingPlanes.md) array. Receiver planes are only present when culling Lights, otherwise the number is zero. You can use receiver planes to reject shadow casters that are not visible in the receiver view.
