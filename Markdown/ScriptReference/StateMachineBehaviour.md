---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StateMachineBehaviour.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StateMachineBehaviour.html"
source_sha256: e364ade5240e31b6327931df233e7ee5805041405aaa48140b8af82e55a193e3
---

# StateMachineBehaviour

class in
UnityEngine

/

Inherits from:[ScriptableObject](ScriptableObject.md)

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

StateMachineBehaviour is a component that you add to a state machine state. It is the base class that a script must derive from.

A state machine can have up to three different active states at the same time: the current state, the next state, and the interrupted state.  
A state machine always has a current state. When a state machine transitions to a new state, it adds a next state. When the transition is completed, the current state terminates and the next state becomes the current state.  
If an ongoing transition is interrupted by a transition to a new state, then the next state becomes the interrupted state and the state targeted by the new transition becomes the next state. The current state remains the same until all interrupted transitions are completed. When the last transition is completed and there are no interruptions, the current and interrupted states terminate and the next state becomes the current state.  
  
 StateMachineBehaviour has predefined state-related methods that you can implement:[OnStateEnter](StateMachineBehaviour.OnStateEnter.md), [OnStateExit](StateMachineBehaviour.OnStateExit.md), [OnStateIK](StateMachineBehaviour.OnStateIK.md), [OnStateMove](StateMachineBehaviour.OnStateMove.md), [OnStateUpdate](StateMachineBehaviour.OnStateUpdate.md).  
These methods are invoked for the active states mentioned above in the following order: current state, then interrupted state, then next state.  
Refer to the description of each method for more information.  
  
 StateMachineBehaviour also has predefined methods related to transitions in and out of state machines:  
[OnStateMachineEnter](StateMachineBehaviour.OnStateMachineEnter.md) and [OnStateMachineExit](StateMachineBehaviour.OnStateMachineExit.md).  
These methods are invoked whenever a state machine transition is taken.  
  
 If an [AnimatorController](Animations.AnimatorController.md) contains sychronized layers, a method might be invoked multiple times for the same state. When this happens, the method is invoked once for each synchronized layer with the state, in ascending order.  
  
 By default the Animator instantiates a new instance of each behaviour defined in the controller. To share behaviour instances, use the [SharedBetweenAnimatorsAttribute](SharedBetweenAnimatorsAttribute.md) class attribute to control how behaviours are instantiated.

```csharp
using UnityEngine;

public class AttackBehaviour : StateMachineBehaviour
{
    public GameObject particle;
    public float radius;
    public float power;

    protected GameObject clone;

    override public void OnStateEnter(Animator animator, AnimatorStateInfo stateInfo, int layerIndex)
    {
        clone = Instantiate(particle, animator.rootPosition, Quaternion.identity) as GameObject;
        Rigidbody rb = clone.GetComponent<Rigidbody>();
        rb.AddExplosionForce(power, animator.rootPosition, radius, 3.0f);
    }

    override public void OnStateExit(Animator animator, AnimatorStateInfo stateInfo, int layerIndex)
    {
        Destroy(clone);
    }

    override public void OnStateUpdate(Animator animator, AnimatorStateInfo stateInfo, int layerIndex)
    {
        Debug.Log("On Attack Update ");
    }

    override public void OnStateMove(Animator animator, AnimatorStateInfo stateInfo, int layerIndex)
    {
        Debug.Log("On Attack Move ");
    }

    override public void OnStateIK(Animator animator, AnimatorStateInfo stateInfo, int layerIndex)
    {
        Debug.Log("On Attack IK ");
    }
}
```

### Public Methods

| Method | Description |
| --- | --- |
| [OnStateMachineEnter](StateMachineBehaviour.OnStateMachineEnter.md) | Invoked on the first update frame when taking a transition into a state machine. Implement this message to influence the entry transition into the sub-state machine. |
| [OnStateMachineExit](StateMachineBehaviour.OnStateMachineExit.md) | Invoked on the last update frame when taking a transition out of a StateMachine. Implement this message to influence the exit transition out of the sub-state machine |

### Messages

| Message | Description |
| --- | --- |
| [OnStateEnter](StateMachineBehaviour.OnStateEnter.md) | Invoked on the first update frame when a state machine evaluates this state. Implement this message to react to a new state starting. |
| [OnStateExit](StateMachineBehaviour.OnStateExit.md) | Invoked on the last update frame when a state machine evaluates this state. Implement this message to react to a state ending. |
| [OnStateIK](StateMachineBehaviour.OnStateIK.md) | Invoked during the Animator IK pass. Implement this message to modify the result of the animation after the evaluation of the state machine on a state by state basis. |
| [OnStateMove](StateMachineBehaviour.OnStateMove.md) | Invoked during the Animator Root Motion pass. Implement this message to modify the result of the animation root motion on a state by state basis. |
| [OnStateUpdate](StateMachineBehaviour.OnStateUpdate.md) | Invoked on each update frame except for the first and last frame. Implement this message to execute custom logic on a state by state basis. |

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
| [CreateInstance](ScriptableObject.CreateInstance.md) | Creates an instance of a scriptable object. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |

### Messages

| Message | Description |
| --- | --- |
| [Awake](ScriptableObject.Awake.md) | Called when an instance of ScriptableObject is created. |
| [OnDestroy](ScriptableObject.OnDestroy.md) | This function is called when the scriptable object will be destroyed. |
| [OnDisable](ScriptableObject.OnDisable.md) | This function is called when the scriptable object goes out of scope. |
| [OnEnable](ScriptableObject.OnEnable.md) | This function is called when the object is loaded. |
| [OnValidate](ScriptableObject.OnValidate.md) | Editor-only function that Unity calls when the script is loaded or a value changes in the Inspector. |
| [Reset](ScriptableObject.Reset.md) | Reset to default values. |
