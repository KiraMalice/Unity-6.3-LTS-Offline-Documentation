---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorState.html"
source_sha256: 1f7c58b64393c307ae8dd6b78a3cd0bf8ff614234251c5d988cd300cd2db0b09
---

# AnimatorState

class in
UnityEditor.Animations

/

Inherits from:[Object](Object.md)

## Declaration

```csharp

```

### Description

Represents a state in a [state machine](../Manual/AnimationStateMachines.md).

Each state contains an ([AnimationClip](AnimationClip.md) or a [BlendTree](Animations.BlendTree.md)) which plays while the character is in the state. When a state transition is triggered, the character adopts a new state. The ([AnimationClip](AnimationClip.md) or [BlendTree](Animations.BlendTree.md)) for the new state takes over.  
  
The following example illustrates how to create a simple state machine using an editor script. It creates three states, "Idle", "Run", and "Jump", and transitions between them. This example does not set the [Motion](Motion.md). You can create a new state with [AnimatorController.AddMotion](Animations.AnimatorController.AddMotion.md), or you can assign a motion to an existing state using [AnimatorState.motion](Animations.AnimatorState-motion.md).

```csharp
using UnityEditor;
using UnityEditor.Animations;
using UnityEngine;

static class AnimatorStateExample
{
    [MenuItem("Example/Create Simple State Machine")]
    static void CreateSimpleController()
    {
        // Create the controller
        var controllerPath = AssetDatabase.GenerateUniqueAssetPath("Assets/SimpleController.controller");
        var controller = AnimatorController.CreateAnimatorControllerAtPath(controllerPath);

        var stateMachine = controller.layers[0].stateMachine;

        // Create the states. First state (Idle) becomes the default state
        var idleState = stateMachine.AddState("Idle", new Vector2(300, 200));
        var runState = stateMachine.AddState("Run", new Vector2(150, 350));
        var jumpState = stateMachine.AddState("Jump", new Vector2(450, 350));

        // Create the transition parameters
        controller.AddParameter("Speed", AnimatorControllerParameterType.Float);
        controller.AddParameter("Jump", AnimatorControllerParameterType.Trigger);

        // Create the transitions
        var idleToRun = idleState.AddTransition(runState);
        idleToRun.AddCondition(AnimatorConditionMode.Greater, 0.1f, "Speed");

        var runToIdle = runState.AddTransition(idleState);
        runToIdle.AddCondition(AnimatorConditionMode.Less, 0.1f, "Speed");

        var runToJump = runState.AddTransition(jumpState);
        runToJump.AddCondition(AnimatorConditionMode.If, 0, "Jump");
        runToJump.duration = 0;

        var jumpToRun = jumpState.AddTransition(runState);
        jumpToRun.duration = 0;

        var idleToJump = idleState.AddTransition(jumpState);
        idleToJump.AddCondition(AnimatorConditionMode.If, 0, "Jump");
    }
}
```

Additional resources: [AnimatorController.AddMotion](Animations.AnimatorController.AddMotion.md), [AnimatorStateMachine.AddState](Animations.AnimatorStateMachine.AddState.md), [AnimatorStateMachine.states](Animations.AnimatorStateMachine-states.md).

### Properties

| Property | Description |
| --- | --- |
| [behaviours](Animations.AnimatorState-behaviours.md) | The Behaviour list assigned to this state. |
| [cycleOffset](Animations.AnimatorState-cycleOffset.md) | Offset at which the animation loop starts. Useful for synchronizing looped animations. Units is normalized time. |
| [cycleOffsetParameter](Animations.AnimatorState-cycleOffsetParameter.md) | The animator controller parameter that drives the cycle offset value. |
| [cycleOffsetParameterActive](Animations.AnimatorState-cycleOffsetParameterActive.md) | Define if the cycle offset value is driven by an Animator controller parameter or by the value set in the editor. |
| [iKOnFeet](Animations.AnimatorState-iKOnFeet.md) | Should Foot IK be respected for this state. |
| [mirror](Animations.AnimatorState-mirror.md) | Whether the animation state is mirrored. |
| [mirrorParameter](Animations.AnimatorState-mirrorParameter.md) | The animator controller parameter that drives the mirror value. |
| [mirrorParameterActive](Animations.AnimatorState-mirrorParameterActive.md) | Define if the mirror value is driven by an Animator controller parameter or by the value set in the editor. |
| [motion](Animations.AnimatorState-motion.md) | The motion assigned to this state. |
| [nameHash](Animations.AnimatorState-nameHash.md) | The hashed name of the state. |
| [speed](Animations.AnimatorState-speed.md) | The default speed of the motion. |
| [speedParameter](Animations.AnimatorState-speedParameter.md) | The animator controller parameter that drives the speed value. |
| [speedParameterActive](Animations.AnimatorState-speedParameterActive.md) | Define if the speed value is driven by an Animator controller parameter or by the value set in the editor. |
| [tag](Animations.AnimatorState-tag.md) | A tag can be used to identify a state. |
| [timeParameter](Animations.AnimatorState-timeParameter.md) | If timeParameterActive is true, the value of this Parameter will be used instead of normalized time. |
| [timeParameterActive](Animations.AnimatorState-timeParameterActive.md) | If true, use value of given Parameter as normalized time. |
| [transitions](Animations.AnimatorState-transitions.md) | The transitions that are going out of the state. |
| [writeDefaultValues](Animations.AnimatorState-writeDefaultValues.md) | Whether or not the AnimatorStates writes back the default values for properties that are not animated by its Motion. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddExitTransition](Animations.AnimatorState.AddExitTransition.md) | Utility function to add an outgoing transition to the exit of the state's parent state machine. |
| [AddStateMachineBehaviour](Animations.AnimatorState.AddStateMachineBehaviour.md) | Adds a state machine behaviour class of type T to the AnimatorState. Note that there is no corresponding "Remove" method. To remove a state machine behaviour, use Object.Destroy. |
| [AddTransition](Animations.AnimatorState.AddTransition.md) | Utility function to add an outgoing transition to the destination state. |
| [RemoveTransition](Animations.AnimatorState.RemoveTransition.md) | Utility function to remove a transition from the state. |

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
