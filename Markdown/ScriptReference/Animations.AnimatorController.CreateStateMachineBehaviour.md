---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorController.CreateStateMachineBehaviour.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorController.CreateStateMachineBehaviour.html"
source_sha256: dd62edfb3979cf644a147e8ff5225c87975f4b338855779dcbc877801f938311
---

**Method group is Obsolete**

# [AnimatorController](Animations.AnimatorController.md).CreateStateMachineBehaviour

## Declaration

```csharp
Obsolete 


public static int CreateStateMachineBehaviour(MonoScript script);
```

### Parameters

| Parameter | Description |
| --- | --- |
| script | MonoScript class to instantiate. |

### Returns

**int**
Returns instance id of created object, returns 0 if something is not valid.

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

        int instanceID = AnimatorController.CreateStateMachineBehaviour(monoScript);
        if (instanceID == 0)
        {
            Debug.LogError("Could not create state machine behaviour " + monoScript.name);
            return;
        }

        state.AddStateMachineBehaviour(monoScript.GetClass());

        var obj = EditorUtility.InstanceIDToObject(instanceID);
        if (obj == null)
            Debug.LogError("No object could be found with instance id: " + instanceID);
        else
            AssetDatabase.AddObjectToAsset(obj, state.ToString());
    }
}
```
