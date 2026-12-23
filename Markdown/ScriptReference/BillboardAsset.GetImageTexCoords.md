---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BillboardAsset.GetImageTexCoords.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BillboardAsset.GetImageTexCoords.html"
source_sha256: c01a32cb2c088d88dc14e98c78b9e955f85ca46218e2687330decff6158d1e32
---

# [BillboardAsset](BillboardAsset.md).GetImageTexCoords

[Switch to Manual](../Manual/class-BillboardAsset.md "Go to BillboardAsset Component in the Manual")

## Declaration

```csharp
public Vector4[] GetImageTexCoords();
```

## Declaration

```csharp
public void GetImageTexCoords(List<Vector4> imageTexCoords);
```

### Parameters

| Parameter | Description |
| --- | --- |
| imageTexCoords | The list that receives the array. |

### Description

Get the array of billboard image texture coordinate data.

Each element in the array represents a rectangular UV area of the texture. The second overload guarantees no memory allocation happening if the list capacity is big enough to hold the data.  
  
Additional resources: [BillboardAsset](BillboardAsset.md), [SetImageTexCoords](BillboardAsset.SetImageTexCoords.md).
