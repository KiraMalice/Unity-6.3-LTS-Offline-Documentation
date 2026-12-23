---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform.html"
source_sha256: c1e34dd09e6d5b84ca733d8d57e3cfef8a0235fef6b99223c4b45471c0689687
---

# Transform

class in
UnityEngine

/

Inherits from:[Component](Component.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

## Declaration

```csharp

```

### Description

Position, rotation and scale of an object.

Every object in a Scene has a Transform.
It's used to store and manipulate the position, rotation and scale of the object.
Every Transform can have a parent, which allows you to apply position, rotation and scale hierarchically. This is the hierarchy seen in the Hierarchy pane.
They also support enumerators so you can loop through children using:

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Moves all transform children 10 units upwards!
    void Start()
    {
        foreach (Transform child in transform)
        {
            child.position += Vector3.up * 10.0f;
        }
    }
}
```

Additional resources: [The component reference](../Manual/class-Transform.md), [Physics](Physics.md) class.

### Properties

| Property | Description |
| --- | --- |
| [childCount](Transform-childCount.md) | The number of children the parent Transform has. |
| [eulerAngles](Transform-eulerAngles.md) | The rotation as Euler angles in degrees. |
| [forward](Transform-forward.md) | Returns a normalized vector representing the blue axis of the transform in world space. |
| [hasChanged](Transform-hasChanged.md) | Has the transform changed since the last time the flag was set to 'false'? |
| [hierarchyCapacity](Transform-hierarchyCapacity.md) | The transform capacity of the transform's hierarchy data structure. |
| [hierarchyCount](Transform-hierarchyCount.md) | The number of transforms in the transform's hierarchy data structure. |
| [localEulerAngles](Transform-localEulerAngles.md) | The rotation as Euler angles in degrees relative to the parent transform's rotation. |
| [localPosition](Transform-localPosition.md) | Position of the transform relative to the parent transform. |
| [localRotation](Transform-localRotation.md) | The rotation of the transform relative to the transform rotation of the parent. |
| [localScale](Transform-localScale.md) | The scale of the transform relative to the GameObjects parent. |
| [localToWorldMatrix](Transform-localToWorldMatrix.md) | Matrix that transforms a point from local space into world space (Read Only). |
| [lossyScale](Transform-lossyScale.md) | The global scale of the object (Read Only). |
| [parent](Transform-parent.md) | The parent of the transform. |
| [position](Transform-position.md) | The world space position of the Transform. |
| [right](Transform-right.md) | The red axis of the transform in world space. |
| [root](Transform-root.md) | Returns the topmost transform in the hierarchy. |
| [rotation](Transform-rotation.md) | A Quaternion that stores the rotation of the Transform in world space. |
| [up](Transform-up.md) | The green axis of the transform in world space. |
| [worldToLocalMatrix](Transform-worldToLocalMatrix.md) | Matrix that transforms a point from world space into local space (Read Only). |

### Public Methods

| Method | Description |
| --- | --- |
| [DetachChildren](Transform.DetachChildren.md) | Unparents all of the target object's children. |
| [Find](Transform.Find.md) | Finds a child by name n and returns it. |
| [GetChild](Transform.GetChild.md) | Returns a transform child by index. |
| [GetLocalPositionAndRotation](Transform.GetLocalPositionAndRotation.md) | Updates the value of the out parameters localPosition and localRotation with the transform's current position and rotation in local space (that is, relative to its parent's transform). |
| [GetPositionAndRotation](Transform.GetPositionAndRotation.md) | Updates the value of the out parameters position and rotation with the transform's current position and rotation in world space (that is, relative to the scene's origin coordinates). |
| [GetSiblingIndex](Transform.GetSiblingIndex.md) | Gets the index of this Transform, relative to its siblings. |
| [InverseTransformDirection](Transform.InverseTransformDirection.md) | Transforms a direction from world space to local space. The opposite of Transform.TransformDirection. |
| [InverseTransformDirections](Transform.InverseTransformDirections.md) | Transforms multiple directions from world space to local space overwriting each original position with the transformed version. The opposite of Transform.TransformDirections. |
| [InverseTransformPoint](Transform.InverseTransformPoint.md) | Transforms position from world space to local space. |
| [InverseTransformPoints](Transform.InverseTransformPoints.md) | Transforms multiple positions from world space to local space overwriting each original position with the transformed version. |
| [InverseTransformVector](Transform.InverseTransformVector.md) | Transforms a vector from world space to local space. The opposite of Transform.TransformVector. |
| [InverseTransformVectors](Transform.InverseTransformVectors.md) | Transforms multiple vectors from world space to local space overwriting each original position with the transformed version. The opposite of Transform.TransformVectors. |
| [IsChildOf](Transform.IsChildOf.md) | Is this transform a child of parent? |
| [LookAt](Transform.LookAt.md) | Rotates the transform so the forward vector points at /target/'s current position. |
| [Rotate](Transform.Rotate.md) | Use Transform.Rotate to rotate GameObjects in a variety of ways. The rotation is often provided as an Euler angle and not a Quaternion. |
| [RotateAround](Transform.RotateAround.md) | Rotates the transform about axis passing through point in world coordinates by angle degrees. |
| [SetAsFirstSibling](Transform.SetAsFirstSibling.md) | Move the transform to the start of the local transform list. |
| [SetAsLastSibling](Transform.SetAsLastSibling.md) | Move the transform to the end of the local transform list. |
| [SetLocalPositionAndRotation](Transform.SetLocalPositionAndRotation.md) | Sets the position and rotation of the Transform component in local space (i.e. relative to its parent transform). |
| [SetParent](Transform.SetParent.md) | Set the parent of the transform. |
| [SetPositionAndRotation](Transform.SetPositionAndRotation.md) | Sets the world space position and rotation of the Transform component. |
| [SetSiblingIndex](Transform.SetSiblingIndex.md) | Sets the sibling index. |
| [TransformDirection](Transform.TransformDirection.md) | Transforms direction from local space to world space. |
| [TransformDirections](Transform.TransformDirections.md) | Transforms multiple directions from local space to world space overwriting each original direction with the transformed version. |
| [TransformPoint](Transform.TransformPoint.md) | Transforms position from local space to world space. |
| [TransformPoints](Transform.TransformPoints.md) | Transforms multiple points from local space to world space overwriting each original point with the transformed version. |
| [TransformVector](Transform.TransformVector.md) | Transforms vector from local space to world space. |
| [TransformVectors](Transform.TransformVectors.md) | Transforms multiple vectors from local space to world space overwriting each original vector with the transformed version. |
| [Translate](Transform.Translate.md) | Moves the transform along its x, y, and z axes by the values of the translation parameter's x, y, and z components respectively. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [gameObject](Component-gameObject.md) | The game object this component is attached to. A component is always attached to a game object. |
| [tag](Component-tag.md) | The tag of this game object. |
| [transform](Component-transform.md) | The Transform attached to this GameObject. |
| [transformHandle](Component-transformHandle.md) | The TransformHandle of this GameObject. |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [BroadcastMessage](Component.BroadcastMessage.md) | Calls the method named methodName on every MonoBehaviour in this game object or any of its children. |
| [CompareTag](Component.CompareTag.md) | Checks the GameObject's tag against the defined tag. |
| [GetComponent](Component.GetComponent.md) | Gets a reference to a component of type T on the same GameObject as the component specified. |
| [GetComponentInChildren](Component.GetComponentInChildren.md) | Gets a reference to a component of type T on the same GameObject as the component specified, or any child of the GameObject. |
| [GetComponentIndex](Component.GetComponentIndex.md) | Gets the index of the component on its parent GameObject. |
| [GetComponentInParent](Component.GetComponentInParent.md) | Gets a reference to a component of type T on the same GameObject as the component specified, or any parent of the GameObject. |
| [GetComponents](Component.GetComponents.md) | Gets references to all components of type T on the same GameObject as the component specified. |
| [GetComponentsInChildren](Component.GetComponentsInChildren.md) | Gets references to all components of type T on the same GameObject as the component specified, and any child of the GameObject. |
| [GetComponentsInParent](Component.GetComponentsInParent.md) | Gets references to all components of type T on the same GameObject as the component specified, and any parent of the GameObject. |
| [SendMessage](Component.SendMessage.md) | Calls the method named methodName on every MonoBehaviour in this game object. |
| [SendMessageUpwards](Component.SendMessageUpwards.md) | Calls the method named methodName on every MonoBehaviour in this game object and on every ancestor of the behaviour. |
| [TryGetComponent](Component.TryGetComponent.md) | Gets the component of the specified type, if it exists. |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Static Methods

| Method | Description |
| --- | --- |
| [Destroy](Object.Destroy.md) | Removes a GameObject, component, or asset. |
| [DestroyImmediate](Object.DestroyImmediate.md) | Destroys the specified object immediately. Use with caution and in Edit mode only. |
| [DontDestroyOnLoad](Object.DontDestroyOnLoad.md) | Do not destroy the target Object when loading a new Scene. |
| [FindAnyObjectByType](Object.FindAnyObjectByType.md) | Retrieves any active loaded object of Type T. |
| [FindFirstObjectByType](Object.FindFirstObjectByType.md) | Retrieves the first active loaded object of Type type. |
| [FindObjectsByType](Object.FindObjectsByType.md) | Retrieves a list of all loaded objects of Type type and sorts the results according to sortMode. |
| [Instantiate](Object.Instantiate.md) | Clones the object original and returns the clone. |
| [InstantiateAsync](Object.InstantiateAsync.md) | Captures a snapshot of the original object that's related to another GameObject and obtains an AsyncInstantiateOperation instance of the resulting objects. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |
