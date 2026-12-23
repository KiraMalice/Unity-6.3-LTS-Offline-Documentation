---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input.GetButtonUp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input.GetButtonUp.html"
source_sha256: 8323776c613c4acd77763337d412805d94528295073386b59a32150d597df8cf
---

# [Input](Input.md).GetButtonUp

## Declaration

```csharp
public static bool GetButtonUp(string buttonName);
```

### Description

Returns true the first frame the user releases the virtual button identified by `buttonName`.

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
Call this function from the [MonoBehaviour.Update](MonoBehaviour.Update.md) function, since the state gets reset each frame.
It will not return true until the user has pressed the button and released it again.  
  
Use this only when implementing action like events IE: shooting a weapon.  
Use [Input.GetAxis](Input.GetAxis.md) for any kind of movement behaviour.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public GameObject projectile;
    void Update()
    {
        if (Input.GetButtonUp("Fire1"))
            Instantiate(projectile, transform.position, transform.rotation);
    }
}
```
