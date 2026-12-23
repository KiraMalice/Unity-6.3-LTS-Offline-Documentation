---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRNodeState.TryGetRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRNodeState.TryGetRotation.html"
source_sha256: b6ea60a5b90bb0b0f9d7675a3f2eac38893fe8f25af6b47a41724f00682061cd
---

# [XRNodeState](XR.XRNodeState.md).TryGetRotation

## Declaration

```csharp
public bool TryGetRotation(out Quaternion rotation);
```

### Returns

**bool**
True if the rotation was set in the output parameter. False if the rotation is not available due to limitations of the underlying platform or if the node is not presently tracked.

### Description

Attempt to retrieve a quaternion representing the current rotation of the tracked node.
