---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.Bone.TryGetRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.Bone.TryGetRotation.html"
source_sha256: 2bb73ea5756058fab2c1726906593537f38d5f0de1fbee6fae590f5aab411091
---

# [Bone](XR.Bone.md).TryGetRotation

## Declaration

```csharp
public bool TryGetRotation(out Quaternion rotation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rotation | Quaternion to receive the rotation of the bone in Unity world space. |

### Returns

**bool**
true if the rotation was retrieved, false otherwise.

### Description

Gets the world rotation of the bone.
