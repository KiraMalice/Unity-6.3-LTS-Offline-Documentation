---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Behaviour-enabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Behaviour-enabled.html"
source_sha256: f7cb04a52c8a764df4df7205b3618dacecc82407fb839473e9529bf8223df2f3
---

# [Behaviour](Behaviour.md).enabled

## Declaration

```csharp
public bool enabled;
```

### Description

True if this Behaviour is enabled, otherwise false.

You typically interact with this property via the derived [MonoBehaviour](MonoBehaviour.md) class. You can enable a MonoBehaviour through the checkbox in the **Inspector** window or by setting this value from code.  
  
Disabled MonoBehaviours don't receive regular lifecycle callbacks such as [MonoBehaviour.Update](MonoBehaviour.Update.md) but they still receive the following:

- [MonoBehaviour.Awake](MonoBehaviour.Awake.md)
- [MonoBehaviour.Reset](MonoBehaviour.Reset.md)
- [MonoBehaviour.OnDestroy](MonoBehaviour.OnDestroy.md)

```csharp
using UnityEngine;
using System.Collections;
using UnityEngine.UI; // Required when Using UI elements.

public class Example : MonoBehaviour
{
    public Image pauseMenu;

    public void Start()
    {
        //Enables the pause menu UI.
        pauseMenu.enabled = true;
    }
}
```
