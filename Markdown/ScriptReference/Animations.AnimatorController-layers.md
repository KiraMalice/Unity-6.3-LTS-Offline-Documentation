---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorController-layers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorController-layers.html"
source_sha256: 16722faadaf5cb7732fd8c84a231bbd603a955c5d15011687b4c241452275eba
---

# [AnimatorController](Animations.AnimatorController.md).layers

## Declaration

```csharp
public AnimatorControllerLayer[] layers;
```

### Description

The layers in the controller.

It's important to note that the [AnimatorControllerLayer](Animations.AnimatorControllerLayer.md) are returned as a copy. The array should be set back into the property when changed.

```csharp
class ControllerModifier
{
    UnityEditor.Animations.AnimatorController controller;

    public void ModifyLayers(int layerIndex, string newName)
    {
        UnityEditor.Animations.AnimatorControllerLayer[] layers = controller.layers;
        layers[layerIndex].name = newName;
        controller.layers = layers;
    }
}
```
