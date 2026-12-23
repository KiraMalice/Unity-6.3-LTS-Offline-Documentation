---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CullingGroup.SetDistanceReferencePoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CullingGroup.SetDistanceReferencePoint.html"
source_sha256: 0f8a6418eacc83e0bb2a1ce8955ff04f10c779499ad767c4ec4c69ea0abe25a7
---

# [CullingGroup](CullingGroup.md).SetDistanceReferencePoint

## Declaration

```csharp
public void SetDistanceReferencePoint(Vector3 point);
```

## Declaration

```csharp
public void SetDistanceReferencePoint(Transform transform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | A fixed point to measure the distance from. |
| transform | A transform to measure the distance from. The transform's position will be automatically tracked. |

### Description

Set the reference point from which distance bands are measured.

Additional resources: [CullingGroup.SetBoundingDistances](CullingGroup.SetBoundingDistances.md).
