---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Greek.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Greek.html"
source_sha256: cb1de99eb3b1f304f647a2a06194b388e2ef27cd8639f0f6543d3ea164ba0f23
---

# [SystemLanguage](SystemLanguage.md).Greek

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Greek.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Greek language
        if (Application.systemLanguage == SystemLanguage.Greek)
        {
            //Outputs into console that the system is Greek
            Debug.Log("This system is in Greek. ");
        }
    }
}
```
