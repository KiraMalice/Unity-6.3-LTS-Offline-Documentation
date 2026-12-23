---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerPrefs.DeleteKey.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerPrefs.DeleteKey.html"
source_sha256: 6efb6c97d26ce43fe6be7a4a8ed216fdc60fa593f533a6ea89c7d47b51d653e6
---

# [PlayerPrefs](PlayerPrefs.md).DeleteKey

## Declaration

```csharp
public static void DeleteKey(string key);
```

### Description

Removes the given `key` from the PlayerPrefs. If the key does not exist, [DeleteKey](PlayerPrefs.DeleteKey.md) has no impact.

The following example shows a public function called ‘DeleteKey’. The function takes a string variable called ‘KeyName’ as a parameter, which PlayerPrefs.DeleteKey uses to delete the key from the registry.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    public void DeleteKey(string KeyName)
    {
        PlayerPrefs.DeleteKey(KeyName);
    }
}
```
