---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Danish.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Danish.html"
source_sha256: 6441b7c43c5029518664364a19c1d5de63e3838731a136692a00325929d7fa75
---

# [SystemLanguage](SystemLanguage.md).Danish

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Danish.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Danish language
        if (Application.systemLanguage == SystemLanguage.Danish)
        {
            //Outputs into console that the system is in Danish
            Debug.Log("This system is in Danish. ");
        }
    }
}
```
