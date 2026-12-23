---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.Eyes.TryGetFixationPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.Eyes.TryGetFixationPoint.html"
source_sha256: a6b4564021e9c588b6133b136c192ae413dce93382752e7fa0783633140df513
---

# [Eyes](XR.Eyes.md).TryGetFixationPoint

## Declaration

```csharp
public bool TryGetFixationPoint(out Vector3 fixationPoint);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fixationPoint | A Vector3 struct that is filled in with the fixation position. |

### Returns

**bool**
true if eyes can be queried for the fixation point; otherwise false.

### Description

Gets the point represents the convergence of the line of sight for both eyes.
