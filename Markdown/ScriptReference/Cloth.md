---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cloth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cloth.html"
source_sha256: 9c639859c4de7f6052f21f14bd9c1d51277d2f0298995d01c5d9932ce051b00b
---

# Cloth

class in
UnityEngine

/

Inherits from:[Component](Component.md)

/

Implemented in:[UnityEngine.ClothModule](UnityEngine.ClothModule.md)

[Switch to Manual](../Manual/class-Cloth.md "Go to Cloth Component in the Manual")

## Declaration

```csharp

```

### Description

The Cloth class provides an interface to cloth simulation physics.

### Properties

| Property | Description |
| --- | --- |
| [bendingStiffness](Cloth-bendingStiffness.md) | Bending stiffness of the cloth. |
| [capsuleColliders](Cloth-capsuleColliders.md) | An array of CapsuleColliders which this Cloth instance should collide with. |
| [clothSolverFrequency](Cloth-clothSolverFrequency.md) | Number of cloth solver iterations per second. |
| [coefficients](Cloth-coefficients.md) | The cloth skinning coefficients used to set up how the cloth interacts with the skinned mesh. |
| [collisionMassScale](Cloth-collisionMassScale.md) | How much to increase mass of colliding particles. |
| [damping](Cloth-damping.md) | Damp cloth motion. |
| [enableContinuousCollision](Cloth-enableContinuousCollision.md) | Enable continuous collision to improve collision stability. |
| [enabled](Cloth-enabled.md) | Is this cloth enabled? |
| [externalAcceleration](Cloth-externalAcceleration.md) | A constant, external acceleration applied to the cloth. |
| [friction](Cloth-friction.md) | The friction of the cloth when colliding with the character. |
| [normals](Cloth-normals.md) | The current normals of the cloth object. |
| [randomAcceleration](Cloth-randomAcceleration.md) | A random, external acceleration applied to the cloth. |
| [selfCollisionDistance](Cloth-selfCollisionDistance.md) | Minimum distance at which two cloth particles repel each other (default: 0.0). |
| [selfCollisionStiffness](Cloth-selfCollisionStiffness.md) | Self-collision stiffness defines how strong the separating impulse should be for colliding particles. |
| [sleepThreshold](Cloth-sleepThreshold.md) | Cloth's sleep threshold. |
| [sphereColliders](Cloth-sphereColliders.md) | An array of ClothSphereColliderPairs which this Cloth instance should collide with. |
| [stiffnessFrequency](Cloth-stiffnessFrequency.md) | Sets the stiffness frequency parameter. |
| [stretchingStiffness](Cloth-stretchingStiffness.md) | Stretching stiffness of the cloth. |
| [useGravity](Cloth-useGravity.md) | Should gravity affect the cloth simulation? |
| [useTethers](Cloth-useTethers.md) | Use Tether Anchors. |
| [useVirtualParticles](Cloth-useVirtualParticles.md) | Add one virtual particle per triangle to improve collision stability. |
| [vertices](Cloth-vertices.md) | The current vertex positions of the cloth object. |
| [worldAccelerationScale](Cloth-worldAccelerationScale.md) | How much world-space acceleration of the character will affect cloth vertices. |
| [worldVelocityScale](Cloth-worldVelocityScale.md) | How much world-space movement of the character will affect cloth vertices. |

### Public Methods

| Method | Description |
| --- | --- |
| [ClearTransformMotion](Cloth.ClearTransformMotion.md) | Clear the pending transform changes from affecting the cloth simulation. |
| [GetSelfAndInterCollisionIndices](Cloth.GetSelfAndInterCollisionIndices.md) | Get list of particles to be used for self and inter collision. |
| [GetVirtualParticleIndices](Cloth.GetVirtualParticleIndices.md) | Get list of indices to be used when generating virtual particles. |
| [GetVirtualParticleWeights](Cloth.GetVirtualParticleWeights.md) | Get weights to be used when generating virtual particles for cloth. |
| [SetEnabledFading](Cloth.SetEnabledFading.md) | Fade the cloth simulation in or out. |
| [SetSelfAndInterCollisionIndices](Cloth.SetSelfAndInterCollisionIndices.md) | This allows you to set the cloth indices used for self and inter collision. |
| [SetVirtualParticleIndices](Cloth.SetVirtualParticleIndices.md) | Set indices to use when generating virtual particles. |
| [SetVirtualParticleWeights](Cloth.SetVirtualParticleWeights.md) | Sets weights to be used when generating virtual particles for cloth. |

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
