---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D.html"
source_sha256: 752449834ff81c2d839f16723bb6838c30fd93e3f9c302303dbcad6e8e6781e7
---

# Collider2D

class in
UnityEngine

/

Inherits from:[Behaviour](Behaviour.md)

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

The parent class for collider types used with 2D gameplay. Provides methods to defines the shape and physical behavior for 2D object interactions, used to detect collisions, and trigger events in 2D game environments.

The Collider2D class serves as a parent class for various two-dimensional collider components that define the physical boundaries of objects. These colliders enable interaction with other objects in a 2D physics simulation. They play a key role in detecting collisions and managing interactions, and setting up triggers for events when objects overlap or make contact with each other.  
  
Collision detection is crucial for creating realistic and interactive game environments. The use of Collider2D-based components addresses the challenge of determining interactions, collisions, and specific behaviors, supporting the implementation of game mechanics like movement and collision responses.  
  
In a typical game development workflow, these components are necessary for objects such as characters, obstacles, and collectibles that require physical interaction or collision detection. Developers add specific Collider2D-derived components to GameObjects to establish interaction boundaries and configure their properties to align with desired dynamics. Scripts can then handle collision events and responses, then integrate seamlessly into the gameplay and physics system.  
  
To use these collider components, add them to GameObjects and configure them to match physical boundaries. While they are not necessary for static or trigger objects, you can add a [Rigidbody2D](Rigidbody2D.md) component to enable dynamic interactions and movement. The recommended best practice is to properly configure size, position, and type because it is crucial to avoid inaccurate collision detection or unintended behavior. Be careful to avoid issues like incorrect layering or improperly set triggers that can lead to detection failures.  
  
These collider components work with Unity's [Physics2D](Physics2D.md) system. They can be used with layers to optimize collision management and interactions. They also facilitate efficient overlap and raycast operations, such as [Physics2D.OverlapCircle](Physics2D.OverlapCircle.md) and [Physics2D.Raycast](Physics2D.Raycast.md), for precise object detection. Unity debugging tools can be used to help visualize and refine colliders behaviors.

### Properties

| Property | Description |
| --- | --- |
| [attachedRigidbody](Collider2D-attachedRigidbody.md) | The Rigidbody2D attached to the Collider2D. |
| [bounceCombine](Collider2D-bounceCombine.md) | The bounciness combine mode used by the Collider2D. |
| [bounciness](Collider2D-bounciness.md) | The bounciness used by the Collider2D. |
| [bounds](Collider2D-bounds.md) | The world space bounding area of the collider. |
| [callbackLayers](Collider2D-callbackLayers.md) | The Layers that this Collider2D will report collision or trigger callbacks for during a contact with another Collider2D. |
| [composite](Collider2D-composite.md) | Get the CompositeCollider2D that is available to be attached to the collider. |
| [compositeCapable](Collider2D-compositeCapable.md) | Indicates if this Collider2D is capable of being composited by the CompositeCollider2D. |
| [compositeOperation](Collider2D-compositeOperation.md) | The composite operation to be used by a CompositeCollider2D. |
| [compositeOrder](Collider2D-compositeOrder.md) | The composite operation order to be used when a CompositeCollider2D is used. |
| [contactCaptureLayers](Collider2D-contactCaptureLayers.md) | The layers of other Collider2D involved in contacts with this Collider2D that will be captured. |
| [contactMask](Collider2D-contactMask.md) | Calculates the effective LayerMask that the Collider2D will use when determining if it can contact another Collider2D. |
| [density](Collider2D-density.md) | The density of the collider used to calculate its mass (when auto mass is enabled). |
| [errorState](Collider2D-errorState.md) | The error state that indicates the state of the physics shapes the 2D Collider tried to create. (Read Only) |
| [excludeLayers](Collider2D-excludeLayers.md) | The additional Layers that this Collider2D should exclude when deciding if a contact with another Collider2D should happen or not. |
| [forceReceiveLayers](Collider2D-forceReceiveLayers.md) | The Layers that this Collider2D can receive forces from during a Collision contact with another Collider2D. |
| [forceSendLayers](Collider2D-forceSendLayers.md) | The Layers that this Collider2D is allowed to send forces to during a Collision contact with another Collider2D. |
| [friction](Collider2D-friction.md) | The friction used by the Collider2D. |
| [frictionCombine](Collider2D-frictionCombine.md) | The friction combine mode used by the Collider2D. |
| [includeLayers](Collider2D-includeLayers.md) | The additional Layers that this Collider2D should include when deciding if a contact with another Collider2D should happen or not. |
| [isTrigger](Collider2D-isTrigger.md) | Is this collider configured as a trigger? |
| [layerOverridePriority](Collider2D-layerOverridePriority.md) | A decision priority assigned to this Collider2D used when there is a conflicting decision on whether a contact between itself and another Collision2D should happen or not. |
| [localToWorldMatrix](Collider2D-localToWorldMatrix.md) | The transformation matrix used to transform the Collider physics shapes to world space. |
| [offset](Collider2D-offset.md) | The local offset of the collider geometry. |
| [shapeCount](Collider2D-shapeCount.md) | The number of active PhysicsShape2D the Collider2D is currently using. |
| [sharedMaterial](Collider2D-sharedMaterial.md) | The PhysicsMaterial2D that is applied to this collider. |
| [usedByEffector](Collider2D-usedByEffector.md) | Whether the collider is used by an attached effector or not. |

