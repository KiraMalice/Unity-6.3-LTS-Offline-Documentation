---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorTransition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorTransition.html"
source_sha256: 13160d1f60ea6bedb8e4f450f9301c3ae90b98da34c3d2f2997294ddcac3b631
---

# AnimatorTransition

class in
UnityEditor.Animations

/

Inherits from:[Animations.AnimatorTransitionBase](Animations.AnimatorTransitionBase.md)

## Declaration

```csharp

```

### Description

Transitions define when and how the state machine switch from on state to another. AnimatorTransition always originate from a StateMachine or a StateMachine entry. They do not define timing parameters.

A transition happens when all its conditions are met.

### Constructors

| Constructor | Description |
| --- | --- |
| [AnimatorTransition](Animations.AnimatorTransition-ctor.md) | Creates a new animator transition. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [conditions](Animations.AnimatorTransitionBase-conditions.md) | AnimatorCondition conditions that need to be met for a transition to happen. |
| [destinationState](Animations.AnimatorTransitionBase-destinationState.md) | The destination state of the transition. |
| [destinationStateMachine](Animations.AnimatorTransitionBase-destinationStateMachine.md) | The destination state machine of the transition. |
| [isExit](Animations.AnimatorTransitionBase-isExit.md) | Is the transition destination the exit of the current state machine. |
| [mute](Animations.AnimatorTransitionBase-mute.md) | Mutes the transition. The transition will never occur. |
| [solo](Animations.AnimatorTransitionBase-solo.md) | Mutes all other transitions in the source state. |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddCondition](Animations.AnimatorTransitionBase.AddCondition.md) | Utility function to add a condition to a transition. |
| [RemoveCondition](Animations.AnimatorTransitionBase.RemoveCondition.md) | Utility function to remove a condition from the transition. |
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
