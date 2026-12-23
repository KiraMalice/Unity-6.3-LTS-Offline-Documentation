---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatorControllerParameter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatorControllerParameter.html"
source_sha256: 7b7c972ca13c22553a7edfa8b338b8646e7b3a78460900a0b8a05072719b3430
---

# AnimatorControllerParameter

class in
UnityEngine

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

Used to communicate between scripting and an [AnimatorController](Animations.AnimatorController.md).

You can add an [AnimatorControllerParameter](AnimatorControllerParameter.md) to an [AnimatorController](Animations.AnimatorController.md) in the Animator window or with the function [AnimatorController.AddParameter](Animations.AnimatorController.AddParameter.md) in script. At runtime, use the following functions to set the value of a parameter in the [Animator](Animator.md):

- [Animator.SetBool](Animator.SetBool.md)
- [Animator.SetFloat](Animator.SetFloat.md)
- [Animator.SetInteger](Animator.SetInteger.md)
- [Animator.SetTrigger](Animator.SetTrigger.md)

You can also set parameter values in the Animation window based on Animation Curves in Animation Clips.

```csharp
using UnityEditor;
using UnityEditor.Animations;
using UnityEngine;

// This example demonstrates how to create an AnimatorController with some default parameters.
public static class AnimatorControllerParameterExample
{
    [MenuItem("Example/Create Animator Controller With Default Parameters")]
    public static void CreateAnimatorControllerWithDefaultParameters()
    {
        // Create a new AnimatorController.
        var controller = AnimatorController.CreateAnimatorControllerAtPath("Assets/NewControllerWithParameters.controller");

        // Add a new parameter to the controller.
        var speedParameter = new AnimatorControllerParameter
        {
            name = "Speed",
            type = AnimatorControllerParameterType.Float
        };
        controller.AddParameter(speedParameter);

        // Add another parameter to the controller with a default value.
        var isGroundedParameter = new AnimatorControllerParameter
        {
            name = "IsGrounded",
            type = AnimatorControllerParameterType.Bool,
            defaultBool = true
        };
        controller.AddParameter(isGroundedParameter);

        // Save the controller.
        AssetDatabase.SaveAssetIfDirty(controller);
    }
}
```

Additional resources: [AnimationParameters](../Manual/AnimationParameters.md) manual. [AnimatorController.RemoveParameter](Animations.AnimatorController.RemoveParameter.md) for removing parameters. [AnimatorController.parameters](Animations.AnimatorController-parameters.md) for accessing the list of parameters.

### Properties

| Property | Description |
| --- | --- |
| [defaultBool](AnimatorControllerParameter-defaultBool.md) | The default bool value for the parameter. |
| [defaultFloat](AnimatorControllerParameter-defaultFloat.md) | The default float value for the parameter. |
| [defaultInt](AnimatorControllerParameter-defaultInt.md) | The default int value for the parameter. |
| [name](AnimatorControllerParameter-name.md) | The name of the parameter. |
| [nameHash](AnimatorControllerParameter-nameHash.md) | Returns the hash of the parameter based on its name. |
| [type](AnimatorControllerParameter-type.md) | The type of the parameter. |
