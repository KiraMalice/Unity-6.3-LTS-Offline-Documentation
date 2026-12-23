---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle.html"
source_sha256: d7a091a2d4ff887d9f016a10622b27b1b0c026fc63068d79419b9bb00f64dba2
---

# TransformHandle

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp

```

### Description

Position, rotation and scale of an object.

Every object in a Scene has a TransformHandle.
It's used to store and manipulate the position, rotation and scale of the object.
Every TransformHandle can have a parent, which allows you to apply position, rotation and scale hierarchically. This is the hierarchy seen in the Hierarchy pane.

### Static Properties

| Property | Description |
| --- | --- |
| [None](TransformHandle.None.md) | An invalid transform handle. |

### Properties

| Property | Description |
| --- | --- |
| [childCount](TransformHandle-childCount.md) | The number of children the parent TransformHandle has. |
| [DirectChildren](TransformHandle.DirectChildren.md) | An enumerable representing the direct children of this transform handle. |
| [eulerAngles](TransformHandle-eulerAngles.md) | The rotation as Euler angles in degrees. |
| [forward](TransformHandle-forward.md) | Returns a normalized vector representing the blue axis of the transform in world space. |
| [hierarchyCapacity](TransformHandle-hierarchyCapacity.md) | The transform capacity of the transform's hierarchy data structure. |
| [hierarchyCount](TransformHandle-hierarchyCount.md) | The number of transforms in the transform's hierarchy data structure. |
| [localEulerAngles](TransformHandle-localEulerAngles.md) | The rotation as Euler angles in degrees relative to the parent transform's rotation. |
| [localPosition](TransformHandle-localPosition.md) | Position of the transform relative to the parent transform. |
| [localRotation](TransformHandle-localRotation.md) | The rotation of the transform relative to the transform rotation of the parent. |
| [localScale](TransformHandle-localScale.md) | The scale of the transform relative to the GameObjects parent. |
| [localToWorldMatrix](TransformHandle-localToWorldMatrix.md) | Matrix that transforms a point from local space into world space (Read Only). |
| [lossyScale](TransformHandle-lossyScale.md) | The global scale of the object (Read Only). |
| [parent](TransformHandle-parent.md) | The parent of the transform. |
| [position](TransformHandle-position.md) | The world space position of the Transform. |
| [right](TransformHandle-right.md) | The red axis of the transform in world space. |
| [root](TransformHandle-root.md) | Returns the topmost transform in the hierarchy. |
| [rotation](TransformHandle-rotation.md) | A Quaternion that stores the rotation of the Transform in world space. |
| [up](TransformHandle-up.md) | The green axis of the transform in world space. |
| [worldToLocalMatrix](TransformHandle-worldToLocalMatrix.md) | Matrix that transforms a point from world space into local space (Read Only). |

### Public Methods

| Method | Description |
| --- | --- |
| [DetachChildren](TransformHandle.DetachChildren.md) | Unparents all of the target object's children. |
| [GetChild](TransformHandle.GetChild.md) | Returns a transform child by index. |
| [GetDirectChildrenEnumerator](TransformHandle.GetDirectChildrenEnumerator.md) | Returns an enumerator that allows you to iterate over all direct children of this transform handle. |
| [GetLocalPositionAndRotation](TransformHandle.GetLocalPositionAndRotation.md) | Updates the value of the out parameters localPosition and localRotation with the transform's current position and rotation in local space (that is, relative to its parent's transformHandle). |
| [GetPositionAndRotation](TransformHandle.GetPositionAndRotation.md) | Updates the value of the out parameters position and rotation with the transform's current position and rotation in world space (that is, relative to the scene's origin coordinates). |
| [HasParent](TransformHandle.HasParent.md) | Does this transform have a parent? |
| [InverseTransformDirection](TransformHandle.InverseTransformDirection.md) | Transforms a direction from world space to local space. The opposite of TransformHandle.TransformDirection. |
| [InverseTransformDirections](TransformHandle.InverseTransformDirections.md) | Transforms multiple directions from world space to local space overwriting each original position with the transformed version. The opposite of TransformHandle.TransformDirections. |
| [InverseTransformPoint](TransformHandle.InverseTransformPoint.md) | Transforms position from world space to local space. |
| [InverseTransformPoints](TransformHandle.InverseTransformPoints.md) | Transforms multiple positions from world space to local space overwriting each original position with the transformed version. |
| [InverseTransformVector](TransformHandle.InverseTransformVector.md) | Transforms a vector from world space to local space. The opposite of TransformHandle.TransformVector. |
| [InverseTransformVectors](TransformHandle.InverseTransformVectors.md) | Transforms multiple vectors from world space to local space overwriting each original position with the transformed version. The opposite of TransformHandle.TransformVectors. |
| [IsChildOf](TransformHandle.IsChildOf.md) | Is this transform a child of parent? |
| [IsValid](TransformHandle.IsValid.md) | Checks if the transform handle is valid or not. |
| [LookAt](TransformHandle.LookAt.md) | Rotates the transform so the forward vector points at /target/'s current position. |
| [Rotate](TransformHandle.Rotate.md) | Use TransformHandle.Rotate to rotate GameObjects in a variety of ways. The rotation is often provided as an Euler angle and not a Quaternion. |
| [RotateAround](TransformHandle.RotateAround.md) | Rotates the transform about axis passing through point in world coordinates by angle degrees. |
| [SetLocalPositionAndRotation](TransformHandle.SetLocalPositionAndRotation.md) | Sets the position and rotation of the Transform component in local space (i.e. relative to its parent transform). |
| [SetParent](TransformHandle.SetParent.md) | Set the parent of the transform. |
| [SetPositionAndRotation](TransformHandle.SetPositionAndRotation.md) | Sets the world space position and rotation of the transform. |
| [TransformDirection](TransformHandle.TransformDirection.md) | Transforms direction from local space to world space. |
| [TransformDirections](TransformHandle.TransformDirections.md) | Transforms multiple directions from local space to world space overwriting each original direction with the transformed version. |
| [TransformPoint](TransformHandle.TransformPoint.md) | Transforms position from local space to world space. |
| [TransformPoints](TransformHandle.TransformPoints.md) | Transforms multiple points from local space to world space overwriting each original point with the transformed version. |
| [TransformVector](TransformHandle.TransformVector.md) | Transforms vector from local space to world space. |
| [TransformVectors](TransformHandle.TransformVectors.md) | Transforms multiple vectors from local space to world space overwriting each original vector with the transformed version. |
| [Translate](TransformHandle.Translate.md) | Moves the transform along its x, y, and z axes by the values of the translation parameter's x, y, and z components respectively. |

### Operators

| Operator | Description |
| --- | --- |
| [operator !=](TransformHandle-operator_ne.md) | Returns true if two TransformHandles are different. |
| [operator ==](TransformHandle-operator_eq.md) | Returns true if two TransformHandles are equal. |
