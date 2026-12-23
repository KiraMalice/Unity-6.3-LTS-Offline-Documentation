---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-systemLanguage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-systemLanguage.html"
source_sha256: 2ea9252ef5b10a60bb77489a24e87da2639101b62c3f19c45c8844cf2546f5e7
---

# [Application](Application.md).systemLanguage

## Declaration

```csharp
public static SystemLanguage systemLanguage;
```

### Description

The language in which the user's operating system is running in.

Use this property to select localized content based on the user's system language. Query the current system language with `Application.systemLanguage`.  
  
**Note**: Changes to the device's language setting might not appear immediately at runtime. On some platforms, `Application.systemLanguage` updates only after you restart the application, and in some cases only after you restart the device.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the French language
        if (Application.systemLanguage == SystemLanguage.French)
        {
            //Outputs into console that the system is French
            Debug.Log("This system is in French. ");
        }
        //Otherwise, if the system is English, output the message in the console
        else if (Application.systemLanguage == SystemLanguage.English)
        {
            Debug.Log("This system is in English. ");
        }
    }
}
```

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This outputs what language your system is in
        Debug.Log("This system is in " + Application.systemLanguage);
    }
}
```

To access the user device languages, use  [Locale Selector settings](https://docs.unity3d.com/Packages/com.unity.localization@1.5/manual/LocaleSelector.html ).
