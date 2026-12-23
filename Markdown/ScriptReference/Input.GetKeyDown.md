---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input.GetKeyDown.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input.GetKeyDown.html"
source_sha256: c9cd900fcd46a4b256455de9421fcd90e764ca593e373ad13db0c45f624f5578
---

# [Input](Input.md).GetKeyDown

## Declaration

```csharp
public static bool GetKeyDown(string name);
```

### Description

Returns true during the frame the user starts pressing down the key identified by `name`.

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
Call this function from the [MonoBehaviour.Update](MonoBehaviour.Update.md) function, since the state gets reset each frame.
It will not return true until the user has released the key and pressed it again.  
  
When dealing with input it is recommended to use [Input.GetAxis](Input.GetAxis.md) and [Input.GetButton](Input.GetButton.md) instead
since it allows end-users to configure the keys.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Update()
    {
        if (Input.GetKeyDown("space"))
        {
            Debug.Log("space key was pressed");
        }
    }
}
```

---

## Declaration

```csharp
public static bool GetKeyDown(KeyCode key);
```

### Description

Returns true during the frame the user starts pressing down the key identified by the `key` [KeyCode](KeyCode.md) enum parameter.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Update()
    {
        if (Input.GetKeyDown(KeyCode.Space))
        {
            Debug.Log("space key was pressed");
        }
    }
}
```
