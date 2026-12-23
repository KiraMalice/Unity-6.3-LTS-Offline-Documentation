---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerPrefs.HasKey.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerPrefs.HasKey.html"
source_sha256: 8f3a0c2d8e89357258de196d9725e23bf5232eea2f68fdaea938aaa60f98e47a
---

# [PlayerPrefs](PlayerPrefs.md).HasKey

## Declaration

```csharp
public static bool HasKey(string key);
```

### Description

Returns true if the given `key` exists in PlayerPrefs, otherwise returns false.

The following example demonstrates using PlayerPrefs.HasKey in a conditional statement. It prints one message to the console if the conditional statement returns true (if the key does exist in the `PlayerPrefs` data), and a different message if the conditional statement returns false (if the key does not exist in the `PlayerPrefs` data).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    public void HasKey(string KeyName)
    {
        if (PlayerPrefs.HasKey(KeyName))
        {
            Debug.Log("The key " + KeyName + " exists");
        }
        else
            Debug.Log("The key " + KeyName + " does not exist");
    }
}
```
