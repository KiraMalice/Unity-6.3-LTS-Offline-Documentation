---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-isPlaying.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-isPlaying.html"
source_sha256: bf5c06c590ba0a0f1e72c7f8150bcdea49defd19598e62abb0c2c63df3461e62
---

# [Application](Application.md).isPlaying

## Declaration

```csharp
public static bool isPlaying;
```

### Description

Returns true when called in any kind of built Player, or when called in the Editor in Play mode (Read Only).

In a built Player, this method always returns true.  
  
In the Editor, it returns true if the Editor is in Play mode.  
  
Unity might throw an exception when `Application.isPlaying` is accessed in the class constructor or its value is assigned to a variable.  
  
**Note**: In the Editor for [ScriptableObject](ScriptableObject.md) assets, this property returns false in OnEnable. After reloading the domain, when reloading assemblies, Unity invokes OnEnable on all [ScriptableObject](ScriptableObject.md) instances. This happens before isPlaying is set to true.  
  
Additional resources: [Application.IsPlaying](Application.IsPlaying.md), [ExecuteAlways](ExecuteAlways.md).

```csharp
using UnityEngine;

class Example : MonoBehaviour
{
    void Start()
    {
        if (Application.isPlaying)
        {
            print("In player or playmode");
        }
    }
}
```
