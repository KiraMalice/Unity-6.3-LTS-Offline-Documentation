---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Joint-connectedAnchor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Joint-connectedAnchor.html"
source_sha256: 12e9d4e288737bc67e810b1a52df15317645d99ca9ec755fadc3cf548f435ff2
---

# [Joint](Joint.md).connectedAnchor

## Declaration

```csharp
public Vector3 connectedAnchor;
```

### Description

Position of the anchor relative to the connected Rigidbody.

If `Joint.autoConfigureConnectedAnchor` is not enabled, then this will be used to set the position of the anchor on the connected rigidbody. The position is given in local coordinates of the connected rigidbody, or in world coordinates if there is no connected rigidbody.
