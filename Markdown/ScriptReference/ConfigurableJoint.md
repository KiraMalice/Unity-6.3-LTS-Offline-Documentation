---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ConfigurableJoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ConfigurableJoint.html"
source_sha256: 9e4305de9316072392ceb2cb87fec24e56b42a0ec8ed634828960db2cb346e16
---

# ConfigurableJoint

class in
UnityEngine

/

Inherits from:[Joint](Joint.md)

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

[Switch to Manual](../Manual/class-ConfigurableJoint.md "Go to ConfigurableJoint Component in the Manual")

## Declaration

```csharp

```

### Description

The configurable joint is an extremely flexible joint giving you complete control over rotation and linear motion.

You can build all other joints with it and much more but it is also more complicated to setup.
It gives you control over motors, drives and joint limits for each rotation axis and and linear degree of freedom.

### Properties

| Property | Description |
| --- | --- |
| [angularXDrive](ConfigurableJoint-angularXDrive.md) | Definition of how the joint's rotation will behave around its local X axis. Only used if Rotation Drive Mode is Swing & Twist. |
| [angularXLimitSpring](ConfigurableJoint-angularXLimitSpring.md) | The configuration of the spring attached to the angular X limit of the joint. |
| [angularXMotion](ConfigurableJoint-angularXMotion.md) | Allow rotation around the X axis to be Free, completely Locked, or Limited according to Low and High Angular XLimit. |
| [angularYLimit](ConfigurableJoint-angularYLimit.md) | Boundary defining rotation restriction, based on delta from original rotation. |
| [angularYMotion](ConfigurableJoint-angularYMotion.md) | Allow rotation around the Y axis to be Free, completely Locked, or Limited according to Angular YLimit. |
| [angularYZDrive](ConfigurableJoint-angularYZDrive.md) | Definition of how the joint's rotation will behave around its local Y and Z axes. Only used if Rotation Drive Mode is Swing & Twist. |
| [angularYZLimitSpring](ConfigurableJoint-angularYZLimitSpring.md) | The configuration of the spring attached to the angular Y and angular Z limits of the joint. |
| [angularZLimit](ConfigurableJoint-angularZLimit.md) | Boundary defining rotation restriction, based on delta from original rotation. |
| [angularZMotion](ConfigurableJoint-angularZMotion.md) | Allow rotation around the Z axis to be Free, completely Locked, or Limited according to Angular ZLimit. |
| [configuredInWorldSpace](ConfigurableJoint-configuredInWorldSpace.md) | If enabled, all Target values will be calculated in world space instead of the object's local space. |
| [highAngularXLimit](ConfigurableJoint-highAngularXLimit.md) | Boundary defining upper rotation restriction, based on delta from original rotation. |
| [linearLimit](ConfigurableJoint-linearLimit.md) | Boundary defining movement restriction, based on distance from the joint's origin. |
| [linearLimitSpring](ConfigurableJoint-linearLimitSpring.md) | The configuration of the spring attached to the linear limit of the joint. |
| [lowAngularXLimit](ConfigurableJoint-lowAngularXLimit.md) | Boundary defining lower rotation restriction, based on delta from original rotation. |
| [projectionAngle](ConfigurableJoint-projectionAngle.md) | Set the angular tolerance threshold (in degrees) for projection.If the joint deviates by more than this angle around its locked angular degrees of freedom, the solver will move the bodies to close the angle.Setting a very small tolerance may result in simulation jitter or other artifacts.Sometimes it is not possible to project (for example when the joints form a cycle). |
| [projectionDistance](ConfigurableJoint-projectionDistance.md) | Set the linear tolerance threshold for projection.If the joint separates by more than this distance along its locked degrees of freedom, the solver will move the bodies to close the distance.Setting a very small tolerance may result in simulation jitter or other artifacts.Sometimes it is not possible to project (for example when the joints form a cycle). |
| [projectionMode](ConfigurableJoint-projectionMode.md) | Brings violated constraints back into alignment even when the solver fails. Projection is not a physical process and does not preserve momentum or respect collision geometry. It is best avoided if practical, but can be useful in improving simulation quality where joint separation results in unacceptable artifacts. |
| [rotationDriveMode](ConfigurableJoint-rotationDriveMode.md) | Control the object's rotation with either X & YZ or Slerp Drive by itself. |
| [secondaryAxis](ConfigurableJoint-secondaryAxis.md) | The joint's secondary axis. |
| [slerpDrive](ConfigurableJoint-slerpDrive.md) | Definition of how the joint's rotation will behave around all local axes. Only used if Rotation Drive Mode is Slerp Only. |
| [swapBodies](ConfigurableJoint-swapBodies.md) | Enable this property to swap the order in which the physics engine processes the Rigidbodies involved in the joint. This results in different joint motion but has no impact on Rigidbodies and anchors. |
| [targetAngularVelocity](ConfigurableJoint-targetAngularVelocity.md) | This is a Vector3. It defines the desired angular velocity that the joint should rotate into. |
| [targetPosition](ConfigurableJoint-targetPosition.md) | The desired position that the joint should move into. |
| [targetRotation](ConfigurableJoint-targetRotation.md) | This is a Quaternion. It defines the desired rotation that the joint should rotate into. |
| [targetVelocity](ConfigurableJoint-targetVelocity.md) | The desired velocity that the joint should move along. |
| [xDrive](ConfigurableJoint-xDrive.md) | Definition of how the joint's movement will behave along its local X axis. |
| [xMotion](ConfigurableJoint-xMotion.md) | Allow movement along the X axis to be Free, completely Locked, or Limited according to Linear Limit. |
| [yDrive](ConfigurableJoint-yDrive.md) | Definition of how the joint's movement will behave along its local Y axis. |
| [yMotion](ConfigurableJoint-yMotion.md) | Allow movement along the Y axis to be Free, completely Locked, or Limited according to Linear Limit. |
| [zDrive](ConfigurableJoint-zDrive.md) | Definition of how the joint's movement will behave along its local Z axis. |
| [zMotion](ConfigurableJoint-zMotion.md) | Allow movement along the Z axis to be Free, completely Locked, or Limited according to Linear Limit. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [gameObject](Component-gameObject.md) | The game object this component is attached to. A component is always attached to a game object. |
| [tag](Component-tag.md) | The tag of this game object. |
| [transform](Component-transform.md) | The Transform attached to this GameObject. |
| [transformHandle](Component-transformHandle.md) | The TransformHandle of this GameObject. |
| [anchor](Joint-anchor.md) | The Position of the anchor around which the joints motion is constrained. |
| [autoConfigureConnectedAnchor](Joint-autoConfigureConnectedAnchor.md) | Should the connectedAnchor be calculated automatically? |
| [axis](Joint-axis.md) | The Direction of the axis around which the body is constrained. |
| [breakForce](Joint-breakForce.md) | The force that needs to be applied for this joint to break. |
| [breakTorque](Joint-breakTorque.md) | The torque that needs to be applied for this joint to break. To be able to break, a joint must be \_Locked\_ or \_Limited\_ on the axis of rotation where the torque is being applied. This means that some joints cannot break, such as an unconstrained Configurable Joint. |
| [connectedAnchor](Joint-connectedAnchor.md) | Position of the anchor relative to the connected Rigidbody. |
| [connectedArticulationBody](Joint-connectedArticulationBody.md) | A reference to an articulation body this joint connects to. |
| [connectedBody](Joint-connectedBody.md) | A reference to another rigidbody this joint connects to. |
| [connectedMassScale](Joint-connectedMassScale.md) | The scale to apply to the inverse mass and inertia tensor of the connected body prior to solving the constraints. |
| [currentForce](Joint-currentForce.md) | The force applied by the solver to satisfy all constraints. |
| [currentTorque](Joint-currentTorque.md) | The torque applied by the solver to satisfy all constraints. |
| [enableCollision](Joint-enableCollision.md) | Enable collision between bodies connected with the joint. |
| [enablePreprocessing](Joint-enablePreprocessing.md) | Toggle preprocessing for this joint. |
| [massScale](Joint-massScale.md) | The scale to apply to the inverse mass and inertia tensor of the body prior to solving the constraints. |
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

### Messages

| Message | Description |
| --- | --- |
| [OnJointBreak](Joint.OnJointBreak.md) | Called when a joint attached to the same game object broke. |
