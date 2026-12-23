---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRNodeState.TryGetAngularVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRNodeState.TryGetAngularVelocity.html"
source_sha256: d4b7a17f2e096d9fd46f9ab40ebf2e538c72bcce2f05e7bdf1cdf3a136bff2cc
---

# [XRNodeState](XR.XRNodeState.md).TryGetAngularVelocity

## Declaration

```csharp
public bool TryGetAngularVelocity(out Vector3 angularVelocity);
```

### Returns

**bool**
True if the angular velocity was set in the output parameter. False if the angular velocity is not available due to limitations of the underlying platform or if the node is not presently tracked.

### Description

Attempt to retrieve a Vector3 representing the current angular velocity of the tracked node.
