---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchCullingContext-cullingLayerMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchCullingContext-cullingLayerMask.html"
source_sha256: 77ba7879f40207f05f14f332e79633bd0e3e85e86ea860383983c31cefaa0a8d
---

# [BatchCullingContext](Rendering.BatchCullingContext.md).cullingLayerMask

## Declaration

```csharp
public uint cullingLayerMask;
```

### Description

The `cullingLayerMask` value of the object from which the culling is invoked. The draw command is discarded by the internal culling if the expression `(1 << layer) & cullingLayerMask` is false. Using this field is optional, use it for performance or other optimization purposes.
