---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Jobs.TransformAccess.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Jobs.TransformAccess.html"
source_sha256: 15f5e1e98679cb8500392adaa79a7dd6f997514d8b9ba666fdbe6e0daeff9601
---

# TransformAccess

struct in
UnityEngine.Jobs

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Represents the position, rotation and scale of an object.

### Properties

| Property | Description |
| --- | --- |
| [isValid](Jobs.TransformAccess-isValid.md) | Determines whether this instance refers to a valid Transform. |
| [localPosition](Jobs.TransformAccess-localPosition.md) | The position of the transform relative to the parent. |
| [localRotation](Jobs.TransformAccess-localRotation.md) | The rotation of the transform relative to the parent transform's rotation. |
| [localScale](Jobs.TransformAccess-localScale.md) | The scale of the transform relative to the parent. |
| [localToWorldMatrix](Jobs.TransformAccess-localToWorldMatrix.md) | Matrix that transforms a point from local space into world space (Read Only). |
| [position](Jobs.TransformAccess-position.md) | The position of the transform in world space. |
| [rotation](Jobs.TransformAccess-rotation.md) | The rotation of the transform in world space stored as a Quaternion. |
| [worldToLocalMatrix](Jobs.TransformAccess-worldToLocalMatrix.md) | Matrix that transforms a point from world space into local space (Read Only). |

### Public Methods

| Method | Description |
| --- | --- |
| [GetLocalPositionAndRotation](Jobs.TransformAccess.GetLocalPositionAndRotation.md) | Gets the position and rotation of the transform in local space relative to its parent transform. |
| [GetPositionAndRotation](Jobs.TransformAccess.GetPositionAndRotation.md) | Gets the position and rotation of the transform in world space. |
| [SetLocalPositionAndRotation](Jobs.TransformAccess.SetLocalPositionAndRotation.md) | Sets the position and rotation of the transform in local space relative to its parent transform. |
| [SetPositionAndRotation](Jobs.TransformAccess.SetPositionAndRotation.md) | Sets the world space position and rotation of the transform. |
