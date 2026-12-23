---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Romanian.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Romanian.html"
source_sha256: 55db4c33ad12cac91e3c2872b23659be6d9ed4374550b9b528f8222071165ea9
---

# [SystemLanguage](SystemLanguage.md).Romanian

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Romanian.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Romanian language
        if (Application.systemLanguage == SystemLanguage.Romanian)
        {
            //Outputs into console that the system is Romanian
            Debug.Log("This system is in Romanian. ");
        }
    }
}
```
