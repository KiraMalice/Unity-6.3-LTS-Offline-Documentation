---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorStateTransition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorStateTransition.html"
source_sha256: e5b3f61ef53a0dd30c18166e91053c72d948156e482a30072bb3c1cb796237fd
---

# AnimatorStateTransition

class in
UnityEditor.Animations

/

Inherits from:[Animations.AnimatorTransitionBase](Animations.AnimatorTransitionBase.md)

## Declaration

```csharp

```

### Description

Transitions define when and how the state machine switch from one state to another. [AnimatorStateTransition](Animations.AnimatorStateTransition.md) always originate from an Animator State (or AnyState) and have timing parameters.

A transition happens when all its conditions are met. [AnimatorStateTransition](Animations.AnimatorStateTransition.md) derives from [AnimatorTransitionBase](Animations.AnimatorTransitionBase.md).

### Properties

| Property | Description |
| --- | --- |
| [canTransitionToSelf](Animations.AnimatorStateTransition-canTransitionToSelf.md) | Set to true to allow or disallow transition to self during AnyState transition. |
| [duration](Animations.AnimatorStateTransition-duration.md) | The duration of the transition. |
| [exitTime](Animations.AnimatorStateTransition-exitTime.md) | If AnimatorStateTransition.hasExitTime is true, exitTime represents the exact time at which the transition can take effect. This is represented in normalized time, so for example an exit time of 0.75 means that on the first frame where 75% of the animation has played, the Exit Time condition will be true. On the next frame, the condition will be false. For looped animations, transitions with exit times smaller than 1 will be evaluated every loop, so you can use this to time your transition with the proper timing in the animation, every loop. Transitions with exit times greater than one will be evaluated only once, so they can be used to exit at a specific time, after a fixed number of loops. For example, a transition with an exit time of 3.5 will be evaluated once, after three and a half loops. |
| [hasExitTime](Animations.AnimatorStateTransition-hasExitTime.md) | When active the transition will have an exit time condition. |
| [hasFixedDuration](Animations.AnimatorStateTransition-hasFixedDuration.md) | Determines whether the duration of the transition is reported in a fixed duration in seconds or as a normalized time. |
| [interruptionSource](Animations.AnimatorStateTransition-interruptionSource.md) | Which AnimatorState transitions can interrupt the Transition. |
| [offset](Animations.AnimatorStateTransition-offset.md) | The time at which the destination state will start. |
| [orderedInterruption](Animations.AnimatorStateTransition-orderedInterruption.md) | The Transition can be interrupted by a transition that has a higher priority. |

### Constructors

| Constructor | Description |
| --- | --- |
| [AnimatorStateTransition](Animations.AnimatorStateTransition-ctor.md) | Creates a new animator state transition. |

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
