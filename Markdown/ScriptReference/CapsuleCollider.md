---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CapsuleCollider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CapsuleCollider.html"
source_sha256: 9dc836cb8db0a2395aaee2f8314cacc45fdd55575a81339742129eda0fbc3f56
---

# CapsuleCollider

class in
UnityEngine

/

Inherits from:[Collider](Collider.md)

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

[Switch to Manual](../Manual/class-CapsuleCollider.md "Go to CapsuleCollider Component in the Manual")

## Declaration

```csharp

```

### Description

A capsule-shaped primitive collider.

Capsules are cylinders with a half-sphere at each end.  
  
Additional resources: [BoxCollider](BoxCollider.md), [SphereCollider](SphereCollider.md), [PhysicsMaterial](PhysicsMaterial.md), [Rigidbody](Rigidbody.md).

### Properties

| Property | Description |
| --- | --- |
| [center](CapsuleCollider-center.md) | The center of the capsule, measured in the object's local space. |
| [direction](CapsuleCollider-direction.md) | The direction of the capsule. |
| [height](CapsuleCollider-height.md) | The height of the capsule measured in the object's local space. |
| [radius](CapsuleCollider-radius.md) | The radius of the sphere, measured in the object's local space. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [attachedArticulationBody](Collider-attachedArticulationBody.md) | The articulation body the collider is attached to. |
| [attachedRigidbody](Collider-attachedRigidbody.md) | The rigidbody the collider is attached to. |
| [bounds](Collider-bounds.md) | The world space bounding volume of the collider (Read Only). |
| [contactOffset](Collider-contactOffset.md) | Contact offset value of this collider. |
| [enabled](Collider-enabled.md) | Enabled Colliders will collide with other Colliders, disabled Colliders won't. |
| [excludeLayers](Collider-excludeLayers.md) | The additional layers that this Collider should exclude when deciding if the Collider can contact another Collider. |
| [GeometryHolder](Collider.GeometryHolder.md) | The structure holding the geometric shape of the collider and its type. (Read Only) |
| [hasModifiableContacts](Collider-hasModifiableContacts.md) | Specify whether this Collider's contacts are modifiable or not. |
| [includeLayers](Collider-includeLayers.md) | The additional layers that this Collider should include when deciding if the Collider can contact another Collider. |
| [isTrigger](Collider-isTrigger.md) | Specify if this collider is configured as a trigger. |
| [layerOverridePriority](Collider-layerOverridePriority.md) | A decision priority assigned to this Collider used when there is a conflicting decision on whether a Collider can contact another Collider. |
| [material](Collider-material.md) | The material used by the collider. |
| [providesContacts](Collider-providesContacts.md) | Whether or not this Collider generates contacts for Physics.ContactEvent. |
| [sharedMaterial](Collider-sharedMaterial.md) | The shared physics material of this collider. |
| [gameObject](Component-gameObject.md) | The game object this component is attached to. A component is always attached to a game object. |
| [tag](Component-tag.md) | The tag of this game object. |
| [transform](Component-transform.md) | The Transform attached to this GameObject. |
| [transformHandle](Component-transformHandle.md) | The TransformHandle of this GameObject. |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [ClosestPoint](Collider.ClosestPoint.md) | The closest point on the collider given a specified location. |
| [ClosestPointOnBounds](Collider.ClosestPointOnBounds.md) | The closest point to the bounding box of the attached collider. |
| [GetGeometry](Collider.GetGeometry.md) | Returns the geometric shape of the collider of the requested type. |
| [Raycast](Collider.Raycast.md) | Casts a Ray that ignores all Colliders except this one. |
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

### Messages

| Message | Description |
| --- | --- |
| [OnCollisionEnter](Collider.OnCollisionEnter.md) | OnCollisionEnter is called when this collider/rigidbody has begun touching another rigidbody/collider. |
| [OnCollisionExit](Collider.OnCollisionExit.md) | OnCollisionExit is called when this collider/rigidbody has stopped touching another rigidbody/collider. |
| [OnCollisionStay](Collider.OnCollisionStay.md) | OnCollisionStay is called once per frame for every Collider or Rigidbody that touches another Collider or Rigidbody. |
| [OnTriggerEnter](Collider.OnTriggerEnter.md) | Called when a Collider with the Collider.isTrigger property overlaps another Collider. |
| [OnTriggerExit](Collider.OnTriggerExit.md) | OnTriggerExit is called when the Collider other has stopped touching the trigger. |
| [OnTriggerStay](Collider.OnTriggerStay.md) | OnTriggerStay is called almost all the frames for every Collider other that is touching the trigger. The function is on the physics timer so it won't necessarily run every frame. |
