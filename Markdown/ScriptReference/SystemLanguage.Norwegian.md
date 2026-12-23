---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Norwegian.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Norwegian.html"
source_sha256: 68779814001c0e49795305c517ced98172a38d8b2682f002fcd6c38b1e75be63
---

# [SystemLanguage](SystemLanguage.md).Norwegian

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Norwegian.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Norwegian language
        if (Application.systemLanguage == SystemLanguage.Norwegian)
        {
            //Outputs into console that the system is Norwegian
            Debug.Log("This system is Norwegian. ");
        }
    }
}
```
