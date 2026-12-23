---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CullingGroup.SetBoundingSphereCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CullingGroup.SetBoundingSphereCount.html"
source_sha256: b1f602008c607e53d731e2c601bef1d37b132395bb5a4f4688046e7b1a8e76c6
---

# [CullingGroup](CullingGroup.md).SetBoundingSphereCount

## Declaration

```csharp
public void SetBoundingSphereCount(int count);
```

### Parameters

| Parameter | Description |
| --- | --- |
| count | The number of bounding spheres being used. |

### Description

Sets the number of bounding spheres in the bounding spheres array that are actually being used.

For performance reasons, you should not repeatedly re-allocate your bounding spheres array as new spheres are added and removed; instead you should create one array at the maximum size you will need, and then track the number of spheres that are actually being used within it. This way you avoid expensive allocation and copy operations.
