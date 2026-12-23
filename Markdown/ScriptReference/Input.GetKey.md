---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input.GetKey.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input.GetKey.html"
source_sha256: dcfe1a74f7e0ffe12a40f7485d86fb7ef1ebd759f144c0698b415c0cbfeec538
---

# [Input](Input.md).GetKey

## Declaration

```csharp
public static bool GetKey(string name);
```

### Description

Returns true while the user holds down the key identified by `name`.

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
[GetKey](Input.GetKey.md) will report the status of the named key. This might be
used to confirm a key is used for auto fire. For the list of key identifiers
see [Input Manager](../Manual/ConventionalGameInput.md).
When dealing with input it is recommended to use Input.GetAxis and Input.GetButton instead
since it allows end-users to configure the keys.  
  
**iOS, tvOS**: Due platform limitations, [GetKeyUp](Input.GetKeyUp.md) event for keyboard events is delayed by about half a second, see UnityView+Keyboard.mm in the generated Xcode project for more information.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Update()
    {
        if (Input.GetKey("up"))
        {
            print("up arrow key is held down");
        }

        if (Input.GetKey("down"))
        {
            print("down arrow key is held down");
        }
    }
}
```

---

## Declaration

```csharp
public static bool GetKey(KeyCode key);
```

### Description

Returns true while the user holds down the key identified by the `key` [KeyCode](KeyCode.md) enum parameter.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Update()
    {
        if (Input.GetKey(KeyCode.UpArrow))
        {
            print("up arrow key is held down");
        }

        if (Input.GetKey(KeyCode.DownArrow))
        {
            print("down arrow key is held down");
        }
    }
}
```
