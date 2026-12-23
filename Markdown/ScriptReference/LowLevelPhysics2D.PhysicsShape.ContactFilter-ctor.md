---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.ContactFilter-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.ContactFilter-ctor.html"
source_sha256: 12a4bdf73a30b588f8c1ab4e62af2690c34ee638894c8999212a33f218cd41a6
---

# [PhysicsShape.ContactFilter](LowLevelPhysics2D.PhysicsShape.ContactFilter.md).ctor(PhysicsMask,PhysicsMask,Int32)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| categories | A [PhysicsMask](LowLevelPhysics2D.PhysicsMask.md) defining the categories this object is in. |
| contacts | A [PhysicsMask](LowLevelPhysics2D.PhysicsMask.md) defining the categories this object will produce contacts with. |
| groupIndex | The override group this filter belongs to with zero indicating no group. Groups allow a certain group of objects to never collide (negative) or always collide (positive). |

### Description

Create a contact filter.
