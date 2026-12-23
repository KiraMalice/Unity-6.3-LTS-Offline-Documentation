---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Estonian.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Estonian.html"
source_sha256: 2c30ac9d31a86c11bfe02b71f6600b93f119b9e3736cc5d835862ba36669dfda
---

# [SystemLanguage](SystemLanguage.md).Estonian

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Estonian.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Estonian language
        if (Application.systemLanguage == SystemLanguage.Estonian)
        {
            //Outputs into console that the system is Estonian
            Debug.Log("This system is in Estonian. ");
        }
    }
}
```
