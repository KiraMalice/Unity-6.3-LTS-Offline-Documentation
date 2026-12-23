---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/KeyCode.A.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/KeyCode.A.html"
source_sha256: 2ac60fbe1db206617c4a815131d3604e1aded3f22787fe645424d642b55d8595
---

# [KeyCode](KeyCode.md).A

## Declaration

```csharp

```

### Description

'a' key.

```csharp
//Attach this to a GameObject
//This script tells when the A arrow key is pressed down and when it is released
using UnityEngine;

public class Example : MonoBehaviour
{
    void Update()
    {
        //Detect when the A arrow key is pressed down
        if (Input.GetKeyDown(KeyCode.A))
            Debug.Log("A key was pressed.");

        //Detect when the A arrow key has been released
        if (Input.GetKeyUp(KeyCode.A))
            Debug.Log("A key was released.");
    }
}
```
