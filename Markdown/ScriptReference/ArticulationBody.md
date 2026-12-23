---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.html"
source_sha256: ce6e584dc8ca85c34654c1123290fffa8af33ecb90747734a6fcfec9ae20e49d
---

# ArticulationBody

class in
UnityEngine

/

Inherits from:[Behaviour](Behaviour.md)

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp

```

### Description

A body that forms part of a Physics articulation.

An articulation is a set of bodies arranged in a logical tree. The parent-child link in this tree reflects that the bodies have their relative motion constrained. Articulations are solved by a Featherstone solver that works in reduced coordinates - that is each body has relative coordinates to its parent but only along the unlocked degrees of freedom. This guarantees there is no unwanted stretch.  
Like with regular Joints, there are two anchors for each pair of connected articulation bodies. One anchor is defined in the parent body's reference frame, whereas the other one is defined in the child's reference frame. Changing the constraints, you directly affect the allowed space for relative positions of the two anchors. For instance, [ArticulationDofLock.LockedMotion](ArticulationDofLock.LockedMotion.md) will not allow any relative motion at all.

### Properties

| Property | Description |
| --- | --- |
| [anchorPosition](ArticulationBody-anchorPosition.md) | Position of the anchor relative to this body. |
| [anchorRotation](ArticulationBody-anchorRotation.md) | Rotation of the anchor relative to this body. |
| [angularDamping](ArticulationBody-angularDamping.md) | Damping factor that affects how this body resists rotations. |
| [angularVelocity](ArticulationBody-angularVelocity.md) | The angular velocity of the body defined in world space. |
| [automaticCenterOfMass](ArticulationBody-automaticCenterOfMass.md) | Whether or not to calculate the center of mass automatically. |
| [automaticInertiaTensor](ArticulationBody-automaticInertiaTensor.md) | Whether or not to calculate the inertia tensor automatically. |
| [centerOfMass](ArticulationBody-centerOfMass.md) | The center of mass of the body defined in local space. |
| [collisionDetectionMode](ArticulationBody-collisionDetectionMode.md) | The ArticulationBody's collision detection mode. |
| [dofCount](ArticulationBody-dofCount.md) | The amount of degrees of freedom of a body. |
| [driveForce](ArticulationBody-driveForce.md) | The drive force in reduced coordinates. |
| [excludeLayers](ArticulationBody-excludeLayers.md) | The additional layers that all Colliders attached to this ArticulationBody should exclude when deciding if the Collider can come into contact with another Collider. |
| [immovable](ArticulationBody-immovable.md) | Allows you to specify that this body is not movable. |
| [includeLayers](ArticulationBody-includeLayers.md) | The additional layers that all Colliders attached to this ArticulationBody should include when deciding if a the Collider can come into contact with another Collider. |
| [index](ArticulationBody-index.md) | The index of the body in the hierarchy of articulation bodies. |
| [inertiaTensor](ArticulationBody-inertiaTensor.md) | The inertia tensor of this body. |
| [inertiaTensorRotation](ArticulationBody-inertiaTensorRotation.md) | The rotation of the inertia tensor. |
| [isRoot](ArticulationBody-isRoot.md) | Indicates whether this body is the root body of the articulation (Read Only). |
| [jointAcceleration](ArticulationBody-jointAcceleration.md) | The joint acceleration in reduced coordinates. |
| [jointForce](ArticulationBody-jointForce.md) | The joint force in reduced coordinates. |
| [jointFriction](ArticulationBody-jointFriction.md) | Allows you to specify the amount of friction that is applied as a result of the parent body moving relative to this body. |
| [jointPosition](ArticulationBody-jointPosition.md) | The joint position in reduced coordinates. |
| [jointType](ArticulationBody-jointType.md) | The type of joint connecting this body to its parent body. |
| [jointVelocity](ArticulationBody-jointVelocity.md) | The joint velocity in reduced coordinates. |
| [linearDamping](ArticulationBody-linearDamping.md) | Damping factor that affects how this body resists linear motion. |
| [linearLockX](ArticulationBody-linearLockX.md) | The type of lock along X axis of movement. |
| [linearLockY](ArticulationBody-linearLockY.md) | The type of lock along Y axis of movement. |
| [linearLockZ](ArticulationBody-linearLockZ.md) | The type of lock along Z axis of movement. |
| [linearVelocity](ArticulationBody-linearVelocity.md) | Linear velocity of the body defined in world space. |
| [mass](ArticulationBody-mass.md) | The mass of this articulation body. |
| [matchAnchors](ArticulationBody-matchAnchors.md) | Whether the parent anchor should be computed automatically or not. |
| [maxAngularVelocity](ArticulationBody-maxAngularVelocity.md) | The maximum angular velocity of the articulation body measured in radians per second. |
| [maxDepenetrationVelocity](ArticulationBody-maxDepenetrationVelocity.md) | The maximum velocity of an articulation body when moving out of penetrating state. |
| [maxJointVelocity](ArticulationBody-maxJointVelocity.md) | The maximum joint velocity of the articulation body joint in reduced coordinates. |
| [maxLinearVelocity](ArticulationBody-maxLinearVelocity.md) | The maximum linear velocity of the articulation body measured in meters per second. |
| [parentAnchorPosition](ArticulationBody-parentAnchorPosition.md) | Position of the anchor relative to this body's parent. |
| [parentAnchorRotation](ArticulationBody-parentAnchorRotation.md) | Rotation of the anchor relative to this body's parent. |
| [sleepThreshold](ArticulationBody-sleepThreshold.md) | The mass-normalized energy threshold, below which objects start going to sleep. |
| [solverIterations](ArticulationBody-solverIterations.md) | The solverIterations determines how accurately articulation body joints and collision contacts are resolved. |
| [solverVelocityIterations](ArticulationBody-solverVelocityIterations.md) | The solverVelocityIterations affects how accurately articulation body joints and collision contacts are resolved during bounce. |
| [swingYLock](ArticulationBody-swingYLock.md) | The magnitude of the conical swing angle relative to Y axis. |
| [swingZLock](ArticulationBody-swingZLock.md) | The magnitude of the conical swing angle relative to Z axis. |
| [twistLock](ArticulationBody-twistLock.md) | The type of lock for twist movement. |
| [useGravity](ArticulationBody-useGravity.md) | Controls whether gravity affects this articulation body. |
| [worldCenterOfMass](ArticulationBody-worldCenterOfMass.md) | The center of mass of the body defined in world space (Read Only). |
| [xDrive](ArticulationBody-xDrive.md) | The properties of drive along or around X. |
| [yDrive](ArticulationBody-yDrive.md) | The properties of drive along or around Y. |
| [zDrive](ArticulationBody-zDrive.md) | The properties of drive along or around Z. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddForce](ArticulationBody.AddForce.md) | Applies a force to the ArticulationBody. |
| [AddForceAtPosition](ArticulationBody.AddForceAtPosition.md) | Applies a force at a specific position, resulting in applying a torque and force on the object. |
| [AddRelativeForce](ArticulationBody.AddRelativeForce.md) | Applies a force to the Articulation Body, relative to its local coordinate system. |
| [AddRelativeTorque](ArticulationBody.AddRelativeTorque.md) | Applies a torque to the articulation body, relative to its local coordinate system. |
| [AddTorque](ArticulationBody.AddTorque.md) | Add torque to the articulation body. |
| [GetAccumulatedForce](ArticulationBody.GetAccumulatedForce.md) | Returns the force that the ArticulationBody has accumulated before the simulation step. |
| [GetAccumulatedTorque](ArticulationBody.GetAccumulatedTorque.md) | Returns the torque that the ArticulationBody has accumulated before the simulation step. |
| [GetClosestPoint](ArticulationBody.GetClosestPoint.md) | Return the point on the articulation body that is closest to a given one. |
| [GetDenseJacobian](ArticulationBody.GetDenseJacobian.md) | Calculates and writes dense Jacobian matrix of the articulation body hierarchy to the supplied struct. |
| [GetDofStartIndices](ArticulationBody.GetDofStartIndices.md) | Calculates and reads back reduced coordinate data start indexes in reduced coordinate data buffer for every articulation body in the hierarchy. |
| [GetDriveForces](ArticulationBody.GetDriveForces.md) | Reads the entire hierarchy of Articulation Bodies and fills the supplied list of floats with Articulation Drive forces. |
| [GetDriveTargets](ArticulationBody.GetDriveTargets.md) | Reads back articulation body joint drive targets of the entire hierarchy to the supplied list of floats. |
| [GetDriveTargetVelocities](ArticulationBody.GetDriveTargetVelocities.md) | Reads back articulation body joint drive target velocities of the entire hierarchy to the supplied list of floats . |
| [GetJointAccelerations](ArticulationBody.GetJointAccelerations.md) | Reads back articulation body joint accelerations of the entire hierarchy to the supplied list of floats . |
| [GetJointCoriolisCentrifugalForces](ArticulationBody.GetJointCoriolisCentrifugalForces.md) | Fills the supplied list of floats with the forces required to counteract the Coriolis and centrifugal forces for each Articulation Body in the articulation. |
| [GetJointExternalForces](ArticulationBody.GetJointExternalForces.md) | Fills the supplied list of floats with forces required to counteract any existing external forces (applied using ArticulationBody.AddForce or ArticulationBody.AddTorque) for each Articulation Body in the articulation. |
| [GetJointForces](ArticulationBody.GetJointForces.md) | Reads back articulation body joint forces of the entire hierarchy to the supplied list of floats . |
| [GetJointForcesForAcceleration](ArticulationBody.GetJointForcesForAcceleration.md) | Returns the forces required for the body to reach the provided acceleration in reduced space. |
| [GetJointGravityForces](ArticulationBody.GetJointGravityForces.md) | Fills the supplied list of floats with forces required to counteract gravity for each Articulation Body in the articulation. |
| [GetJointPositions](ArticulationBody.GetJointPositions.md) | Reads back articulation body joint positions of the entire hierarchy to the supplied list of floats . |
| [GetJointVelocities](ArticulationBody.GetJointVelocities.md) | Reads back articulation body joint velocities of the entire hierarchy to the supplied list of floats . |
| [GetPointVelocity](ArticulationBody.GetPointVelocity.md) | Gets the velocity of the articulation body at the specified worldPoint in global space. |
| [GetRelativePointVelocity](ArticulationBody.GetRelativePointVelocity.md) | The velocity relative to the articulation body at the point relativePoint. |
| [IsSleeping](ArticulationBody.IsSleeping.md) | Indicates whether the articulation body is sleeping. |
| [PublishTransform](ArticulationBody.PublishTransform.md) | Reads the position and rotation of the Articulation Body from the physics system and applies it to the corresponding Transform component. |
| [ResetCenterOfMass](ArticulationBody.ResetCenterOfMass.md) | Resets the center of mass of the articulation body. |
| [ResetInertiaTensor](ArticulationBody.ResetInertiaTensor.md) | Resets the inertia tensor value and rotation. |
| [SetDriveDamping](ArticulationBody.SetDriveDamping.md) | Sets the damping value of the specified drive. |
| [SetDriveForceLimit](ArticulationBody.SetDriveForceLimit.md) | Sets the force limit of the specified drive. |
| [SetDriveLimits](ArticulationBody.SetDriveLimits.md) | Sets the lower and upper limits of the drive. |
| [SetDriveStiffness](ArticulationBody.SetDriveStiffness.md) | Sets the stiffness value of the specified drive. |
| [SetDriveTarget](ArticulationBody.SetDriveTarget.md) | Sets the target value of the specified drive. |
| [SetDriveTargets](ArticulationBody.SetDriveTargets.md) | Assigns articulation body joint drive targets for the entire hierarchy of bodies. |
| [SetDriveTargetVelocities](ArticulationBody.SetDriveTargetVelocities.md) | Assigns articulation body joint drive target velocities for the entire hierarchy of bodies. |
| [SetDriveTargetVelocity](ArticulationBody.SetDriveTargetVelocity.md) | Sets the target velocity value of the specified drive. |
| [SetJointForces](ArticulationBody.SetJointForces.md) | Assigns articulation body joint forces for the entire hierarchy of bodies. |
| [SetJointPositions](ArticulationBody.SetJointPositions.md) | Assigns articulation body joint positions for the entire hierarchy of bodies. |
| [SetJointVelocities](ArticulationBody.SetJointVelocities.md) | Assigns articulation body joint velocities for the entire hierarchy of bodies. |
| [Sleep](ArticulationBody.Sleep.md) | Forces an articulation body to sleep. |
| [SnapAnchorToClosestContact](ArticulationBody.SnapAnchorToClosestContact.md) | Snap the anchor to the closest contact between the connected bodies. |
| [TeleportRoot](ArticulationBody.TeleportRoot.md) | Teleport the root body of the articulation to a new pose. |
| [WakeUp](ArticulationBody.WakeUp.md) | Forces an articulation body to wake up. |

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
