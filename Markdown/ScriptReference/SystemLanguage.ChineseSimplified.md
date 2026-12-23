---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.ChineseSimplified.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.ChineseSimplified.html"
source_sha256: 4b5c918951276919f00a1909a91cd9979a5e023f275e434b1fddbf464253afdb
---

# [SystemLanguage](SystemLanguage.md).ChineseSimplified

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is ChineseSimplified.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Simplified Chinese language
        if (Application.systemLanguage == SystemLanguage.ChineseSimplified)
        {
            //Outputs into console that the system is in Simplified Chinese
            Debug.Log("This system is in Simplified Chinese. ");
        }
    }
}
```
