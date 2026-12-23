---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.Eyes.TryGetLeftEyeOpenAmount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.Eyes.TryGetLeftEyeOpenAmount.html"
source_sha256: fac58815c9cd8c29c13312e3c3fd7652389531f078f13a3a2b093b8c1e310420
---

# [Eyes](XR.Eyes.md).TryGetLeftEyeOpenAmount

## Declaration

```csharp
public bool TryGetLeftEyeOpenAmount(out float openAmount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| OpenAmount | A float value, with a range of 0.0 to 1.0, that indicates how open the left eye is. A value of 0.0 indicates that the eye is fully closed, while a value of 1.0 indicates that the eye is fully open. |

### Returns

**bool**
true if eyes can be queried for the amount that the left eye is open; otherwise false.

### Description

Gets a value that represents the how far the left eye is open.
