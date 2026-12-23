---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Jobs.TransformAccess.SetLocalPositionAndRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Jobs.TransformAccess.SetLocalPositionAndRotation.html"
source_sha256: dba81a9063e1b5970c412625746275619935e4172b0ccaa1d28ad2dba8c033ee
---

# [TransformAccess](Jobs.TransformAccess.md).SetLocalPositionAndRotation

## Declaration

```csharp
public void SetLocalPositionAndRotation(Vector3 localPosition,
Quaternion localRotation);
```

### Description

Sets the position and rotation of the transform in local space relative to its parent transform.

When setting both the position and rotation of a transform, calling this method is slightly more efficient than assigning to localPosition
and localRotation individually.  
  
If the transform has no parent, then calling this is equivalent to calling SetPositionAndRotation.
