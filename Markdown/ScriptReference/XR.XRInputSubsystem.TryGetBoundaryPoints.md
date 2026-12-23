---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRInputSubsystem.TryGetBoundaryPoints.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRInputSubsystem.TryGetBoundaryPoints.html"
source_sha256: ea2a2e189bbe8876c5891899c836980670177bca70eff3ece49dcddae1db3797
---

# [XRInputSubsystem](XR.XRInputSubsystem.md).TryGetBoundaryPoints

## Declaration

```csharp
public bool TryGetBoundaryPoints(List<Vector3> boundaryPoints);
```

### Parameters

| Parameter | Description |
| --- | --- |
| boundaryPoints | The list of boundary points. |

### Returns

**bool**
True if this [XRInputSubsystem](XR.XRInputSubsystem.md) supports boundary points and they are available. Returns false otherwise.

### Description

Gets the list of 3D position values that represents the SDK-set boundary.
