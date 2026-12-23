---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Joint2D-enableCollision.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Joint2D-enableCollision.html"
source_sha256: 7358c0e29c2c79228f7d52a005f10a85b12493d6d7e6f0d87d8bdfc7ce6af242
---

# [Joint2D](Joint2D.md).enableCollision

## Declaration

```csharp
public bool enableCollision;
```

### Description

Should the two [Rigidbody2D](Rigidbody2D.md) connected with this joint collide with each other?

When this is disabled, the two [Rigidbody2D](Rigidbody2D.md) connected with this joint will never produce collision or trigger contacts with each other. When this is enabled, the [Rigidbody2D](Rigidbody2D.md) are allowed to produce collision or trigger contacts should they be configured to do so.  
  
NOTE: When this is disabled but no [Joint2D.connectedBody](Joint2D-connectedBody.md) is specified then no collision or trigger contacts are produced with any implicitly Static [Collider2D](Collider2D.md) i.e. [Collider2D](Collider2D.md) that are not attached to any [Rigidbody2D](Rigidbody2D.md).  
  
Additional resources: [Rigidbody2D](Rigidbody2D.md) class, [connectedBody](Joint2D-connectedBody.md).
