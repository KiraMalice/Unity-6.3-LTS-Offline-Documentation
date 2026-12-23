---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Portuguese.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Portuguese.html"
source_sha256: 43cb097b4dda5fa069658e4fa7d63b9012a43076ae90b0e471380281c8822aa9
---

# [SystemLanguage](SystemLanguage.md).Portuguese

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Portuguese.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Portuguese language
        if (Application.systemLanguage == SystemLanguage.Portuguese)
        {
            //Outputs into console that the system is Portuguese
            Debug.Log("This system is in Portuguese. ");
        }
    }
}
```
