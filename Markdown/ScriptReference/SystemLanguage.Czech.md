---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Czech.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Czech.html"
source_sha256: 05c15a81c502e2c7d34ba467e4cc5287748555adfd42e34b501d01bbc84206f8
---

# [SystemLanguage](SystemLanguage.md).Czech

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Czech.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Czech language
        if (Application.systemLanguage == SystemLanguage.Czech)
        {
            //Outputs into console that the system is in Czech
            Debug.Log("This system is in Czech. ");
        }
    }
}
```
