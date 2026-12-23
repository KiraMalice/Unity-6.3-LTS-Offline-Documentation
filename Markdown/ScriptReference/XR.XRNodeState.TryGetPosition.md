---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRNodeState.TryGetPosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRNodeState.TryGetPosition.html"
source_sha256: 1d73235d38daedb5010527facc65b618e5907b8b63faee8f2da17e89c53d6330
---

# [XRNodeState](XR.XRNodeState.md).TryGetPosition

## Declaration

```csharp
public bool TryGetPosition(out Vector3 position);
```

### Returns

**bool**
True if the position was set in the output parameter. False if the position is not available due to limitations of the underlying platform or if the node is not presently tracked.

### Description

Attempt to retrieve a vector representing the current position of the tracked node.
