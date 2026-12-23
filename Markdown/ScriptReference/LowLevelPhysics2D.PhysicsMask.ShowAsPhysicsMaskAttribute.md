---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsMask.ShowAsPhysicsMaskAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsMask.ShowAsPhysicsMaskAttribute.html"
source_sha256: f42348a7537d23a30e9762e5923c71fbf886a32df69b57348c5db492149c6c80
---

# ShowAsPhysicsMaskAttribute

class in
UnityEngine.LowLevelPhysics2D

/

Inherits from:[PropertyAttribute](PropertyAttribute.md)

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

When applied to a field/property of type [PhysicsMask](LowLevelPhysics2D.PhysicsMask.md), the field/property drawer will not be display it as [PhysicsLayers](LowLevelPhysics2D.PhysicsLayers.md).
Instead, the field/property will be displayed as bit numbers only i.e. a raw 64-bit mask allowing each bit to be (de)selected.
This is only used when full layer editing is active (see [PhysicsLowLevelSettings2D.useFullLayers](LowLevelPhysics2D.PhysicsLowLevelSettings2D-useFullLayers.md)).

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [applyToCollection](PropertyAttribute-applyToCollection.md) | Makes attribute affect collections instead of their items. |
| [order](PropertyAttribute-order.md) | Optional field to specify the order that multiple DecorationDrawers should be drawn in. |
