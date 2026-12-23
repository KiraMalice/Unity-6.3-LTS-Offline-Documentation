---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerPrefs.SetInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerPrefs.SetInt.html"
source_sha256: a28ae151623c0516c6d3bf63971ff3c2a9872c3248899a1255aa859cfd9981fe
---

# [PlayerPrefs](PlayerPrefs.md).SetInt

## Declaration

```csharp
public static void SetInt(string key,
int value);
```

### Description

Sets a single integer value for the preference identified by the given key. You can use [PlayerPrefs.GetInt](PlayerPrefs.GetInt.md) to retrieve this value.

The following example passes the `KeyName` and `Value` variables to a function called `SetInt`. The function uses the `KeyName` variable in `PlayerPrefs.SetInt` as an identifier, and `Value` as the contents to store. For example, you could use `PlayerPrefs.SetInt` to store the user’s currency, like this: /PlayerPrefs.SetInt(“CharacterMoney”, 123)/.  
  
The GetInt function then uses the same `KeyName` variable to retrieve the value stored in the `PlayerPrefs` data.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    public void SetInt(string KeyName, int Value)
    {
        PlayerPrefs.SetInt(KeyName, Value);
    }

    public int Getint(string KeyName)
    {
        return PlayerPrefs.GetInt(KeyName);
    }
}
```
