---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RelativeJoint2D-target.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RelativeJoint2D-target.html"
source_sha256: 39c81c32f3a8a692cb00afc96e71a1596077dc7f3c0f710680a239f92027499d
---

# [RelativeJoint2D](RelativeJoint2D.md).target

## Declaration

```csharp
public Vector2 target;
```

### Description

The world-space position that is currently trying to be maintained.

The joint constantly attempts to move the [Rigidbody2D](Rigidbody2D.md) to the target. The target is defined by both the [linearOffset](RelativeJoint2D-linearOffset.md) and [angularOffset](RelativeJoint2D-angularOffset.md) to the ::Joint2D::connectedBody.  
  
Additional resources: [linearOffset](RelativeJoint2D-linearOffset.md), [angularOffset](RelativeJoint2D-angularOffset.md), ::Joint2D::connectedBody.
