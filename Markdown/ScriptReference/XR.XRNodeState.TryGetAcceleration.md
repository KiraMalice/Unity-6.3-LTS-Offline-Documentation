---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRNodeState.TryGetAcceleration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRNodeState.TryGetAcceleration.html"
source_sha256: 579ad06e01871cf091821da923c448161436d618e9e1a2aab7f79c1866d8eff4
---

# [XRNodeState](XR.XRNodeState.md).TryGetAcceleration

## Declaration

```csharp
public bool TryGetAcceleration(out Vector3 acceleration);
```

### Returns

**bool**
True if the acceleration was set in the output parameter. False if the acceleration is not available due to limitations of the underlying platform or if the node is not presently tracked.

### Description

Attempt to retrieve a vector representing the current acceleration of the tracked node.
