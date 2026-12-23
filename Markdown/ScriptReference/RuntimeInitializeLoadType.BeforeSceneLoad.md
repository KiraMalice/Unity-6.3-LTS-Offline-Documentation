---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RuntimeInitializeLoadType.BeforeSceneLoad.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RuntimeInitializeLoadType.BeforeSceneLoad.html"
source_sha256: fc181e0f5f8c0655ea8a2d1afe707964152a2192300cb5446e8ede9f5966e1d1
---

# [RuntimeInitializeLoadType](RuntimeInitializeLoadType.md).BeforeSceneLoad

## Declaration

```csharp

```

### Description

Callback invoked when the first scene's objects are loaded into memory but **before** Awake has been called.

For more info on ordering see [RuntimeInitializeOnLoadMethodAttribute](RuntimeInitializeOnLoadMethodAttribute.md).

```csharp
// Demonstration of the RuntimeInitializeLoadType.BeforeSceneLoad attribute to find inactive objects before Awake has been 
// called for the first scene being loaded. Then from these inactive objects we find which ones will be active after Awake is called later.
using UnityEngine;

class MyClass
{
    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
    private static void FirstSceneLoading()
    {
        var components = UnityEngine.Object.FindObjectsByType(typeof(MonoBehaviour), FindObjectsInactive.Include, FindObjectsSortMode.None);
        var willBeActiveAfterSceneLoad = 0;
        foreach (var c in components)
        {
            if (WillBeActiveAfterSceneLoad(((Component)c).gameObject))
                willBeActiveAfterSceneLoad++;
        }
        Debug.Log("BeforeSceneLoad. Will be Active after Awake, count: " + willBeActiveAfterSceneLoad);
    }

    static bool WillBeActiveAfterSceneLoad(GameObject gameObject)
    {
        Transform current = gameObject.transform;
        while (current != null)
        {
            if (!current.gameObject.activeSelf)
                return false;

            current = current.parent;
        }

        return true;
    }
}
```
