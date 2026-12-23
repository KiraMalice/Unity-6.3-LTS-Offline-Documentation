---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.Eyes.TryGetLeftEyeRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.Eyes.TryGetLeftEyeRotation.html"
source_sha256: 9f83e2e32822d2259446c4bac2626604223a45d604afdb76e6ecfe1172a3fdce
---

# [Eyes](XR.Eyes.md).TryGetLeftEyeRotation

## Declaration

```csharp
public bool TryGetLeftEyeRotation(out Quaternion rotation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rotationOut | A Quaternion struct to receive the left eye rotation. |

### Returns

**bool**
true if eyes can be queried for the left eye rotation; otherwise false.

### Description

Gets the Quaternion that describes the rotation of the left eye.
