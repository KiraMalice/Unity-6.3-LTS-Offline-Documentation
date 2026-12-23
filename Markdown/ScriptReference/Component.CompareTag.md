---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Component.CompareTag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Component.CompareTag.html"
source_sha256: d03a3aae78b36d7941cc85f65417e1e6c5d33a813e2b7ef7e1384607bdfb7549
---

# [Component](Component.md).CompareTag

## Declaration

```csharp
public bool CompareTag(string tag);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tag | The tag to compare. |

### Returns

**bool**
Returns true if GameObject has same tag. Returns false otherwise.

### Description

Checks the GameObject's tag against the defined `tag`.

```csharp
// Immediate death trigger.
// Destroys any colliders that enter the trigger, if they are tagged player.

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnTriggerEnter(Collider other)
    {
        if (other.CompareTag("Player"))
        {
            Destroy(other.gameObject);
        }
    }
}
```

---

## Declaration

```csharp
public bool CompareTag(TagHandle tag);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tag | A TagHandle representing the tag to compare. |

### Returns

**bool**
Returns true if GameObject has same tag. Returns false otherwise.

### Description

Checks the GameObject's tag against the defined `tag`.

This overload of the method, which takes a [TagHandle](TagHandle.md), can be faster than the overload which takes a string, particularly if the same TagHandle can be reused for many calls.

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
        if (other.CompareTag(_playerTag))
        {
            Destroy(other.gameObject);
        }
    }
}
```
