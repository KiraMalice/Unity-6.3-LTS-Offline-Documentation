---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorController-parameters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorController-parameters.html"
source_sha256: 6654fba9445c3ac58c7d2dba6485fd9573d4a697725ae953d540db7dbe23dcd9
---

# [AnimatorController](Animations.AnimatorController.md).parameters

## Declaration

```csharp
public AnimatorControllerParameter[] parameters;
```

### Description

Parameters are used to communicate between scripting and the controller. They are used to drive transitions and blendtrees for example.

It's important to note that the AnimatorControllerParameters are returned as a copy. The array should be set back into the property when changed.

```csharp
using UnityEngine;
using UnityEditor;

class ControllerModifier
{
    UnityEditor.Animations.AnimatorController controller;

    public void ModifyParameters(int parameterIndex, string newName)
    {
        AnimatorControllerParameter[] parameters = controller.parameters;
        parameters[parameterIndex].name = newName;
        controller.parameters = parameters;
    }
}
```
