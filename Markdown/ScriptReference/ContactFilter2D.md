---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactFilter2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactFilter2D.html"
source_sha256: 5c39031ef0c760ac4190036e97ff74d83b8c75ecea2d0d4186243e277942b0c4
---

# ContactFilter2D

struct in
UnityEngine

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A set of parameters for filtering contact results. Define the angle by referring to their position in world space, where 0 degrees is parallel to the positive x-axis, 90 degrees is parallel to the positive y-axis, 180 degrees is parallel to the negative x-axis, and 270 degrees is parallel to the negative y-axis.

Use a contact filter to precisely control which contact results get returned. This removes the need to filter the results later, is faster, and more convenient.  
  
If you are using a function that requires a [ContactFilter2D](ContactFilter2D.md), but you don't want to perform any filtering, then use [ContactFilter2D.noFilter](ContactFilter2D-noFilter.md).  
  
For more information on using [ContactFilter2D](ContactFilter2D.md) with casting, see: [Physics2D.CircleCast](Physics2D.CircleCast.md), [Physics2D.BoxCast](Physics2D.BoxCast.md), [Physics2D.CapsuleCast](Physics2D.CapsuleCast.md), [Physics2D.Linecast](Physics2D.Linecast.md), [Physics2D.Raycast](Physics2D.Raycast.md), [Collider2D.Raycast](Collider2D.Raycast.md), [Collider2D.Cast](Collider2D.Cast.md) and [Rigidbody2D.Cast](Rigidbody2D.Cast.md).  
  
For more information on using [ContactFilter2D](ContactFilter2D.md) with overlapping areas, see: [Physics2D.OverlapPoint](Physics2D.OverlapPoint.md), [Physics2D.OverlapCircle](Physics2D.OverlapCircle.md), [Physics2D.OverlapBox](Physics2D.OverlapBox.md), [Physics2D.OverlapArea](Physics2D.OverlapArea.md), [Physics2D.OverlapCapsule](Physics2D.OverlapCapsule.md), [Physics2D.OverlapCollider](Physics2D.OverlapCollider.md), Rigidbody2D.OverlapCollider and Collider2D.OverlapCollider.  
  
For more information on using [ContactFilter2D](ContactFilter2D.md) with contacts, see: [Physics2D.GetContacts](Physics2D.GetContacts.md), [Collider2D.GetContacts](Collider2D.GetContacts.md), [Rigidbody2D.GetContacts](Rigidbody2D.GetContacts.md), [Physics2D.IsTouching](Physics2D.IsTouching.md), [Rigidbody2D.IsTouching](Rigidbody2D.IsTouching.md) and [Collider2D.IsTouching](Collider2D.IsTouching.md).

### Static Properties

| Property | Description |
| --- | --- |
| [noFilter](ContactFilter2D-noFilter.md) | Returns a new contact filter with a state where it will not filter any contacts. |
| [NormalAngleUpperLimit](ContactFilter2D.NormalAngleUpperLimit.md) | A constant of the maximum normal angle used of 359.9999f. |

### Properties

| Property | Description |
| --- | --- |
| [isFiltering](ContactFilter2D-isFiltering.md) | Given the current state of the contact filter, determine whether it would filter anything. |
| [layerMask](ContactFilter2D-layerMask.md) | Sets the contact filter to filter the results that only include Collider2D on the layers defined by the layer mask. |
| [maxDepth](ContactFilter2D-maxDepth.md) | Sets the contact filter to filter the results to only include Collider2D with a Z coordinate (depth) less than this value. |
| [maxNormalAngle](ContactFilter2D-maxNormalAngle.md) | Sets the contact filter to filter the results to only include contacts with collision normal angles that are less than this angle. |
| [minDepth](ContactFilter2D-minDepth.md) | Sets the contact filter to filter the results to only include Collider2D with a Z coordinate (depth) greater than this value. |
| [minNormalAngle](ContactFilter2D-minNormalAngle.md) | Sets the contact filter to filter the results to only include contacts with collision normal angles that are greater than this angle. |
| [useDepth](ContactFilter2D-useDepth.md) | Sets the contact filter to filter the results by depth using minDepth and maxDepth. |
| [useLayerMask](ContactFilter2D-useLayerMask.md) | Sets the contact filter to filter results by layer mask. |
| [useNormalAngle](ContactFilter2D-useNormalAngle.md) | Sets the contact filter to filter the results by the collision's normal angle using minNormalAngle and maxNormalAngle. |
| [useOutsideDepth](ContactFilter2D-useOutsideDepth.md) | Sets the contact filter to filter within the minDepth and maxDepth range, or outside that range. |
| [useOutsideNormalAngle](ContactFilter2D-useOutsideNormalAngle.md) | Sets the contact filter to filter within the minNormalAngle and maxNormalAngle range, or outside that range. |
| [useTriggers](ContactFilter2D-useTriggers.md) | Sets to filter contact results based on trigger collider involvement. |

### Public Methods

| Method | Description |
| --- | --- |
| [ClearDepth](ContactFilter2D.ClearDepth.md) | Turns off depth filtering by setting useDepth to false. The associated values of minDepth and maxDepth are not changed. |
| [ClearLayerMask](ContactFilter2D.ClearLayerMask.md) | Turns off layer mask filtering by setting useLayerMask to false. The associated value of layerMask is not changed. |
| [ClearNormalAngle](ContactFilter2D.ClearNormalAngle.md) | Turns off normal angle filtering by setting useNormalAngle to false. The associated values of minNormalAngle and maxNormalAngle are not changed. |
| [IsFilteringDepth](ContactFilter2D.IsFilteringDepth.md) | Checks if the Transform for obj is within the depth range to be filtered. |
| [IsFilteringLayerMask](ContactFilter2D.IsFilteringLayerMask.md) | Checks if the GameObject.layer for obj is included in the layerMask to be filtered. |
| [IsFilteringNormalAngle](ContactFilter2D.IsFilteringNormalAngle.md) | Checks if the angle of normal is within the normal angle range to be filtered. |
| [IsFilteringTrigger](ContactFilter2D.IsFilteringTrigger.md) | Checks if the collider is a trigger and should be filtered by the useTriggers to be filtered. |
| [SetDepth](ContactFilter2D.SetDepth.md) | Sets the minDepth and maxDepth filter properties and turns on depth filtering by setting useDepth to true. |
| [SetLayerMask](ContactFilter2D.SetLayerMask.md) | Sets the layerMask filter property using the layerMask parameter provided and also enables layer mask filtering by setting useLayerMask to true. |
| [SetNormalAngle](ContactFilter2D.SetNormalAngle.md) | Sets the minNormalAngle and maxNormalAngle filter properties and turns on normal angle filtering by setting useNormalAngle to true. |
