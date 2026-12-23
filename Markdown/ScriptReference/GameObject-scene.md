---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject-scene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject-scene.html"
source_sha256: bf9c3b78ae51e388ba7959b41ba8cf2f467ef953df13a61501ebfd46bae45338
---

# [GameObject](GameObject.md).scene

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
public SceneManagement.Scene scene;
```

### Description

The Scene that contains the GameObject.

```csharp
//Output the name of the Scene this GameObject belongs to

using UnityEngine;
using UnityEngine.SceneManagement;

public class Example : MonoBehaviour
{
    void Start()
    {
        Scene scene = gameObject.scene;
        Debug.Log(gameObject.name + " is from the Scene: " + scene.name);
    }
}
```
