---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Lithuanian.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Lithuanian.html"
source_sha256: f6b8d87498159cbb028d63a4bc522bf23ae63af369333b94e2e3cf5d75d16d32
---

# [SystemLanguage](SystemLanguage.md).Lithuanian

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Lithuanian.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Lithuanian language
        if (Application.systemLanguage == SystemLanguage.Lithuanian)
        {
            //Outputs into console that the system is Lithuanian
            Debug.Log("This system is in Lithuanian. ");
        }
    }
}
```
