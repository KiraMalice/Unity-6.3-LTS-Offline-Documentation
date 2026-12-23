---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Component-tag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Component-tag.html"
source_sha256: c7f8a02741dd0ed8441e7ba52e5f0b0b4bfb86103afb4cafab02eef9d0941622
---

# [Component](Component.md).tag

## Declaration

```csharp
public string tag;
```

### Description

The tag of this game object.

A tag can be used to identify a game object.
Tags must be declared in the [Tags and Layers manager](../Manual/class-TagManager.md) before using them.  
  
**Note:** You should not set a tag from the [Awake()](MonoBehaviour.Awake.md) or [OnValidate()](MonoBehaviour.OnValidate.md) method. This is because the order in which components become awake is not deterministic, and therefore can result in unexpected behaviour such as the tag being overwritten when it is awoken. If you try this, Unity will generate a warning reading "SendMessage cannot be called during Awake, CheckConsistency, or OnValidate".

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Prints the tag that this transform has
        Debug.Log("Transform Tag is: " + gameObject.tag);
    }
}
```
