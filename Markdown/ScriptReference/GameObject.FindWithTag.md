---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject.FindWithTag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject.FindWithTag.html"
source_sha256: 96f75b254fc5cf0f6518e3569738bde572ca731432748f5654f3db0ffebe7e10
---

# [GameObject](GameObject.md).FindWithTag

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
public static GameObject FindWithTag(string tag);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tag | The tag to search for. |

### Description

Retrieves the first active [GameObject](GameObject.md) tagged with the specified tag. Returns null if no GameObject has the tag.

Tags must be declared in the tag manager before using them. A `UnityException` is thrown if the tag does not exist or if an empty string or `null` is supplied as the `tag` parameter.  
  
**Note:** This method returns the first GameObject it finds with the specified tag. If a scene contains multiple active GameObjects with the specified tag, there is no guarantee this method will return a specific GameObject.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public GameObject respawnPrefab;
    public GameObject respawn;
    void Start()
    {
        if (respawn == null)
            respawn = GameObject.FindWithTag("Respawn");

        Instantiate(respawnPrefab, respawn.transform.position, respawn.transform.rotation);
    }
}
```
