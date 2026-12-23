---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Vietnamese.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Vietnamese.html"
source_sha256: e51fb6840b3e093d6ad743a66c9ad650a5b63f1a90f68a6c8d45e9e22b2b2abf
---

# [SystemLanguage](SystemLanguage.md).Vietnamese

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Vietnamese.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Vietnamese language
        if (Application.systemLanguage == SystemLanguage.Vietnamese)
        {
            //Outputs into console that the system is Vietnamese
            Debug.Log("This system is in Vietnamese. ");
        }
    }
}
```
