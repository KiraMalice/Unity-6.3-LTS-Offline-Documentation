---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsHingeJoint-callbackTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsHingeJoint-callbackTarget.html"
source_sha256: b2fe1061b336ff4988d4f6e9cfc7d2bc8fb9b1bc88ea2169b8275c4c64287f6b
---

# [PhysicsHingeJoint](LowLevelPhysics2D.PhysicsHingeJoint.md).callbackTarget

## Declaration

```csharp
public object callbackTarget;
```

### Description

Get/Set the System.Object that event callbacks for this joint will be sent to.
Care should be taken with any System.Object assigned as a callback target that isn't a UnityEngine.Object as this assignment will not in itself keep the object alive and can be garbage collected.
To avoid this, you should have at least a single reference to the object in your code.
This includes the following events:
- A [JointThresholdEvent](LowLevelPhysics2D.PhysicsEvents.JointThresholdEvent.md) with call [IJointThresholdCallback](LowLevelPhysics2D.PhysicsCallbacks.IJointThresholdCallback.md).
