---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HingeJoint2D-useConnectedAnchor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HingeJoint2D-useConnectedAnchor.html"
source_sha256: 3d456fa6e53db8dcf3e6bb04f0ccc2995213b6c1414915de03bb55ee3b5ed41c
---

# [HingeJoint2D](HingeJoint2D.md).useConnectedAnchor

## Declaration

```csharp
public bool useConnectedAnchor;
```

### Description

Controls whether the connected anchor is used or not.

By default, this property is enabled which results in the [Joint2D.connectedBody](Joint2D-connectedBody.md) and [AnchoredJoint2D.connectedAnchor](AnchoredJoint2D-connectedAnchor.md) properties being used to constrain the position of the [Rigidbody2D](Rigidbody2D.md) the [HingeJoint2D](HingeJoint2D.md) is attached to. This is known as a point-to-point constraint.  
  
When this property is disabled, the point-to-point constraint is disabled. This stops the [HingeJoint2D](HingeJoint2D.md) from being connected to its anchor point allowing the [Rigidbody2D](Rigidbody2D.md) it is added to, to move freely.  
  
Disabling this allows both the [motor](HingeJoint2D-useMotor.md) and [limits](HingeJoint2D-useLimits.md) to be used to constrain and modify angular motion while not constraining linear motion.
