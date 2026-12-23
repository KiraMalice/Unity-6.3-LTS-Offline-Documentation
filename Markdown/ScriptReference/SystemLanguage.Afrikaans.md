---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Afrikaans.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Afrikaans.html"
source_sha256: 17c1aafbc3c566c492a22420e83b783ed1ee31ad2e7e1f34e2dd7c979de2ed96
---

# [SystemLanguage](SystemLanguage.md).Afrikaans

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Afrikaans.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Afrikaans language
        if (Application.systemLanguage == SystemLanguage.Afrikaans)
        {
            //Outputs into console that the system is Afrikaans
            Debug.Log("This system is in Afrikaans. ");
        }
    }
}
```
