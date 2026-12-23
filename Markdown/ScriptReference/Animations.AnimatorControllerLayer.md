---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorControllerLayer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorControllerLayer.html"
source_sha256: 848547c77bf826e87ae9284315a53b3a977eb71f634a1304538bdfc6bf6d3de6
---

# AnimatorControllerLayer

class in
UnityEditor.Animations

## Declaration

```csharp

```

### Description

Contains a state machine that controls animations of a model or parts of it.

An [AnimatorController](Animations.AnimatorController.md) uses [AnimatorControllerLayers](Animations.AnimatorControllerLayer.md) to manage and blend multiple animation states.
You can add a layer to an [AnimatorController](Animations.AnimatorController.md) in the Animator window or through scripting using [AnimatorController.AddLayer](Animations.AnimatorController.AddLayer.md). [AnimatorController.layers](Animations.AnimatorController-layers.md) contains the list of layers of an [AnimatorController](Animations.AnimatorController.md).

```csharp
using UnityEditor;
using UnityEditor.Animations;

// This example demonstrates how to create an AnimatorController that contains an injured layer and a fatigued layer
// by default.
public class AnimatorControllerLayerExample
{
    [MenuItem("Example/AnimatorController with Default Layers")]
    public static void CreateAnimatorControllerWithDefaultLayers()
    {
        // Create an AnimatorController
        var controller = AnimatorController.CreateAnimatorControllerAtPath("Assets/NewControllerWithLayers.controller");

        // Create a new injured layer
        var injuredLayer = new AnimatorControllerLayer
        {
            name = "Injured",
            stateMachine = new AnimatorStateMachine()
        };

        // Add the layer to the controller
        controller.AddLayer(injuredLayer);

        // Create a new fatigued layer
        var fatiguedLayer = new AnimatorControllerLayer
        {
            name = "Fatigued",
            stateMachine = new AnimatorStateMachine()
        };

        // Add the layer to the controller
        controller.AddLayer(fatiguedLayer);

        // Save the controller
        AssetDatabase.SaveAssetIfDirty(controller);
    }
}
```

Additional resources: [AnimationLayers](../Manual/AnimationLayers.md) manual. [AnimatorController.RemoveLayer](Animations.AnimatorController.RemoveLayer.md) for removing layers.

### Properties

| Property | Description |
| --- | --- |
| [avatarMask](Animations.AnimatorControllerLayer-avatarMask.md) | The AvatarMask that is used to mask the animation on the given layer. |
| [blendingMode](Animations.AnimatorControllerLayer-blendingMode.md) | The blending mode used by the layer. It is not taken into account for the first layer. |
| [defaultWeight](Animations.AnimatorControllerLayer-defaultWeight.md) | The default blending weight that the layers has. It is not taken into account for the first layer. |
| [iKPass](Animations.AnimatorControllerLayer-iKPass.md) | When active, the layer will have an IK pass when evaluated. It will trigger an OnAnimatorIK callback. |
| [name](Animations.AnimatorControllerLayer-name.md) | The name of the layer. |
| [stateMachine](Animations.AnimatorControllerLayer-stateMachine.md) | The state machine for the layer. |
| [syncedLayerAffectsTiming](Animations.AnimatorControllerLayer-syncedLayerAffectsTiming.md) | When active, the layer will take control of the duration of the Synced Layer. |
| [syncedLayerIndex](Animations.AnimatorControllerLayer-syncedLayerIndex.md) | Specifies the index of the Synced Layer. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetOverrideBehaviours](Animations.AnimatorControllerLayer.GetOverrideBehaviours.md) | Gets the override behaviour list for the state on the given layer. |
| [GetOverrideMotion](Animations.AnimatorControllerLayer.GetOverrideMotion.md) | Gets the override motion for the state on the given layer. |
| [SetOverrideBehaviours](Animations.AnimatorControllerLayer.SetOverrideBehaviours.md) | Sets the override behaviour list for the state on the given layer. |
| [SetOverrideMotion](Animations.AnimatorControllerLayer.SetOverrideMotion.md) | Sets the override motion for the state on the given layer. |
