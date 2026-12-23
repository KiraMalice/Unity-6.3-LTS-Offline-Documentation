---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application.CanStreamedLevelBeLoaded.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application.CanStreamedLevelBeLoaded.html"
source_sha256: e7d8d9f6a7b88f4065fc0a9637b903cee27663d988d75cf081b6ca49d34a16b8
---

# [Application](Application.md).CanStreamedLevelBeLoaded

## Declaration

```csharp
public static bool CanStreamedLevelBeLoaded(int levelIndex);
```

### Description

Checks if the built scene can be loaded.

Test if a scene with the provided index exists in the Player build. Returns true if the index value is greater than or equal to zero, and less than [SceneManager.sceneCountInBuildSettings](SceneManagement.SceneManager-sceneCountInBuildSettings.md).

```csharp
// Check if level at index 1 can be loaded.
// If it can be loaded then load it.
using System;
using UnityEngine;

public class SampleBehaviour : MonoBehaviour
{
    void Start()
    {
        if (Application.CanStreamedLevelBeLoaded(1))
        {
            Application.LoadLevel(1);
        }
    }
}
```

---

## Declaration

```csharp
public static bool CanStreamedLevelBeLoaded(string levelName);
```

### Description

Checks if the built scene can be loaded.

Verify if the named scene exists in either the Player build or currently loaded AssetBundles.
Additional resources: [SceneManager](SceneManagement.SceneManager.md)

```csharp
// Check if "Level1" can be loaded, if it can be loaded then load it.
using System;
using UnityEngine;

public class SampleBehaviour : MonoBehaviour
{
    void Start()
    {
        if (Application.CanStreamedLevelBeLoaded("Level1"))
        {
            Application.LoadLevel("Level1");
        }
    }
}
```
