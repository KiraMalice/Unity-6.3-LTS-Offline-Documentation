---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input.GetKeyUp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input.GetKeyUp.html"
source_sha256: f84f9d93eb13df7b6a85315189f54840eb391f64c6ccb8467632710a31dbbb67
---

# [Input](Input.md).GetKeyUp

## Declaration

```csharp
public static bool GetKeyUp(string name);
```

### Description

Returns true during the frame the user releases the key identified by `name`.

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
Call this function from the [MonoBehaviour.Update](MonoBehaviour.Update.md) function, since the state gets reset each frame.
It will not return true until the user has pressed the key and released it again.  
  
For the list of key identifiers see [Conventional Game Input](../Manual/ConventionalGameInput.md).
When dealing with input it is recommended to use [Input.GetAxis](Input.GetAxis.md) and [Input.GetButton](Input.GetButton.md) instead since it allows end-users to configure the keys.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Update()
    {
        if (Input.GetKeyUp("space"))
        {
            print("Space key was released");
        }
    }
}
```

---

## Declaration

```csharp
public static bool GetKeyUp(KeyCode key);
```

### Description

Returns true during the frame the user releases the key identified by the `key` [KeyCode](KeyCode.md) enum parameter.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Update()
    {
        if (Input.GetKeyUp(KeyCode.Space))
        {
            print("space key was released");
        }
    }
}
```
