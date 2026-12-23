---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent.html"
source_sha256: 5a0b1be15a39452e7155ff4b11a7d78d1f0c66d88fd0480d560f59fcb046dc19
---

# NavMeshAgent

class in
UnityEngine.AI

/

Inherits from:[Behaviour](Behaviour.md)

/

Implemented in:[UnityEngine.AIModule](UnityEngine.AIModule.md)

## Declaration

```csharp

```

### Description

Navigation mesh agent.

Attach this component to a mobile character in the game to allow the character to use the NavMesh to navigate the scene. For more details refer to [AI Navigation](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/index.html).

### Properties

| Property | Description |
| --- | --- |
| [acceleration](AI.NavMeshAgent-acceleration.md) | The maximum acceleration of an agent as it follows a path, given in units / sec^2. |
| [agentTypeID](AI.NavMeshAgent-agentTypeID.md) | The type ID for the agent. |
| [angularSpeed](AI.NavMeshAgent-angularSpeed.md) | Maximum turning speed in (deg/s) while following a path. |
| [areaMask](AI.NavMeshAgent-areaMask.md) | Specifies which NavMesh areas are passable. Changing areaMask will make the path stale (see isPathStale). |
| [autoBraking](AI.NavMeshAgent-autoBraking.md) | Should the agent brake automatically to avoid overshooting the destination point? |
| [autoRepath](AI.NavMeshAgent-autoRepath.md) | Should the agent attempt to acquire a new path if the existing path becomes invalid? |
| [autoTraverseOffMeshLink](AI.NavMeshAgent-autoTraverseOffMeshLink.md) | Should the agent move across OffMeshLinks automatically? |
| [avoidancePriority](AI.NavMeshAgent-avoidancePriority.md) | The avoidance priority level. |
| [baseOffset](AI.NavMeshAgent-baseOffset.md) | The relative vertical displacement of the owning GameObject. |
| [currentOffMeshLinkData](AI.NavMeshAgent-currentOffMeshLinkData.md) | The current OffMeshLinkData. |
| [desiredVelocity](AI.NavMeshAgent-desiredVelocity.md) | The desired velocity of the agent including any potential contribution from avoidance. (Read Only) |
| [destination](AI.NavMeshAgent-destination.md) | Gets or attempts to set the destination of the agent in world-space units. |
| [hasPath](AI.NavMeshAgent-hasPath.md) | Does the agent currently have a path? (Read Only) |
| [height](AI.NavMeshAgent-height.md) | The height of the agent for purposes of passing under obstacles, etc. |
| [isOnNavMesh](AI.NavMeshAgent-isOnNavMesh.md) | Is the agent currently bound to the navmesh? (Read Only) |
| [isOnOffMeshLink](AI.NavMeshAgent-isOnOffMeshLink.md) | Is the agent currently positioned on an OffMeshLink? (Read Only) |
| [isPathStale](AI.NavMeshAgent-isPathStale.md) | Is the current path stale. (Read Only) |
| [isStopped](AI.NavMeshAgent-isStopped.md) | Use this property to set, or get, whether the NavMesh agent stops or continues its movement along the current path. |
| [navMeshOwner](AI.NavMeshAgent-navMeshOwner.md) | Returns the owning object of the NavMesh the agent is currently placed on (Read Only). |
| [nextOffMeshLinkData](AI.NavMeshAgent-nextOffMeshLinkData.md) | The next OffMeshLinkData on the current path. |
| [nextPosition](AI.NavMeshAgent-nextPosition.md) | Gets or sets the simulation position of the navmesh agent. |
| [obstacleAvoidanceType](AI.NavMeshAgent-obstacleAvoidanceType.md) | The level of quality of avoidance. |
| [path](AI.NavMeshAgent-path.md) | Property to get and set the current path. |
| [pathPending](AI.NavMeshAgent-pathPending.md) | Is a path in the process of being computed but not yet ready? (Read Only) |
| [pathStatus](AI.NavMeshAgent-pathStatus.md) | The status of the current path (complete, partial or invalid). |
| [radius](AI.NavMeshAgent-radius.md) | The avoidance radius for the agent. |
| [remainingDistance](AI.NavMeshAgent-remainingDistance.md) | The distance between the agent's position and the destination on the current path. (Read Only) |
| [speed](AI.NavMeshAgent-speed.md) | Maximum movement speed when following a path. |
| [steeringTarget](AI.NavMeshAgent-steeringTarget.md) | Get the current steering target along the path. (Read Only) |
| [stoppingDistance](AI.NavMeshAgent-stoppingDistance.md) | Stop within this distance from the target position. |
| [updatePosition](AI.NavMeshAgent-updatePosition.md) | Gets or sets whether the transform position is synchronized with the simulated agent position. The default value is true. |
| [updateRotation](AI.NavMeshAgent-updateRotation.md) | Should the agent update the transform orientation? |
| [updateUpAxis](AI.NavMeshAgent-updateUpAxis.md) | Allows you to specify whether the agent should be aligned to the up-axis of the NavMesh or link that it is placed on. |
| [velocity](AI.NavMeshAgent-velocity.md) | Access the current velocity of the NavMeshAgent component, or set a velocity to control the agent manually. |

### Public Methods

| Method | Description |
| --- | --- |
| [ActivateCurrentOffMeshLink](AI.NavMeshAgent.ActivateCurrentOffMeshLink.md) | Enables or disables the current off-mesh link. |
| [CalculatePath](AI.NavMeshAgent.CalculatePath.md) | Calculate a path to a specified point and store the resulting path. |
| [CompleteOffMeshLink](AI.NavMeshAgent.CompleteOffMeshLink.md) | Completes the movement on the current OffMeshLink. |
| [FindClosestEdge](AI.NavMeshAgent.FindClosestEdge.md) | Locate the closest NavMesh edge. |
| [GetAreaCost](AI.NavMeshAgent.GetAreaCost.md) | Gets the cost for path calculation when crossing area of a particular type. |
| [Move](AI.NavMeshAgent.Move.md) | Apply relative movement to current position. |
| [Raycast](AI.NavMeshAgent.Raycast.md) | Trace a straight path towards a target postion in the NavMesh without moving the agent. |
| [ResetPath](AI.NavMeshAgent.ResetPath.md) | Clears the current path. |
| [SamplePathPosition](AI.NavMeshAgent.SamplePathPosition.md) | Sample a position along the current path. |
| [SetAreaCost](AI.NavMeshAgent.SetAreaCost.md) | Sets the cost for traversing over areas of the area type. |
| [SetDestination](AI.NavMeshAgent.SetDestination.md) | Sets or updates the destination thus triggering the calculation for a new path. |
| [SetPath](AI.NavMeshAgent.SetPath.md) | Assign a new path to this agent. |
| [Warp](AI.NavMeshAgent.Warp.md) | Warps agent to the provided position. |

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
