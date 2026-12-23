---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.GetJointThresholdCallbackTargets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.GetJointThresholdCallbackTargets.html"
source_sha256: 0cbb355fc721027cca79f1f40fef5d4a1a40d19866f770d0a022901dac165372
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).GetJointThresholdCallbackTargets

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsCallbacks.JointThresholdCallbackTargets GetJointThresholdCallbackTargets(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**JointThresholdCallbackTargets**
The joint callback target results. This must be disposed of after use otherwise leaks will occur. The exception to this is if there are no targets returned.

### Description

Get all current [PhysicsWorld.jointThresholdEvents](LowLevelPhysics2D.PhysicsWorld-jointThresholdEvents.md) where either of the [PhysicsJoint](LowLevelPhysics2D.PhysicsJoint.md) involved are valid (see [PhysicsJoint.isValid](LowLevelPhysics2D.PhysicsJoint-isValid.md)) and have a callback target assigned (see [PhysicsJoint.callbackTarget](LowLevelPhysics2D.PhysicsJoint-callbackTarget.md)).
