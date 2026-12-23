---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.ReserveModifiersAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.ReserveModifiersAttribute-ctor.html"
source_sha256: 566b0753b777aaf197051b84652a3d0a0717486008178bc0dc8cdefff5e1472c
---

# ReserveModifiersAttribute Constructor

## Declaration

```csharp
public ReserveModifiersAttribute(ShortcutManagement.ShortcutModifiers modifiers);
```

### Parameters

| Parameter | Description |
| --- | --- |
| modifiers | One or more modifiers to reserve. |

### Description

Creates an attribute that reserves a modifier for a single shortcut.

```csharp
using UnityEditor;
using UnityEditor.ShortcutManagement;
using UnityEngine;

public class CustomSceneViewNavigation : ScriptableSingleton<CustomSceneViewNavigation>
{
    bool moveForward;
    bool moveBack;
    bool boost;

    [ClutchShortcut("Custom Scene Navigation/Move Forward", KeyCode.KeypadMinus)]
    [ReserveModifiers(ShortcutModifiers.Shift)]
    static void MoveForward(ShortcutArguments args)
    {
        instance.moveForward = args.stage == ShortcutStage.Begin;
    }

    [ClutchShortcut("Custom Scene Navigation/Move Back", KeyCode.KeypadPlus)]
    [ReserveModifiers(ShortcutModifiers.Shift)]
    static void MoveBack(ShortcutArguments args)
    {
        instance.moveBack = args.stage == ShortcutStage.Begin;
    }

    private void OnEnable()
    {
        SceneView.duringSceneGui += DuringSceneGUI;
    }

    private void OnDisable()
    {
        SceneView.duringSceneGui -= DuringSceneGUI;
    }

    void DuringSceneGUI(SceneView view)
    {
        boost = Event.current.shift;

        var speed = boost ? 5 : 1;
        var direction = Vector3.zero;

        if (moveForward)
            direction += view.camera.transform.forward;

        if (moveBack)
            direction += -view.camera.transform.forward;

        view.pivot += direction.normalized * Time.smoothDeltaTime * speed;
    }
}
```
