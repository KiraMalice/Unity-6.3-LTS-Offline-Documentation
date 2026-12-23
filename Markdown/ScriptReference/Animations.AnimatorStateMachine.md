---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorStateMachine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorStateMachine.html"
source_sha256: 77e6aed75b124602f51230afd57c3621af7c2d2a1f119129aacdb145c6ff07b8
---

# AnimatorStateMachine

class in
UnityEditor.Animations

/

Inherits from:[Object](Object.md)

## Declaration

```csharp

```

### Description

A graph controlling the interaction of states. Each state references a motion.

### Properties

| Property | Description |
| --- | --- |
| [anyStatePosition](Animations.AnimatorStateMachine-anyStatePosition.md) | The position of the AnyState node. |
| [anyStateTransitions](Animations.AnimatorStateMachine-anyStateTransitions.md) | The list of AnyState transitions. |
| [behaviours](Animations.AnimatorStateMachine-behaviours.md) | The Behaviour list assigned to this state machine. |
| [defaultState](Animations.AnimatorStateMachine-defaultState.md) | The state that the state machine will be in when it starts. |
| [entryPosition](Animations.AnimatorStateMachine-entryPosition.md) | The position of the entry node. |
| [entryTransitions](Animations.AnimatorStateMachine-entryTransitions.md) | The list of entry transitions in the state machine. |
| [exitPosition](Animations.AnimatorStateMachine-exitPosition.md) | The position of the exit node. |
| [parentStateMachinePosition](Animations.AnimatorStateMachine-parentStateMachinePosition.md) | The position of the parent state machine node. Only valid when in a hierachic state machine. |
| [stateMachines](Animations.AnimatorStateMachine-stateMachines.md) | The list of sub state machines. |
| [states](Animations.AnimatorStateMachine-states.md) | The list of states. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddAnyStateTransition](Animations.AnimatorStateMachine.AddAnyStateTransition.md) | Utility function to add an AnyState transition to the specified state or statemachine. |
| [AddEntryTransition](Animations.AnimatorStateMachine.AddEntryTransition.md) | Utility function to add an incoming transition to the exit of it's parent state machine. |
| [AddState](Animations.AnimatorStateMachine.AddState.md) | Utility function to add a state to the state machine. |
| [AddStateMachine](Animations.AnimatorStateMachine.AddStateMachine.md) | Utility function to add a state machine to the state machine. |
| [AddStateMachineBehaviour](Animations.AnimatorStateMachine.AddStateMachineBehaviour.md) | Adds a state machine behaviour class of type T to the AnimatorStateMachine. Note that there is no corresponding "Remove" method. To remove a state machine behaviour, use Object.Destroy. |
| [AddStateMachineExitTransition](Animations.AnimatorStateMachine.AddStateMachineExitTransition.md) | Utility function to add an outgoing transition from the source state machine to the exit of it's parent state machine. |
| [AddStateMachineTransition](Animations.AnimatorStateMachine.AddStateMachineTransition.md) | Utility function to add an outgoing transition from the source state machine to the destination. |
| [GetStateMachineTransitions](Animations.AnimatorStateMachine.GetStateMachineTransitions.md) | Gets the list of all outgoing state machine transitions from given state machine. |
| [MakeUniqueStateMachineName](Animations.AnimatorStateMachine.MakeUniqueStateMachineName.md) | Makes a unique state machine name in the context of the parent state machine. |
| [MakeUniqueStateName](Animations.AnimatorStateMachine.MakeUniqueStateName.md) | Makes a unique state name in the context of the parent state machine. |
| [RemoveAnyStateTransition](Animations.AnimatorStateMachine.RemoveAnyStateTransition.md) | Utility function to remove an AnyState transition from the state machine. |
| [RemoveEntryTransition](Animations.AnimatorStateMachine.RemoveEntryTransition.md) | Utility function to remove an entry transition from the state machine. |
| [RemoveState](Animations.AnimatorStateMachine.RemoveState.md) | Utility function to remove a state from the state machine. |
| [RemoveStateMachine](Animations.AnimatorStateMachine.RemoveStateMachine.md) | Utility function to remove a state machine from its parent state machine. |
| [RemoveStateMachineTransition](Animations.AnimatorStateMachine.RemoveStateMachineTransition.md) | Utility function to remove an outgoing transition from source state machine. |
| [SetStateMachineTransitions](Animations.AnimatorStateMachine.SetStateMachineTransitions.md) | Sets the list of all outgoing state machine transitions from given state machine. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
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
