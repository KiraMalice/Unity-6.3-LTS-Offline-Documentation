---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Jobs.TransformAccess.GetLocalPositionAndRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Jobs.TransformAccess.GetLocalPositionAndRotation.html"
source_sha256: da14b5bac260eb7d74838513cc2287e932f6806048756b67c5c3ce6f70ca6aaa
---

# [TransformAccess](Jobs.TransformAccess.md).GetLocalPositionAndRotation

## Declaration

```csharp
public void GetLocalPositionAndRotation(out Vector3 localPosition,
out Quaternion localRotation);
```

### Description

Gets the position and rotation of the transform in local space relative to its parent transform.

When getting both the position and rotation of a transform, calling this method is slightly more efficient than querying localPosition and
localRotation individually.  
  
If the transform has no parent, then calling this is equivalent to calling GetPositionAndRotation.
