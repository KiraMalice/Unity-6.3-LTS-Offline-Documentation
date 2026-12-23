---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.IContactFilterCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.IContactFilterCallback.html"
source_sha256: 35cde229f02d1f5f6ca87ff2e3889721140120722c5f734d68918ef3ffbdca4a
---

# IContactFilterCallback

interface in
UnityEngine.LowLevelPhysics2D

## Declaration

```csharp

```

### Description

An interface that when implemented by a UnityEngine.Object, can be called as a target when a [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) has [PhysicsShape.contactFilterCallbacks](LowLevelPhysics2D.PhysicsShape-contactFilterCallbacks.md) set to true.
The [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md) the [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) is in also has to have its [PhysicsWorld.contactFilterCallbacks](LowLevelPhysics2D.PhysicsWorld-contactFilterCallbacks.md) set to true.

### Public Methods

| Method | Description |
| --- | --- |
| [OnContactFilter2D](LowLevelPhysics2D.PhysicsCallbacks.IContactFilterCallback.OnContactFilter2D.md) | Called when a pair of shapes are determined to be in contact. This is called to decide if a contact will be created for these shapes, allowing contact creation to be bypassed so a contact will not go to the solver. This is only called if the PhysicsWorld has PhysicsWorld.contactFilterCallbacks set to true. An event is only produced if one of the PhysicsShape have PhysicsShape.contactFilterCallbacks set to true. This is called for both triggers and non-triggers but only with Dynamic bodies. Extreme care must be taken with this callback!! This callback occurs during the simulation step and can be called from any thread, therefore it must be thread-safe. During this time, the simulation state is undefined for the broadphase, events etc. For this reason, any attempt to perform a write operation will result in a deadlock as the world itself is write locked. Performing simple read operations on PhysicsBody, PhysicsShape or PhysicsJoint is safe, such as reading velocity or getting the geometry of a shape however, more complex operations involving the world such as performing a query can result in corruption or crashes. A recommendation is reading UnityEngine.LowLevelPhysics2D.PhysicsUserData from any object which is a completely safe read operation therefore any required information should be encoded there if possible. |
