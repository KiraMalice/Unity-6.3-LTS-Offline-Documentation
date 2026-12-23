---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Sprite.RemoveScriptableObjectAt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Sprite.RemoveScriptableObjectAt.html"
source_sha256: f9e4e30566d529f6b16e955ca4a1013941b5c648cbd00df2bdb8f2fdab524778
---

# [Sprite](Sprite.md).RemoveScriptableObjectAt

[Switch to Manual](../Manual/class-Sprite.md "Go to Sprite Component in the Manual")

## Declaration

```csharp
public bool RemoveScriptableObjectAt(uint i);
```

### Parameters

| Parameter | Description |
| --- | --- |
| i | The index of the [ScriptableObject](ScriptableObject.md) reference to remove. |

### Returns

**bool**
Returns true if the reference is removed. Returns false if the sprite is not referencing the [ScriptableObject](ScriptableObject.md).

### Description

Removes the [ScriptableObject](ScriptableObject.md) reference from the sprite.

Refer to [Sprite.GetScriptableObjects](Sprite.GetScriptableObjects.md) for sample usage.
