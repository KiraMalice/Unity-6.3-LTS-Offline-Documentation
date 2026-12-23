---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchPackedCullingViewID.GetSliceIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchPackedCullingViewID.GetSliceIndex.html"
source_sha256: 3ba7cdb841bd1675c814911ec7db41ce8e73abf370f4a5e3f34b5c20e2c7ec59
---

# [BatchPackedCullingViewID](Rendering.BatchPackedCullingViewID.md).GetSliceIndex

## Declaration

```csharp
public int GetSliceIndex();
```

### Description

Returns the slice index of the culled view. The slice index depends on the view type. For cameras, the slice index is always zero. For cascaded shadow maps, it is equal to the index of the cascade.
