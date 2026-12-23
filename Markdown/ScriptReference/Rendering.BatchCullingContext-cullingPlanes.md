---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchCullingContext-cullingPlanes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchCullingContext-cullingPlanes.html"
source_sha256: 16fefa7e9de8315834b1afec9940de87edd7c50f6adf47ca0b7680f6f20b41d3
---

# [BatchCullingContext](Rendering.BatchCullingContext.md).cullingPlanes

## Declaration

```csharp
public NativeArray<Plane> cullingPlanes;
```

### Description

Planes to cull against.

This array contains the culling planes of all the [BatchCullingContext.cullingSplits](Rendering.BatchCullingContext-cullingSplits.md). Each [CullingSplit](Rendering.CullingSplit.md) contains a starting offset index and the number of the planes in the split.
