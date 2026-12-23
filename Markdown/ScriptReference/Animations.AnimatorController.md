---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorController.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorController.html"
source_sha256: 3f1597ad97824dfa1e72847fe481630295b99e0b03592db4ed8a3af53b428615
---

# AnimatorController

class in
UnityEditor.Animations

/

Inherits from:[RuntimeAnimatorController](RuntimeAnimatorController.md)

## Declaration

```csharp

```

### Description

The Animator Controller controls animation through layers with state machines, controlled by parameters.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Animations;
using System.Collections;

// Create a menu item that causes a new controller and statemachine to be created.

public class SM : MonoBehaviour
{
    [MenuItem("MyMenu/Create Controller")]
    static void CreateController()
    {
        // Creates the controller
        var controller = UnityEditor.Animations.AnimatorController.CreateAnimatorControllerAtPath("Assets/Mecanim/StateMachineTransitions.controller");

        // Add parameters
        controller.AddParameter("TransitionNow", AnimatorControllerParameterType.Trigger);
        controller.AddParameter("Reset", AnimatorControllerParameterType.Trigger);
        controller.AddParameter("GotoB1", AnimatorControllerParameterType.Trigger);
        controller.AddParameter("GotoC", AnimatorControllerParameterType.Trigger);

        // Add StateMachines
        var rootStateMachine = controller.layers[0].stateMachine;
        var stateMachineA = rootStateMachine.AddStateMachine("smA");
        var stateMachineB = rootStateMachine.AddStateMachine("smB");
        var stateMachineC = stateMachineB.AddStateMachine("smC");

        // Add States
        var stateA1 = stateMachineA.AddState("stateA1");
        var stateB1 = stateMachineB.AddState("stateB1");
        var stateB2 = stateMachineB.AddState("stateB2");
        stateMachineC.AddState("stateC1");
        var stateC2 = stateMachineC.AddState("stateC2"); // don’t add an entry transition, should entry to state by default

        // Add Transitions
        var exitTransition = stateA1.AddExitTransition();
        exitTransition.AddCondition(UnityEditor.Animations.AnimatorConditionMode.If, 0, "TransitionNow");
        exitTransition.duration = 0;

        var resetTransition = rootStateMachine.AddAnyStateTransition(stateA1);
        resetTransition.AddCondition(UnityEditor.Animations.AnimatorConditionMode.If, 0, "Reset");
        resetTransition.duration = 0;

        var transitionB1 = stateMachineB.AddEntryTransition(stateB1);
        transitionB1.AddCondition(UnityEditor.Animations.AnimatorConditionMode.If, 0, "GotoB1");
        stateMachineB.AddEntryTransition(stateB2);
        stateMachineC.defaultState = stateC2;
        var exitTransitionC2 = stateC2.AddExitTransition();
        exitTransitionC2.AddCondition(UnityEditor.Animations.AnimatorConditionMode.If, 0, "TransitionNow");
        exitTransitionC2.duration = 0;

        var stateMachineTransition = rootStateMachine.AddStateMachineTransition(stateMachineA, stateMachineC);
        stateMachineTransition.AddCondition(UnityEditor.Animations.AnimatorConditionMode.If, 0, "GotoC");
        rootStateMachine.AddStateMachineTransition(stateMachineA, stateMachineB);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [layers](Animations.AnimatorController-layers.md) | The layers in the controller. |
| [parameters](Animations.AnimatorController-parameters.md) | Parameters are used to communicate between scripting and the controller. They are used to drive transitions and blendtrees for example. |

### Constructors

| Constructor | Description |
| --- | --- |
| [AnimatorController](Animations.AnimatorController-ctor.md) | Constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddEffectiveStateMachineBehaviour](Animations.AnimatorController.AddEffectiveStateMachineBehaviour.md) | Adds a state machine behaviour class of a specific type to the AnimatorState for layer layerIndex. This method should be used when you are dealing with synchronized layer and would like to add a state machine behaviour on a synchronized layer. Note that there is no corresponding "Remove" method. To remove a state machine behaviour, use Object.Destroy. |
| [AddLayer](Animations.AnimatorController.AddLayer.md) | Utility function to add a layer to the controller. |
| [AddMotion](Animations.AnimatorController.AddMotion.md) | Utility function that creates a new state with the motion in it. |
| [AddParameter](Animations.AnimatorController.AddParameter.md) | Utility function to add a parameter to the controller. |
| [CreateBlendTreeInController](Animations.AnimatorController.CreateBlendTreeInController.md) | Creates a BlendTree in a new AnimatorState. |
| [GetBehaviours](Animations.AnimatorController.GetBehaviours.md) | Returns all StateMachineBehaviour that match type T or are derived from T. |
| [GetStateEffectiveBehaviours](Animations.AnimatorController.GetStateEffectiveBehaviours.md) | Gets the effective state machine behaviour list for the AnimatorState. Behaviours are either stored in the AnimatorStateMachine or in the AnimatorLayer's ovverrides. Use this function to get Behaviour list that is effectively used. |
| [GetStateEffectiveMotion](Animations.AnimatorController.GetStateEffectiveMotion.md) | Gets the effective Motion for the AnimatorState. The Motion is either stored in the AnimatorStateMachine or in the AnimatorLayer's ovverrides. Use this function to get the Motion that is effectively used. |
| [MakeUniqueLayerName](Animations.AnimatorController.MakeUniqueLayerName.md) | Creates a unique name for the layers. |
| [MakeUniqueParameterName](Animations.AnimatorController.MakeUniqueParameterName.md) | Creates a unique name for the parameter. |
| [RemoveLayer](Animations.AnimatorController.RemoveLayer.md) | Utility function to remove a layer from the controller. |
| [RemoveParameter](Animations.AnimatorController.RemoveParameter.md) | Utility function to remove a parameter from the controller. |
| [SetStateEffectiveBehaviours](Animations.AnimatorController.SetStateEffectiveBehaviours.md) | Sets the effective state machine Behaviour list for the AnimatorState. The Behaviour list is either stored in the AnimatorStateMachine or in the AnimatorLayer's ovverrides. Use this function to set the Behaviour list that is effectively used. |
| [SetStateEffectiveMotion](Animations.AnimatorController.SetStateEffectiveMotion.md) | Sets the effective Motion for the AnimatorState. The Motion is either stored in the AnimatorStateMachine or in the AnimatorLayer's ovverrides. Use this function to set the Motion that is effectively used. |

### Static Methods

| Method | Description |
| --- | --- |
| [CreateAnimatorControllerAtPath](Animations.AnimatorController.CreateAnimatorControllerAtPath.md) | Creates an AnimatorController at the given path. |
| [CreateAnimatorControllerAtPathWithClip](Animations.AnimatorController.CreateAnimatorControllerAtPathWithClip.md) | Creates an AnimatorController at the given path, and automatically create an AnimatorLayer with an AnimatorStateMachine that will add a State with the AnimationClip in it. |
| [CreateNewStateMachineBehaviour](Animations.AnimatorController.CreateNewStateMachineBehaviour.md) | This function will create a StateMachineBehaviour instance based on the class define in this script. |
| [FindStateMachineBehaviourContext](Animations.AnimatorController.FindStateMachineBehaviourContext.md) | Use this function to retrieve the owner of this behaviour. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |
| [animationClips](RuntimeAnimatorController-animationClips.md) | Retrieves all AnimationClip used by the controller. |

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
