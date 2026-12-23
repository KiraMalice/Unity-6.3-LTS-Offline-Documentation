---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Polish.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Polish.html"
source_sha256: e74a82f6a73d0e5d690982d4a35568dfe5867e26d4439535d8beb0c86435b547
---

# [SystemLanguage](SystemLanguage.md).Polish

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Polish.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Polish language
        if (Application.systemLanguage == SystemLanguage.Polish)
        {
            //Outputs into console that the system is Polish
            Debug.Log("This system is in Polish. ");
        }
    }
}
```
