---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Sprite.SetScriptableObjectAt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Sprite.SetScriptableObjectAt.html"
source_sha256: c1573bf44b254287f3e93b6cdb04cdf3b27d756cb83725c8ee0752e96db14029
---

# [Sprite](Sprite.md).SetScriptableObjectAt

[Switch to Manual](../Manual/class-Sprite.md "Go to Sprite Component in the Manual")

## Declaration

```csharp
public bool SetScriptableObjectAt(ScriptableObject obj,
uint i);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | The new [ScriptableObject](ScriptableObject.md) to reference. |
| i | The index of the [ScriptableObject](ScriptableObject.md) reference to be replaced. |

### Returns

**bool**
Returns true if the reference is replaced. Returns false otherwise.

### Description

Replace the [ScriptableObject](ScriptableObject.md) reference from the sprite.
