---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Slovenian.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Slovenian.html"
source_sha256: 8742a7df37b6b0cc3d4e51e993129d11efeed1285cebcc13b5a7245967473b75
---

# [SystemLanguage](SystemLanguage.md).Slovenian

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Slovenian.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Slovenian language
        if (Application.systemLanguage == SystemLanguage.Slovenian)
        {
            //Outputs into console that the system is Slovenian
            Debug.Log("This system is in Slovenian. ");
        }
    }
}
```
