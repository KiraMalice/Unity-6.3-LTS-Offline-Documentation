---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.Eyes.TryGetRightEyeRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.Eyes.TryGetRightEyeRotation.html"
source_sha256: c6af0d971fc63dd6247c17d9c5d55a1b10c1cc40af92356b9616fe1f07a88170
---

# [Eyes](XR.Eyes.md).TryGetRightEyeRotation

## Declaration

```csharp
public bool TryGetRightEyeRotation(out Quaternion rotation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rotationOut | A Quaternion struct to receive the right eye rotation. |

### Returns

**bool**
true if eyes can be queried for the right eye rotation; otherwise false.

### Description

Gets the Quaternion that describes the rotation of the right eye.
