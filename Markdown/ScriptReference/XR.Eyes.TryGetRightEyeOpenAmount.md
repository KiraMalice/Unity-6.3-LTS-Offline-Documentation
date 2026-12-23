---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.Eyes.TryGetRightEyeOpenAmount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.Eyes.TryGetRightEyeOpenAmount.html"
source_sha256: dc2005e957d7bc4aa9f3ca6f282c6128d3ecf344ee7753fd6b6f8c2194d5d74f
---

# [Eyes](XR.Eyes.md).TryGetRightEyeOpenAmount

## Declaration

```csharp
public bool TryGetRightEyeOpenAmount(out float openAmount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| OpenAmount | A float value, with a range of 0.0 to 1.0, that indicates how open the right eye is. A value of 0.0 indicates that the eye is fully closed, while a value of 1.0 indicates that the eye is fully open. |

### Returns

**bool**
true if eyes can be queried for the amount that the right eye is open; otherwise false.

### Description

Gets a value that represents the how far the right eye is open.
