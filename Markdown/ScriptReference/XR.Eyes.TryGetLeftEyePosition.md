---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.Eyes.TryGetLeftEyePosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.Eyes.TryGetLeftEyePosition.html"
source_sha256: 5b3ffd0764352b98469588f0852b3e612ed90b49e37485e771e8a27cec4d2c80
---

# [Eyes](XR.Eyes.md).TryGetLeftEyePosition

## Declaration

```csharp
public bool TryGetLeftEyePosition(out Vector3 position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| positionOut | A Vector3 struct to receive the left eye position. |

### Returns

**bool**
true if eyes can be queried for the left eye position; otherwise false.

### Description

Gets the Vector3 that describes the position of the left eye.
