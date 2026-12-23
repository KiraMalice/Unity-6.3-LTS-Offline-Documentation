---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BillboardAsset.GetVertices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BillboardAsset.GetVertices.html"
source_sha256: 0398613cf184b159a118e29239f620642ffe13461f17ce15b66035ae410fe16f
---

# [BillboardAsset](BillboardAsset.md).GetVertices

[Switch to Manual](../Manual/class-BillboardAsset.md "Go to BillboardAsset Component in the Manual")

## Declaration

```csharp
public Vector2[] GetVertices();
```

## Declaration

```csharp
public void GetVertices(List<Vector2> vertices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertices | The list that receives the array. |

### Description

Get the vertices of the billboard mesh.

Each vertex is a [Vector2](Vector2.md) in UV space. The second overload guarantees no memory allocation happening if the list capacity is big enough to hold the data.  
  
Additional resources: [BillboardAsset](BillboardAsset.md), [SetVertices](BillboardAsset.SetVertices.md).
