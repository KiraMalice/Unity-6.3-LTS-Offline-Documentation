---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Ukrainian.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Ukrainian.html"
source_sha256: d2a00e63e1ece4132c4ab2be56f15ef38b251ee8971c55e224eca60b168cd246
---

# [SystemLanguage](SystemLanguage.md).Ukrainian

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Ukrainian.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Ukrainian language
        if (Application.systemLanguage == SystemLanguage.Ukrainian)
        {
            //Outputs into console that the system is Ukrainian
            Debug.Log("This system is in Ukrainian. ");
        }
    }
}
```
