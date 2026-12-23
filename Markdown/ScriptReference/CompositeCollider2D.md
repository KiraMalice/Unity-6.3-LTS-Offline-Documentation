---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CompositeCollider2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CompositeCollider2D.html"
source_sha256: 96597d9c3b408ce6042960224e2ff801fbe72a661f2f651f37bc8d2b55a30c5e
---

# CompositeCollider2D

class in
UnityEngine

/

Inherits from:[Collider2D](Collider2D.md)

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A Collider that can merge other Colliders together.

A [CompositeCollider2D](CompositeCollider2D.md) merges other Colliders together when their [Collider2D.compositeOperation](Collider2D-compositeOperation.md) is anything other than [Collider2D.CompositeOperation.None](Collider2D.CompositeOperation.None.md), that is, whenever a composite operation is selected.  
  
When a Composite Collider uses a Collider, the Editor will ignore and not show the [Collider2D.sharedMaterial](Collider2D-sharedMaterial.md), [Collider2D.isTrigger](Collider2D-isTrigger.md) & [Collider2D.compositeOperation](Collider2D-compositeOperation.md) properties. The same properties on the [CompositeCollider2D](CompositeCollider2D.md) will be used instead. You should set these properties on the Composite Collider to merge all Colliders into the Composite Collider.  
  
**NOTE**: This [Collider2D](Collider2D.md) cannot be disabled/enabled with the [Behaviour.enabled](Behaviour-enabled.md) property. Any changes to that property will be ignored.

### Properties

| Property | Description |
| --- | --- |
| [edgeRadius](CompositeCollider2D-edgeRadius.md) | Controls the radius of all edges created by the Collider. |
| [generationType](CompositeCollider2D-generationType.md) | Specifies when to generate the Composite Collider geometry. |
| [geometryType](CompositeCollider2D-geometryType.md) | Specifies the type of geometry the Composite Collider should generate. |
| [offsetDistance](CompositeCollider2D-offsetDistance.md) | Vertices are offset by this distance when compositing multiple physic shapes. Any vertices between shapes within this distance are combined. |
| [pathCount](CompositeCollider2D-pathCount.md) | The number of paths in the Collider. |
| [pointCount](CompositeCollider2D-pointCount.md) | Gets the total number of points in all the paths within the Collider. |
| [useDelaunayMesh](CompositeCollider2D-useDelaunayMesh.md) | When the value is true, the Collider uses an additional Delaunay triangulation step to produce the Collider mesh. When the value is false, this additional step does not occur. |
| [vertexDistance](CompositeCollider2D-vertexDistance.md) | Controls the minimum distance allowed between generated vertices. |

### Public Methods

| Method | Description |
| --- | --- |
| [GenerateGeometry](CompositeCollider2D.GenerateGeometry.md) | Regenerates the Composite Collider geometry. |
| [GetCompositedColliders](CompositeCollider2D.GetCompositedColliders.md) | When any Collider2D is using any composite operation other than Collider2D.CompositeOperation.None then it is used by this CompositeCollider2D. |
| [GetPath](CompositeCollider2D.GetPath.md) | Gets a path from the Collider by its index. |
| [GetPathPointCount](CompositeCollider2D.GetPathPointCount.md) | Gets the number of points in the specified path from the Collider by its index. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [enabled](Behaviour-enabled.md) | True if this Behaviour is enabled, otherwise false. |
| [isActiveAndEnabled](Behaviour-isActiveAndEnabled.md) | Checks whether a component is enabled, attached to a GameObject that is active in the hierarchy, and the component's OnEnable has been called. |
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
| [gameObject](Component-gameObject.md) | The game object this component is attached to. A component is always attached to a game object. |
| [tag](Component-tag.md) | The tag of this game object. |
| [transform](Component-transform.md) | The Transform attached to this GameObject. |
| [transformHandle](Component-transformHandle.md) | The TransformHandle of this GameObject. |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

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
| [OnCollisionEnter2D](Collider2D.OnCollisionEnter2D.md) | Sent when an incoming collider makes contact with this object's collider (2D physics only). |
| [OnCollisionExit2D](Collider2D.OnCollisionExit2D.md) | Sent when a collider on another object stops touching this object's collider (2D physics only). |
| [OnCollisionStay2D](Collider2D.OnCollisionStay2D.md) | Sent each frame where a collider on another object is touching this object's collider (2D physics only). |
| [OnTriggerEnter2D](Collider2D.OnTriggerEnter2D.md) | Sent when another object enters a trigger collider attached to this object (2D physics only). |
| [OnTriggerExit2D](Collider2D.OnTriggerExit2D.md) | Sent when another object leaves a trigger collider attached to this object (2D physics only). |
| [OnTriggerStay2D](Collider2D.OnTriggerStay2D.md) | Sent each frame where another object is within a trigger collider attached to this object (2D physics only). |
