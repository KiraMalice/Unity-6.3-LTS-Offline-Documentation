---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject-tag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject-tag.html"
source_sha256: b1a000300549d2ae58335e3bd2dc2aefec2ded0be26f014c43ab9c1c1127fd1b
---

# [GameObject](GameObject.md).tag

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
public string tag;
```

### Description

The tag assigned to the GameObject.

A tag can be used to identify a GameObject.
Tags must be declared in the [Tags and Layers manager](../Manual/class-TagManager.md) before using them.  
  
**Note:** Do not set a tag from [Awake()](MonoBehaviour.Awake.md) or [OnValidate()](MonoBehaviour.OnValidate.md). The order in which `Awake` is called is not deterministic between components and a tag can be overwritten when its `Awake` is called. If you do this, Unity generates the warning `SendMessage cannot be called during Awake, CheckConsistency, or OnValidate`.  
  
The example below sets the current GameObject's tag to "Player" and then implements [MonoBehaviour.OnTriggerEnter](MonoBehaviour.OnTriggerEnter.md) to check if the [Collider](Collider.md) on the other object involved in a collision with this object is tagged "Enemy".

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //Set the tag of this GameObject to Player
        gameObject.tag = "Player";
    }

    private void OnTriggerEnter(Collider other)
    {
        //Check if the collider of the other GameObject involved in the collision is tagged "Enemy"
        if (other.tag == "Enemy")
        {
            Debug.Log("Triggered by Enemy");
        }
    }
}
```

Additional resources: [GameObject.CompareTag](GameObject.CompareTag.md), [MonoBehaviour](MonoBehaviour.md)
