---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.Eyes.TryGetRightEyePosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.Eyes.TryGetRightEyePosition.html"
source_sha256: 49a4d66583c36d691da1874f6dc6f7296f5a9c180e10d4a4fdd5ffbac25b562a
---

# [Eyes](XR.Eyes.md).TryGetRightEyePosition

## Declaration

```csharp
public bool TryGetRightEyePosition(out Vector3 position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| positionOut | A Vector3 struct to receive the right eye position. |

### Returns

**bool**
true if eyes can be queried for the right eye position; otherwise false.

### Description

Gets the Vector3 that describes the position of the right eye.
