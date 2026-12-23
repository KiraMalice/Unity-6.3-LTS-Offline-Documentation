---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.IPreSolveCallback.OnPreSolve2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.IPreSolveCallback.OnPreSolve2D.html"
source_sha256: 22276ca28b9aec8071c98f22820accb137658c96cdde95eafb30486ab3123f0d
---

# [PhysicsCallbacks.IPreSolveCallback](LowLevelPhysics2D.PhysicsCallbacks.IPreSolveCallback.md).OnPreSolve2D

## Declaration

```csharp
public bool OnPreSolve2D(LowLevelPhysics2D.PhysicsEvents.PreSolveEvent preSolveEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| preSolveEvent | The event that occurred. |

### Returns

**bool**
Return false if you want to disable the contact this simulation step. Returning true allows the contact.

### Description

Called when a contact between a pair of shapes is updated.
This allows a contact to be disabled before it goes to the solver.
A typical use-case would be to implement a one-way behaviour based upon the provided contact.
This is only called if the [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md) has [PhysicsWorld.preSolveCallbacks](LowLevelPhysics2D.PhysicsWorld-preSolveCallbacks.md) set to true.
An event is only produced if one of the [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) have [PhysicsShape.preSolveCallbacks](LowLevelPhysics2D.PhysicsShape-preSolveCallbacks.md) set to true.
This is only called for Awake Dynamic bodies.
This is not called for triggers.  
  
 Extreme care must be taken with this callback!!
This callback occurs during the simulation step and can be called from any thread, therefore it must be thread-safe.
During this time, the simulation state is undefined for the broadphase, events etc.
For this reason, any attempt to perform a write operation will result in a deadlock as the world itself is write locked.
Performing simple read operations on [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md), [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) or [PhysicsJoint](LowLevelPhysics2D.PhysicsJoint.md) is safe, such as reading velocity or getting the geometry of a shape, however more complex operations involving the world such as performing a query can result in corruption or crashes.
A recommendation is to use the provided contact details to make a decision in the callback.
An additional recommendation is reading UnityEngine.LowLevelPhysics2D.PhysicsUserData from any object which is a completely safe read operation therefore any required information should be encoded there if possible.
