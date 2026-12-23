---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ScriptableObject.OnEnable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ScriptableObject.OnEnable.html"
source_sha256: c09c4218a60bf6caca48141e9e2ee1e93e6eafea5ac9eb5ec0c7c4f58cadac4d
---

# [ScriptableObject](ScriptableObject.md).OnEnable()

[Switch to Manual](../Manual/class-ScriptableObject.md "Go to ScriptableObject Component in the Manual")

## Declaration

```csharp

```

### Description

This function is called when the object is loaded.

`OnEnable` is called whenever a ScriptableObject instance is loaded into memory. This happens in the following scenarios:

- At Editor startup, for all ScriptableObjects referenced in open scenes.
- On creation of a new ScriptableObject created as an asset via the [Create Asset menu](CreateAssetMenuAttribute.md) in the Editor.
- On instantiation of a ScriptableObject instantiated at runtime via [ScriptableObject.CreateInstance](ScriptableObject.CreateInstance.md) or by runtime loading of the asset.
- On [domain reload](../Manual/domain-reloading.md), for all ScriptableObjects loaded in memory on.
- On first loading a scene which contains a reference to the ScriptableObject in the [Hierarchy window](../Manual/Hierarchy.md), or on subsequent loads if the original instance has since been garbage collected.
- On first selection of a ScriptableObject in the [Project window](../Manual/ProjectView.md), or on subsequent selections if the original instance has since been garbage collected.

In most circumstances, `OnEnable` is only called once for a particular instance of a ScriptableObject asset in memory and is appropriate to use for initialization. If `OnEnable` is being called multiple times, it's likely that the ScriptableObject is being re-instantiated. This can happen for a variety of reasons.  
  
For example, if you deselect the ScriptableObject in the Project window or open a new scene that doesn't reference it, the object goes out of scope and can be garbage collected. Alternatively, events that trigger domain reloads, such as recompiling scripts or reimporting assets, can also cause ScriptableObjects to be re-instantiated and `OnEnable` to be called again.  
  
In the Editor, Unity also sometimes creates temporary instances of ScriptableObjects for property inspection or editing. Each temporary instance receives its own `OnEnable` call, but [ScriptableObject.OnDisable](ScriptableObject.OnDisable.md) might not be called if the object is garbage collected or destroyed without proper cleanup.  
  
`OnEnable` can't be a [coroutine](../Manual/Coroutines.md).

```csharp
// Right-click in the Project window > Create > Example > CounterData.
// Every time you recompile scripts or reload the asset, OnEnable is called, and the counter resets.

using UnityEngine;

[CreateAssetMenu(menuName = "Example/CounterData")]
public class CounterData : ScriptableObject
{
    public int counter;

    // Called when the ScriptableObject is loaded or reloaded
    void OnEnable()
    {
        Debug.Log("CounterData enabled! Resetting counter.");
        counter = 0; // Reset counter whenever enabled
    }
}
```
