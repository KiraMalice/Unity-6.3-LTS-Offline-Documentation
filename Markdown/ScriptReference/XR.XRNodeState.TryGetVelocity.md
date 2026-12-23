---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRNodeState.TryGetVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRNodeState.TryGetVelocity.html"
source_sha256: de4227c81ae30b9dbc0dab68aee4011487f8fcb5abff5ee38f77b25df12ac3e4
---

# [XRNodeState](XR.XRNodeState.md).TryGetVelocity

## Declaration

```csharp
public bool TryGetVelocity(out Vector3 velocity);
```

### Returns

**bool**
True if the velocity was set in the output parameter. False if the velocity is not available due to limitations of the underlying platform or if the node is not presently tracked.

### Description

Attempt to retrieve a vector representing the current velocity of the tracked node.
