---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Jobs.TransformAccess.GetPositionAndRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Jobs.TransformAccess.GetPositionAndRotation.html"
source_sha256: 852738d46c390b30aca0488182654695af60b497b945f59abe6d235971ec802c
---

# [TransformAccess](Jobs.TransformAccess.md).GetPositionAndRotation

## Declaration

```csharp
public void GetPositionAndRotation(out Vector3 position,
out Quaternion rotation);
```

### Description

Gets the position and rotation of the transform in world space.

When getting both the position and rotation of a transform, calling this method is more efficient than querying to position and rotation
individually.
