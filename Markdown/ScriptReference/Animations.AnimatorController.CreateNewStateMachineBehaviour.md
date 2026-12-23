---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorController.CreateNewStateMachineBehaviour.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorController.CreateNewStateMachineBehaviour.html"
source_sha256: efbe75905ac057c14f650aaab6ed611674e20e9e99286ce5ce727160bda0594d
---

# [AnimatorController](Animations.AnimatorController.md).CreateNewStateMachineBehaviour

## Declaration

```csharp
public static EntityId CreateNewStateMachineBehaviour(MonoScript script);
```

### Parameters

| Parameter | Description |
| --- | --- |
| script | MonoScript class to instantiate. |

### Returns

**EntityId**
Returns EntityId of created object, returns EntityId.None if something is not valid.

### Description

This function will create a StateMachineBehaviour instance based on the class define in this script.

This function will validate that the monoscript is a valid statemachine behaviour, the class must be a sub class of StateMachineBehaviour and shouldn't be a generic.
Additional resources: [StateMachineBehaviour](StateMachineBehaviour.md).

```csharp
using UnityEditor;
using UnityEditor.Animations;
using UnityEngine;

public class AddSMB
{
    public void DoAddStateMachineBehaviour(UnityEditor.Animations.AnimatorState state, MonoScript monoScript)
    {
        if (state == null)
            return;

        EntityId entityId = AnimatorController.CreateNewStateMachineBehaviour(monoScript);
        if (entityId == EntityId.None)
        {
            Debug.LogError("Could not create state machine behaviour " + monoScript.name);
            return;
        }

        state.AddStateMachineBehaviour(monoScript.GetClass());
        var behaviour = EditorUtility.EntityIdToObject(entityId);
        AssetDatabase.AddObjectToAsset(behaviour, state.ToString());
    }
}
```
