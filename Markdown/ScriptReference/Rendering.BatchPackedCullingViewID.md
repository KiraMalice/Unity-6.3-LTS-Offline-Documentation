---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchPackedCullingViewID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchPackedCullingViewID.html"
source_sha256: 2da4c1589038e473ba3077cf319a42443fd4ff953ba3441d532349032ce721a6
---

# BatchPackedCullingViewID

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

The ID of the view from which Unity invoked the culling.

### Public Methods

| Method | Description |
| --- | --- |
| [Equals](Rendering.BatchPackedCullingViewID.Equals.md) | Returns true if the ID in the argument equals this view ID. |
| [GetHashCode](Rendering.BatchPackedCullingViewID.GetHashCode.md) | Returns the hash code for the ID. |
| [GetInstanceID](Rendering.BatchPackedCullingViewID.GetInstanceID.md) | Returns the instance ID of the GameObject from which Unity performs the culling (for example, Camera, Light, etc.). |
| [GetSliceIndex](Rendering.BatchPackedCullingViewID.GetSliceIndex.md) | Returns the slice index of the culled view. The slice index depends on the view type. For cameras, the slice index is always zero. For cascaded shadow maps, it is equal to the index of the cascade. |
