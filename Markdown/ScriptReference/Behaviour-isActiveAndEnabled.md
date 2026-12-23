---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Behaviour-isActiveAndEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Behaviour-isActiveAndEnabled.html"
source_sha256: ad03743620ad924529410be30f1f3cb60d6173146dd03d39aeff5dc40b892e3e
---

# [Behaviour](Behaviour.md).isActiveAndEnabled

## Declaration

```csharp
public bool isActiveAndEnabled;
```

### Description

Checks whether a component is enabled, attached to a GameObject that is active in the hierarchy, and the component's OnEnable has been called.

`Behaviour.isActiveAndEnabled` returns `true` only if all the following conditions are met:

- The GameObject that the Behaviour is attached to is active in the hierarchy ([GameObject.activeInHierarchy](GameObject-activeInHierarchy.md) == `true`).
- The Behaviour is enabled ([Behaviour.enabled](Behaviour-enabled.md) == `true`).
- The component's [MonoBehaviour.OnEnable](MonoBehaviour.OnEnable.md) method has been called.

**Important:** Even if a component is enabled and its GameObject is active, `isActiveAndEnabled` still returns `false` until `OnEnable` is called on the component. This is by design in Unity's scripting lifecyle. For more information, refer to [Event function execution order](../Manual/execution-order.md) in the User Manual.

```csharp
using UnityEngine;
using System.Collections;
using UnityEngine.UI;

public class Example : MonoBehaviour
{
    public Image pauseMenu;

    public void Update()
    {
        //Checks if the GameObject and Image are active and enabled.
        if (pauseMenu.isActiveAndEnabled)
        {
            //If the Image is enabled, print "Enabled" in the console. Stops when the image or GameObject is disabled.
            Debug.Log("Enabled");
        }
    }
}
```
