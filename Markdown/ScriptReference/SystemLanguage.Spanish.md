---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Spanish.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Spanish.html"
source_sha256: 256ef0116642579c6ccf17ce430398c418a35b92d1199126d4be9e50813a2d22
---

# [SystemLanguage](SystemLanguage.md).Spanish

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Spanish.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Spanish language
        if (Application.systemLanguage == SystemLanguage.Spanish)
        {
            //Outputs into console that the system is Spanish
            Debug.Log("This system is in Spanish. ");
        }
    }
}
```
