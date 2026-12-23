---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AvatarMask.RemoveTransformPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AvatarMask.RemoveTransformPath.html"
source_sha256: c00020fea10b84a4660b2c90b674b7de702834032936cd2cc0c72e26fbeeb788
---

# [AvatarMask](AvatarMask.md).RemoveTransformPath

[Switch to Manual](../Manual/class-AvatarMask.md "Go to AvatarMask Component in the Manual")

## Declaration

```csharp
public void RemoveTransformPath(Transform transform,
bool recursive = true);
```

## Declaration

```csharp
public void RemoveTransformPath(Transform transform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The Transform that should be removed from the AvatarMask. |
| recursive | Whether to also remove all children of the specified transform. |

### Description

Removes a transform path from the AvatarMask.

If there is no transform path matching **transform** nothing will be removed.
