---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject.CompareTag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject.CompareTag.html"
source_sha256: ad090df13ebf73a52e4324b29c81e59e3d9d4295910ee6767090d6c8acb4ab84
---

# [GameObject](GameObject.md).CompareTag

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
public bool CompareTag(string tag);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tag | The tag to check for on the GameObject. |

### Returns

**bool**
`true` if the GameObject has the given tag, `false` otherwise.

### Description

Checks if the specified tag is attached to the GameObject.

The example below calls `CompareTag` on a [Collider](Collider.md) to check if it has the `Player` tag.

```csharp
// Immediate death trigger.
// Destroys any colliders that enter the trigger, if they are tagged "Player".
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnTriggerEnter(Collider other)
    {
        if (other.gameObject.CompareTag("Player"))
        {
            Destroy(other.gameObject);
        }
    }
}
```

Additional resources: [GameObject.FindWithTag](GameObject.FindWithTag.md)

---

## Declaration

```csharp
public bool CompareTag(TagHandle tag);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tag | A [TagHandle](TagHandle.md) representing the tag to check for on the GameObject. |

### Returns

**bool**
`true` if the GameObject has the given tag, `false` otherwise.

### Description

Checks if the specified tag is attached to the GameObject.

This overload of the method, which takes a [TagHandle](TagHandle.md), can be faster than the overload which takes a string, particularly if the same `TagHandle` can be reused for many calls.  
  
The example below calls `CompareTag` with a `TagHandle` on a [Collider](Collider.md) to check if it has the `Player` tag:

```csharp
// Immediate death trigger.
// Destroys any colliders that enter the trigger, if they are tagged "Player".
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    private TagHandle _playerTag;
    public void OnEnable()
    {
        _playerTag = TagHandle.GetExistingTag("Player");
    }

    void OnTriggerEnter(Collider other)
    {
        if (other.gameObject.CompareTag(_playerTag))
        {
            Destroy(other.gameObject);
        }
    }
}
```

Additional resources: [TagHandle](TagHandle.md)
