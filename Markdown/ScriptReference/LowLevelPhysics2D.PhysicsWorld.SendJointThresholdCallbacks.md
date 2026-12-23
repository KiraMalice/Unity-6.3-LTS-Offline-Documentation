---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.SendJointThresholdCallbacks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.SendJointThresholdCallbacks.html"
source_sha256: a4cdd06c83c43a9230ab140c26da9ac1334e7a53999acf81e01a5ccbfec0fb6a
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).SendJointThresholdCallbacks

## Declaration

```csharp
public void SendJointThresholdCallbacks();
```

### Description

Send all current [PhysicsWorld.jointThresholdEvents](LowLevelPhysics2D.PhysicsWorld-jointThresholdEvents.md) where the [PhysicsJoint](LowLevelPhysics2D.PhysicsJoint.md) involved are valid (see [PhysicsJoint.isValid](LowLevelPhysics2D.PhysicsJoint-isValid.md)) and have a callback target assigned (see [PhysicsJoint.callbackTarget](LowLevelPhysics2D.PhysicsJoint-callbackTarget.md)).
These events will only be created if the joint exceeds its [PhysicsJoint.forceThreshold](LowLevelPhysics2D.PhysicsJoint-forceThreshold.md) or [PhysicsJoint.torqueThreshold](LowLevelPhysics2D.PhysicsJoint-torqueThreshold.md).
Only callback targets that implement [IJointThresholdCallback](LowLevelPhysics2D.PhysicsCallbacks.IJointThresholdCallback.md) will be called.
This will be called automatically if [PhysicsWorld.autoJointThresholdCallbacks](LowLevelPhysics2D.PhysicsWorld-autoJointThresholdCallbacks.md) is true.
This must be called on the main thread.
