---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Sprite.AddScriptableObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Sprite.AddScriptableObject.html"
source_sha256: ba62599cb50f361bb09da111312d4211e76f00cae3696fa4b7ecd9071a8e3147
---

# [Sprite](Sprite.md).AddScriptableObject

[Switch to Manual](../Manual/class-Sprite.md "Go to Sprite Component in the Manual")

## Declaration

```csharp
public bool AddScriptableObject(ScriptableObject obj);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | The [ScriptableObject](ScriptableObject.md) reference to add. |

### Returns

**bool**
Returns true if the reference is added. Returns false if the sprite is already referencing the [ScriptableObject](ScriptableObject.md) .

### Description

Adds a [ScriptableObject](ScriptableObject.md) reference to the sprite.

Refer to [Sprite.GetScriptableObjects](Sprite.GetScriptableObjects.md) for sample usage.
