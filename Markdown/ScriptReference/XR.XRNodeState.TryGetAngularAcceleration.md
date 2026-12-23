---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRNodeState.TryGetAngularAcceleration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRNodeState.TryGetAngularAcceleration.html"
source_sha256: 742cade2c4a9fde23b87d3ece69ba00d971ed44c72cea33f93fb2884b1a3a7d6
---

# [XRNodeState](XR.XRNodeState.md).TryGetAngularAcceleration

## Declaration

```csharp
public bool TryGetAngularAcceleration(out Vector3 angularAcceleration);
```

### Returns

**bool**
True if the angular acceleration was set in the output parameter. False if the angular acceleration is not available due to limitations of the underlying platform or if the node is not presently tracked.

### Description

Attempt to retrieve a Vector3 representing the current angular acceleration of the tracked node.
