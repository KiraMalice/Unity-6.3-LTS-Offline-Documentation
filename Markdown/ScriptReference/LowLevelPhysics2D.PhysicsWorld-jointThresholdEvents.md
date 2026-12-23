---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-jointThresholdEvents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-jointThresholdEvents.html"
source_sha256: c35bfb637956d27cf95cf0808a92215c8eb845968c37b5a3da49c4aa68685332
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).jointThresholdEvents

## Declaration

```csharp
public ReadOnlySpan<JointThresholdEvent> jointThresholdEvents;
```

### Description

Get the joint events from the last simulation.
An event is produced by a Joint which exceeds either its [PhysicsJoint.forceThreshold](LowLevelPhysics2D.PhysicsJoint-forceThreshold.md) or [PhysicsJoint.torqueThreshold](LowLevelPhysics2D.PhysicsJoint-torqueThreshold.md).
The [PhysicsJoint](LowLevelPhysics2D.PhysicsJoint.md) objects returned should be checked to see if they are valid before accessing as they may have been deleted since this event was produced (see [PhysicsJoint.isValid](LowLevelPhysics2D.PhysicsJoint-isValid.md)).
Any change to the world state can invalidate this data so referring to this data afterwards may cause an unavoidable crash!
It is recommended that you immediately extract what information you need and not directly reference the returned data.
See [JointThresholdEvent](LowLevelPhysics2D.PhysicsEvents.JointThresholdEvent.md).
