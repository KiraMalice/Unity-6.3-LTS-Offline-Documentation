---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-productGUID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-productGUID.html"
source_sha256: 6accc452c73eaddbabd9812b9fe7ba49f4f55469c5c9817c972d9ca5c3ea34f1
---

# [PlayerSettings](PlayerSettings.md).productGUID

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static Guid productGUID;
```

### Description

Returns a unique project ID.

When you create a project, Unity assigns it a unique project identifier. This identifier remains constant unless you manually change it.

```csharp
using UnityEngine;
using UnityEditor;

public class ProductGUIDDisplay
{
    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
    private static void DisplayProductGUID()
    {
        #if UNITY_EDITOR
            string productGUID = PlayerSettings.productGUID.ToString();
            Debug.Log("Product GUID: " + productGUID);
        #else
            Debug.Log("Product GUID can only be accessed in the Unity Editor.");
        #endif
    }
}
```
