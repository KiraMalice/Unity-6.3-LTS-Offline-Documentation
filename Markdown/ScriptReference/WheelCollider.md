---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WheelCollider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WheelCollider.html"
source_sha256: 94d49d43d733c9aa8fface89f89162a68f11d30fc83c3c37e21ea2b06bbfba80
---

# WheelCollider

class in
UnityEngine

/

Inherits from:[Collider](Collider.md)

/

Implemented in:[UnityEngine.VehiclesModule](UnityEngine.VehiclesModule.md)

[Switch to Manual](../Manual/class-WheelCollider.md "Go to WheelCollider Component in the Manual")

## Declaration

```csharp

```

### Description

A special collider for vehicle wheels.

Wheel collider is used to model vehicle wheels. It simulates a spring and damper suspension setup,
and uses a slip based tire friction model to calculate wheel contact forces.  
  
Wheel's collision detection is performed by casting a ray from [center](WheelCollider-center.md) downwards the local
y-axis. The wheel has a [radius](WheelCollider-radius.md) and can extend downwards by [suspensionDistance](WheelCollider-suspensionDistance.md)
amount.  
  
The wheel is controlled with [motorTorque](WheelCollider-motorTorque.md), [brakeTorque](WheelCollider-brakeTorque.md) and [steerAngle](WheelCollider-steerAngle.md) properties.  
  
Wheel collider computes friction separately from the rest of physics engine, using a slip based
friction model. This allows for more realistic behaviour, but makes
wheel colliders ignore standard [PhysicsMaterial](PhysicsMaterial.md) settings. Simulation of different road materials
is done by changing the [forwardFriction](WheelCollider-forwardFriction.md) and [sidewaysFriction](WheelCollider-sidewaysFriction.md)
based on what material the wheel is hitting. Additional resources: [GetGroundHit](WheelCollider.GetGroundHit.md) and [WheelFrictionCurve](WheelFrictionCurve.md).

### Properties

| Property | Description |
| --- | --- |
| [brakeTorque](WheelCollider-brakeTorque.md) | Brake torque expressed in Newton metres. |
| [center](WheelCollider-center.md) | The center of the wheel, measured in the object's local space. |
| [forceAppPointDistance](WheelCollider-forceAppPointDistance.md) | Application point of the suspension and tire forces measured from the base of the resting wheel. |
| [forwardFriction](WheelCollider-forwardFriction.md) | Properties of tire friction in the direction the wheel is pointing in. |
| [isGrounded](WheelCollider-isGrounded.md) | Indicates whether the wheel currently collides with something (Read Only). |
| [mass](WheelCollider-mass.md) | The mass of the wheel, expressed in kilograms. Must be larger than zero. Typical values would be in range (20,80). |
| [motorTorque](WheelCollider-motorTorque.md) | Motor torque on the wheel axle expressed in Newton metres. Positive or negative depending on direction. |
| [radius](WheelCollider-radius.md) | The radius of the wheel, measured in local space. |
| [rotationSpeed](WheelCollider-rotationSpeed.md) | Rotation speed of the wheel, measured in degrees per second. |
| [rpm](WheelCollider-rpm.md) | Current wheel axle rotation speed, in rotations per minute (Read Only). |
| [sidewaysFriction](WheelCollider-sidewaysFriction.md) | Properties of tire friction in the sideways direction. |
| [sprungMass](WheelCollider-sprungMass.md) | The mass supported by this WheelCollider. |
| [steerAngle](WheelCollider-steerAngle.md) | Steering angle in degrees, always around the local y-axis. |
| [suspensionDistance](WheelCollider-suspensionDistance.md) | Maximum extension distance of wheel suspension, measured in local space. |
| [suspensionExpansionLimited](WheelCollider-suspensionExpansionLimited.md) | Limits the expansion velocity of the Wheel Collider's suspension. If you set this property on a Rigidbody that has several Wheel Colliders, such as a vehicle, then it affects all other Wheel Colliders on the Rigidbody. |
| [suspensionSpring](WheelCollider-suspensionSpring.md) | The parameters of wheel's suspension. The suspension attempts to reach a target position by applying a linear force and a damping force. |
| [wheelDampingRate](WheelCollider-wheelDampingRate.md) | The damping rate of the wheel. Must be larger than zero. |

### Public Methods

| Method | Description |
| --- | --- |
| [ConfigureVehicleSubsteps](WheelCollider.ConfigureVehicleSubsteps.md) | Configure vehicle sub-stepping parameters. |
| [GetGroundHit](WheelCollider.GetGroundHit.md) | Gets ground collision data for the wheel. |
| [GetWorldPose](WheelCollider.GetWorldPose.md) | Gets the world space pose of the wheel accounting for ground contact, suspension limits, steer angle, and rotation angle (angles in degrees). |
| [ResetSprungMasses](WheelCollider.ResetSprungMasses.md) | Reset the sprung masses of the vehicle. |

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