### Public Methods

| Method | Description |
| --- | --- |
| [CanContact](Collider2D.CanContact.md) | This method determines if both Colliders can ever come into contact. |
| [Cast](Collider2D.Cast.md) | Casts the Collider shape into the Scene starting at the Collider position ignoring the Collider itself. |
| [ClosestPoint](Collider2D.ClosestPoint.md) | Returns a point on the perimeter of this Collider that is closest to the specified position. |
| [CreateMesh](Collider2D.CreateMesh.md) | Creates a planar Mesh that is identical to the area defined by the Collider2D geometry. |
| [Distance](Collider2D.Distance.md) | Calculates the minimum separation of this collider against another collider. |
| [GetContacts](Collider2D.GetContacts.md) | Retrieves all contact points for this Collider. |
| [GetShapeBounds](Collider2D.GetShapeBounds.md) | Retrieves a list of Bounds for all PhysicsShape2D created by this Collider2D, and returns the combined Bounds of the retrieved list. |
| [GetShapeHash](Collider2D.GetShapeHash.md) | Generates a simple hash value based upon the geometry of the Collider2D. |
| [GetShapes](Collider2D.GetShapes.md) | Gets all the PhysicsShape2D used by the Collider2D. |
| [IsTouching](Collider2D.IsTouching.md) | Check whether this collider is touching the collider or not. |
| [IsTouchingLayers](Collider2D.IsTouchingLayers.md) | Checks whether this collider is touching any colliders on the specified layerMask or not. |
| [Overlap](Collider2D.Overlap.md) | Get a list of all Colliders that overlap this Collider. |
| [OverlapPoint](Collider2D.OverlapPoint.md) | Check if a collider overlaps a point in space. |
| [Raycast](Collider2D.Raycast.md) | Casts a ray into the Scene that starts at the Collider position and ignores the Collider itself. |

### Messages

| Message | Description |
| --- | --- |
| [OnCollisionEnter2D](Collider2D.OnCollisionEnter2D.md) | Sent when an incoming collider makes contact with this object's collider (2D physics only). |
| [OnCollisionExit2D](Collider2D.OnCollisionExit2D.md) | Sent when a collider on another object stops touching this object's collider (2D physics only). |
| [OnCollisionStay2D](Collider2D.OnCollisionStay2D.md) | Sent each frame where a collider on another object is touching this object's collider (2D physics only). |
| [OnTriggerEnter2D](Collider2D.OnTriggerEnter2D.md) | Sent when another object enters a trigger collider attached to this object (2D physics only). |
| [OnTriggerExit2D](Collider2D.OnTriggerExit2D.md) | Sent when another object leaves a trigger collider attached to this object (2D physics only). |
| [OnTriggerStay2D](Collider2D.OnTriggerStay2D.md) | Sent each frame where another object is within a trigger collider attached to this object (2D physics only). |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [enabled](Behaviour-enabled.md) | True if this Behaviour is enabled, otherwise false. |
| [isActiveAndEnabled](Behaviour-isActiveAndEnabled.md) | Checks whether a component is enabled, attached to a GameObject that is active in the hierarchy, and the component's OnEnable has been called. |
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
